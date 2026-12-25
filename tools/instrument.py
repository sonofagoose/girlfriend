"""Loads spec/instrument.toml and works out what follows from it: who decided each section, the counts of lights and sensors,
cost, power, delay, colours. Every other tool and drawing reads the spec through load(), so there is one reading of it."""
import hashlib
import json
import math
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec" / "instrument.toml"
MAKING = {"Building, packing and shipping"}          # the group that is work and boxes, not parts
FREIGHT = "Sea freight to the United States"
RUNS = (1000, 10000)


SETTLED = ("proposed", "decided", "owner")          # from the least settled to the most


def num(x, places=None):
    """A number, or a yes or no, as every page writes it."""
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, float):
        return f"{x:,.{places}f}" if places is not None else f"{x:,.4f}".rstrip("0").rstrip(".")
    return f"{x:,}" if isinstance(x, int) else str(x)


def citing(s):
    """Every table of the spec that names the decisions it rests on, as (path, table)."""
    def walk(t, path):
        if isinstance(t, dict):
            if path and "decisions" in t:
                yield path, t
            for k, v in t.items():
                if not (path == "" and k == "decisions"):
                    yield from walk(v, f"{path}.{k}" if path else k)
        elif isinstance(t, list):
            for v in t:
                if isinstance(v, dict):
                    yield from walk(v, path)
    yield from walk(s, "")


def load(path=SPEC):
    """The spec, with what follows from it worked out, so none of it is typed twice: a section's status, which is that of the least
    settled decision it rests on; the places each decision reaches ("where"); the heights of both rows; the top of a white key, without its gaps; the sensors and lights in a block
    of the chip map; and the size of a board or a cable in the parts list."""
    s = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    by = {d["id"]: d for d in s["decisions"]}
    where = {i: [] for i in by}
    for name, t in citing(s):
        unknown = [i for i in t["decisions"] if i not in by]
        if unknown or not t["decisions"]:
            raise SystemExit(f"[{name}] rests on decisions that do not exist: {unknown or 'none named'}")
        t["status"] = min((by[i]["status"] for i in t["decisions"]), key=SETTLED.index)
        for i in t["decisions"]:
            if name not in where[i]:
                where[i].append(name)
    for i, d in by.items():
        d["where"] = [w for w in where[i] if not any(w.startswith(x + ".") for x in where[i])]
    k, el, n = s["keys"], s["electronics"], counts(s)
    front, up, step = k["front_naturals_top"], k["sharp_above_naturals"], k["step_between_rows"]
    s["face"]["heights"] = {"front_naturals": front, "front_sharps": round(front + up, 3), "back_naturals": round(front + step, 3), "back_sharps": round(front + step + up, 3)}
    near, far = s["face"]["front_row"]["cap_y"]
    k["white_cap"] = [k["white_front_width"], round(far - near, 3)]
    for b in el["blocks"]:
        b.setdefault("chip", f"{n['sensors'].get(b['board'])} sensors, {n['lights'].get(b['board'])} lights")
    size = {b["name"]: f"{b['layers']} layers, {b['size'][0]:g} x {b['size'][1]:g} mm" + (" and an ear" if b.get("ear") else "") for b in el["boards"]}
    long = sorted(c["length"] for c in el["cables"])
    size["Flat cable"] = f"{el['cable_ways']} ways, {', '.join(map(str, long[:-1]))} and {long[-1]} mm long"
    for p in s["parts"]:
        if p["part"] in size:
            p["made_of"] = f"{size[p['part']]}; {p['made_of']}"
    return s


def counts(s):
    """How many keys, sensors and lights there are, on which board, worked out from the face."""
    f, e = s["face"], s["electronics"]
    row = lambda r: len(f[r]["naturals_x"]) + len(f[r]["sharps_x"])
    front, back, knobs = row("front_row"), row("back_row"), len(f["knobs"]["x"])
    eight = len(f["eight"]["columns_x"]) * len(f["eight"]["rows_y"])
    ring, strip, se = s["knobs"]["lights_each"], f["strip"]["lights"], e["sensing"]
    boards = ("Front key board", "Back key board", "Light board")
    sensors = dict(zip(boards, ((front + eight) * se["a_key"] + se["the_wheel"], back * se["a_key"], knobs * se["a_knob"])))
    small = {"rings and rims": knobs * ring, "wheel": s["wheel"]["lights"], "eight": eight}
    lights = dict(zip(boards, (front + eight + s["wheel"]["lights"], back, knobs * ring + 2 * strip)))
    lines = dict(zip(boards, (3 * (front + eight + s["wheel"]["lights"]), 3 * back, 3 * knobs * ring + 2 * strip)))
    return dict(front=front, back=back, keys=front + back, eight=eight, knobs=knobs, switches=front + back + eight, strip=strip, small=sum(small.values()),
                under_keys=front + back, sensors=sensors, all_sensors=sum(sensors.values()), lights=lights, all_lights=sum(lights.values()), lines=lines,
                fast=(front + back + eight) * se["a_key"] + se["the_wheel"])


