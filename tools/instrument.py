"""Loads spec/instrument.toml and works out what follows from it: every formula, who decided each section, the sensors and lights on each
board, cost, power, delay, colours. Every other tool and drawing reads the spec through load(), so there is one reading of it."""
import copy
import hashlib
import json
import math
import tomllib
from pathlib import Path

import formulas

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec" / "instrument.toml"
MEASURED = ROOT / "model" / "measured.json"
MAKING = {"Building, packing and shipping"}          # the group that is work and boxes, not parts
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


def raw():
    """The spec as it is typed: its formulas still formulas, and its words with the names of the numbers they quote."""
    return tomllib.loads(SPEC.read_text(encoding="utf-8"))


def load(given=None):
    """The spec, or one like it that raw() gave, with what follows from it worked out, so none of it is typed twice: every formula; what the
    3D tool measured ("measured"); a section's status, which is that of the least settled decision it rests on; the places each decision
    reaches ("where"); counts, money, power and delay ("worked"); every number quoted in words; and the parts' numbers, by their order."""
    s = copy.deepcopy(given or raw())
    s["measured"] = json.loads(MEASURED.read_text(encoding="utf-8"))
    formulas.Sheet(s).fill()
    for row in ("front_row", "back_row"):
        r = s["face"][row]
        r["naturals_x"], r["sharps_x"] = [p[0] for p in r["naturals"]], [p[0] for p in r["sharps"]]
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
    for t in s["strength"]["tests"]:
        t |= s["measured"]["tests"].get(t["id"], {})
    s["worked"] = {"counts": counts(s), "cost": costs(s), "power": power(s), "firmware": firmware(s), "pins": sum(x["number"] for x in s["electronics"]["second"]["pins"]),
                   "colours": {"bass_and_fifth": colour_distance(s["colours"]["bass"], s["screen"]["layout"]["function_colours"]["V"])}}
    import shapes                                    # it reads the spec through this file, so it is only asked for here
    played, filled, kinds = shapes.lit(s)
    s["worked"] |= {"rays": shapes.sunburst(s), "loops": shapes.loops(s), "played": [k["note"] for k in played], "filled_in": [k["note"] for k in filled], "kinds": [k["word"] for k in kinds]}
    formulas.words(s, s)
    el, n = s["electronics"], s["worked"]["counts"]
    board = {b["name"]: b["id"] for b in el["boards"]}
    for b in el["blocks"]:
        if "chip" not in b:
            b["chip"] = f"{n['sensors_on'][board[b['board']]]} sensors, {n['lights_on'][board[b['board']]]} lights"
    size = {b["name"]: f"{b['layers']} layers, {num(b['size'][0])} x {num(b['size'][1])} mm" + (" and an ear" if b.get("ear") else "") for b in el["boards"]}
    long = sorted(c["length"] for c in el["cables"])
    size["Flat cable"] = f"{el['cable_ways']} ways, {', '.join(map(str, long[:-1]))} and {long[-1]} mm long"
    for i, p in enumerate(s["parts"], 1):
        p["key"], p["id"] = p["id"], f"P-{i:02d}"
        if p["part"] in size:
            p["made_of"] = f"{size[p['part']]}; {p['made_of']}"
    return s


def counts(s):
    """[counts], and how many sensors, lights and lines of light each board carries, by the board's id."""
    c, se, wheel, ring = s["counts"], s["electronics"]["sensing"], s["wheel"]["lights"], s["knobs"]["lights_each"]
    under, hood = c["front"] + c["eight"] + wheel, c["knobs"] * ring
    on = lambda front, back, light: {"front": front, "back": back, "light": light}
    lights = on(under, c["back"], hood + 2 * c["strip"])
    return c | dict(sensors_on=on((c["front"] + c["eight"]) * se["a_key"] + se["the_wheel"], c["back"] * se["a_key"], c["knobs"] * se["a_knob"]),
                    lights_on=lights, lights=sum(lights.values()), lines_on=on(3 * under, 3 * c["back"], 3 * hood + 2 * c["strip"]),
                    read_every_pass=c["switches"] * se["a_key"] + se["the_wheel"])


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
            if p.get("key", p["id"]) == "sea_freight":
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
            "scan_us": (counts(s)["read_every_pass"] + e["slow_channels_a_pass"]) * e["microseconds_a_reading"], "pass_us": 1e6 / e["passes_a_second"]}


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


if __name__ == "__main__":          # the drawings read the spec through this: python3 tools/instrument.py
    print(json.dumps(load()))