def sha(*things):
    """One fingerprint of files, and of any words given with them."""
    h = hashlib.sha256()
    for x in things:
        h.update(x.encode() + b"\0" if isinstance(x, str) else str(x.relative_to(ROOT)).encode() + b"\0" + x.read_bytes() + b"\0")
    return h.hexdigest()[:16]


def costs(s):
    """What one instrument costs at 1,000 and at 10,000, in dollars, worked out from [[parts]]."""
    c, groups, parts, making, freight = s["cost"], {}, [0, 0], [0, 0], [0, 0]
    for p in s["parts"]:
        line = [p["number"] * e for e in p["each"]]
        groups.setdefault(p["group"], [0, 0])
        for i in (0, 1):
            groups[p["group"]][i] += line[i]
            if p["part"] == FREIGHT:
                freight[i] += line[i]
            elif p["group"] in MAKING:
                making[i] += line[i]
            else:
                parts[i] += line[i]
    scrap = [parts[i] * c["scrap_share"] for i in (0, 1)]
    built = [parts[i] + scrap[i] + making[i] for i in (0, 1)]
    duty = [built[i] * c["duty_share"] for i in (0, 1)]
    landed = [built[i] + duty[i] + freight[i] for i in (0, 1)]
    once = [sum(x["range"][i] for x in s["paid_once"]) for i in (0, 1)]
    price = c["price"]["dollars"]
    kept = [[price - landed[i] - once[k] / RUNS[i] for k in (1, 0)] for i in (0, 1)]      # least, most
    read = [sum(p["number"] * p["each"][i] for p in s["parts"] if p["price"] == "read") for i in (0, 1)]
    return dict(groups=groups, parts=parts, scrap=scrap, making=making, freight=freight, built=built, duty=duty, landed=landed,
                once=once, price=price, kept=kept, rule=[c["retail_multiple"] * x for x in landed], read=read)


def power(s):
    p = s["power"]
    out = {}
    for k in ("normal", "flat_out"):
        watts = sum(b[k] for b in p["budget"]) / (1 - p["conversion_share"])
        out[f"{k}_watts"], out[f"{k}_hours"] = watts, p["watt_hours"] * p["usable_share"] / watts
    return out


def firmware(s):
    e = s["electronics"]["sensing"]
    return {"latency_ms": sum(x["milliseconds"] for x in s["firmware"]["latency"]),
            "scan_us": (counts(s)["fast"] + e["slow_channels_a_pass"]) * e["microseconds_a_reading"], "pass_us": 1e6 / e["passes_a_second"]}


# ---- colour: how far apart two of them look (CIEDE2000, Sharma, Wu and Dalal), and contrast (WCAG)
def _rgb(h):
    return [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _lab(h):
    r, g, b = [_lin(v) for v in _rgb(h)]
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > (6 / 29) ** 3 else t / (3 * (6 / 29) ** 2) + 4 / 29
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def colour_distance(p, q):
    (L1, a1, b1), (L2, a2, b2) = _lab(p), _lab(q)
    cb = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    g = 0.5 * (1 - math.sqrt(cb ** 7 / (cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + g) * a1, (1 + g) * a2
    c1, c2 = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1, h2 = math.degrees(math.atan2(b1, a1p)) % 360, math.degrees(math.atan2(b2, a2p)) % 360
    dh = 0 if c1 * c2 == 0 else (h2 - h1 if abs(h2 - h1) <= 180 else (h2 - h1 - 360 if h2 > h1 else h2 - h1 + 360))
    dH = 2 * math.sqrt(c1 * c2) * math.sin(math.radians(dh / 2))
    lb, cbp = (L1 + L2) / 2, (c1 + c2) / 2
    hb = h1 + h2 if c1 * c2 == 0 else ((h1 + h2) / 2 if abs(h1 - h2) <= 180 else (h1 + h2 + (360 if h1 + h2 < 360 else -360)) / 2)
    t = (1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb))
         + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63)))
    rc = 2 * math.sqrt(cbp ** 7 / (cbp ** 7 + 25 ** 7))
    sl = 1 + 0.015 * (lb - 50) ** 2 / math.sqrt(20 + (lb - 50) ** 2)
    sc, sh = 1 + 0.045 * cbp, 1 + 0.015 * cbp * t
    rt = -math.sin(math.radians(60 * math.exp(-((hb - 275) / 25) ** 2))) * rc
    return math.sqrt(((L2 - L1) / sl) ** 2 + ((c2 - c1) / sc) ** 2 + (dH / sh) ** 2 + rt * ((c2 - c1) / sc) * (dH / sh))


def contrast(a, b):
    lum = lambda h: sum(w * _lin(v) for w, v in zip((0.2126, 0.7152, 0.0722), _rgb(h)))
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


if __name__ == "__main__":          # the drawings read the spec through this: python3 tools/instrument.py [file]
    print(json.dumps(load(*sys.argv[1:2])))
