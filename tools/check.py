"""Holds everything in this repository to one design: spec/instrument.toml. Runs on every push. Any line it prints is a failure.

It fails if the spec contradicts itself or the 3D model, if a page or a picture was not made from the spec as it stands, if a design
that was turned down turns up anywhere outside the short list of refusals, or if something private is about to be made public.

Usage: python3 tools/check.py"""
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import instrument as I
import model
import rendered
import render

ROOT = I.ROOT
WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split())}
EVIDENCE = ("> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has "
            "changed since. The design is only in `spec/instrument.toml`.")


def number(x):
    x = x.replace(",", "").lower()
    return WORDS[x] if x in WORDS else float(x)


def at(s, path):
    for k in re.findall(r"[^.\[\]]+", path):
        s = s[int(k)] if isinstance(s, list) else s[k]
    return s


def strings(t, path=""):
    """Every text in the spec, with where it stands. An entry of a list is named by its id or name."""
    if isinstance(t, str):
        yield path, t
    elif isinstance(t, dict):
        for k, v in t.items():
            yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(t, list):
        for i, v in enumerate(t):
            name = v.get("id") or v.get("name") or i if isinstance(v, dict) else i
            yield from strings(v, f"{path}[{name}]")


# ---- 1. The spec on its own: nothing missing, nothing pointing nowhere

def record(s):
    out = []
    if s.get("schema") != 3:
        out.append(f"the spec's schema is {s.get('schema')}, these tools read 3")
    ids = {}
    for kind, prefix in (("decisions", "D-"), ("requirements", "R-"), ("sources", "S-"), ("tests", "T-"), ("questions", "Q-"), ("hard_problems", "HP-"), ("parts", "P-")):
        for x in s[kind]:
            if not x["id"].startswith(prefix) or x["id"] in ids:
                out.append(f"{x['id']} in [[{kind}]] is used twice or is of the wrong kind")
            ids[x["id"]] = kind
    D = {d["id"]: d for d in s["decisions"]}
    order = [(I.SETTLED[::-1].index(d["status"]), d["id"]) for d in s["decisions"] if d["status"] in I.SETTLED]
    if order != sorted(order):
        out.append("[[decisions]] are out of order: the owner's, then the decided, then the proposed, each by number")
    for d in s["decisions"]:
        if d["status"] not in s["record"]["statuses"]:
            out.append(f"{d['id']} has a status nobody defined: {d['status']}")
        need = {"owner": ("quote",), "decided": ("why",), "proposed": ("why", "costs")}[d["status"]]
        out += [f"{d['id']} is {d['status']} and has no {k}" for k in need + ("title", "date") if not d.get(k)]
        if not d["where"]:
            out.append(f"{d['id']} is cited by no section: the design does not carry it out")
        if "waits_for" in d and ids.get(d["waits_for"]) != "questions":
            out.append(f"{d['id']} waits for {d['waits_for']}, which is not an open question: draw it, or name what it waits for")
    # every D-, R-, S-, T-, Q- number mentioned anywhere has to exist, here and in the pages people read
    texts = list(strings(s)) + [(str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")) for p in live()]
    page, cited = "spec/SPEC.md", set()           # the page made from the spec is read too: a tool can write something false about a true spec
    for where, t in texts + [(page, (ROOT / page).read_text(encoding="utf-8"))]:
        for i in re.findall(r"\b(?:D-\d{3}|R-\d{2}|S-\d{2}|T-\d\b|Q-\d{2}|HP-\d)", t):
            if i not in ids:
                out.append(f"{where} points to {i}, which does not exist")
            if not (where.endswith(".id") or where.startswith("sources") or where == page):
                cited.add(i)
        for i, said in re.findall(r"(D-\d{3}), (owner|decided|proposed)\b", t):
            if i in D and D[i]["status"] != said:
                out.append(f"{where} calls {i} {said}; it is {D[i]['status']}")
        for said, those in re.findall(rf"({'|'.join(render.STATUS.values())})[:,] (D-\d{{3}}(?:, D-\d{{3}})*)", t):
            out += [f"{where} puts {i} under \"{said}\"; it is {D[i]['status']}" for i in those.split(", ") if i in D and render.STATUS[D[i]["status"]] != said]
    out += [f"{x['id']} is a source nothing rests on" for x in s["sources"] if x["id"] not in cited]
    out += [f"{x['id']} has neither a page nor a note" for x in s["sources"] if not (x.get("url") or x.get("note"))]
    out += [f"[[turned_down]] '{x['what']}' lacks {k}" for x in s["turned_down"] for k in ("what", "by", "date", "why", "instead", "never") if k not in x]
    if s["updated"] < max(d["date"] for d in s["decisions"] + s["requirements"]):
        out.append(f"the spec says it was updated on {s['updated']}, and holds newer words than that")
    return out


# ---- 2. The face: what the owner ruled, and that nothing touches anything else

def face(s):
    out, f, b, k, n = [], s["face"], s["body"], s["keys"], I.counts(s)
    fr, br, w, e, kn, sc, st = (f[x] for x in ("front_row", "back_row", "wheel", "eight", "knobs", "screen", "strip"))
    wx, wy, r = *w["centre"], w["diameter"] / 2
    # the owner's face (D-080), in numbers
    if len(e["rows_y"]) != 2 or len(e["columns_x"]) != 4 or len(e["near_row"]) != 4 or len(e["far_row"]) != 4:
        out.append("the eight must stand in two rows of four (D-080)")
    if not max(fr["naturals_x"]) + k["white_front_width"] / 2 < wx - r < wx + r < min(e["columns_x"]) - e["cap"][0] / 2:
        out.append("beside the front row comes the wheel, and to its right the eight (D-080)")
    if set(f) - {"status", "decisions", "rule", "exact_places", "sharps_switch_further_back", "front_row", "back_row", "wheel", "eight", "knobs", "screen", "strip", "heights"}:
        out.append(f"[face] holds something the owner's face does not (D-080): {sorted(f)}")
    # nothing overlaps, and everything is on the metal
    boxes = []
    for name, row in (("front", fr), ("back", br)):
        y0, y1 = row["cap_y"]
        boxes += [(f"{name} white key {i + 1}", x - k["white_front_width"] / 2, y0, x + k["white_front_width"] / 2, y1, "white") for i, x in enumerate(row["naturals_x"])]
        boxes += [(f"{name} sharp {i + 1}", x - k["sharp"][0] / 2, y1 - k["sharp"][1], x + k["sharp"][0] / 2, y1, "sharp") for i, x in enumerate(row["sharps_x"])]
    boxes += [("the wheel", wx - r, wy - r, wx + r, wy + r, "wheel"), ("the wheel's deck", wx - w["deck"][0] / 2, wy - w["deck"][1] / 2, wx + w["deck"][0] / 2, wy + w["deck"][1] / 2, "deck")]
    boxes += [(name, x - e["cap"][0] / 2, y - e["cap"][1] / 2, x + e["cap"][0] / 2, y + e["cap"][1] / 2, "eight")
              for y, names in zip(e["rows_y"], (e["near_row"], e["far_row"])) for x, name in zip(e["columns_x"], names)]
    for p, q in combinations(boxes, 2):
        if {p[5], q[5]} in ({"white", "sharp"}, {"wheel", "deck"}):
            continue                             # a sharp stands between two white keys, and the wheel on its deck
        if min(p[3], q[3]) - max(p[1], q[1]) > 0.001 and min(p[4], q[4]) - max(p[2], q[2]) > 0.001:
            out.append(f"{p[0]} and {q[0]} overlap")
    half = b["metal_width"] / 2
    out += [f"{x[0]} hangs over the edge" for x in boxes if x[1] < -half or x[3] > half or x[2] < 0 or x[4] > b["hood_front_edge"][0]]
    ring = s["knobs"]["ring_from_centre"][1]
    hood = [(f"knob {i + 1}", x - ring, kn["up_the_slope"] - ring, x + ring, kn["up_the_slope"] + ring) for i, x in enumerate(kn["x"])]
    hood += [("the screen", sc["centre_x"] - sc["window"][0] / 2, sc["up_the_slope"] - sc["window"][1] / 2, sc["centre_x"] + sc["window"][0] / 2, sc["up_the_slope"] + sc["window"][1] / 2),
             ("the strip", st["first_x"] - 1, st["up_the_slope"] - 0.8, st["last_x"] + 1, st["up_the_slope"] + 0.8)]
    out += [f"{p[0]} and {q[0]} overlap" for p, q in combinations(hood, 2) if min(p[3], q[3]) > max(p[1], q[1]) and min(p[4], q[4]) > max(p[2], q[2])]
    if not (sorted(kn["x"])[3] < sc["centre_x"] < sorted(kn["x"])[4]):
        out.append("the screen stands between knobs 4 and 5")
    # sums
    say = lambda ok, what: None if ok else out.append(what)
    say(abs(b["metal_width"] + 2 * b["end_thickness"] - b["width"]) < 0.01, "the metal and its two ends do not make the width")
    say(abs(b["metal_depth"] + sum(b["ends_reach"]) - b["depth"]) < 0.01, "the metal and what the ends reach do not make the depth")
    say(abs(st["last_x"] - st["first_x"]) / (st["lights"] - 1) > 2.5, "the strip's lights stand closer than they can be soldered")
    say(n["front"] == 12 and n["back"] == 20, "two rows alike: 12 keys in front and 20 behind (D-001, D-005)")
    say(s["tracks"]["count"] == n["knobs"], "one track under each knob (D-060)")
    say(s["tracks"]["clips"]["each_track"] == n["eight"] == s["tracks"]["sections"]["count"], "the eight are a knob's clips, or the sections (D-093)")
    say(k["row_pitch"] == round(br["switch_y"] - fr["switch_y"], 3) == round(fr["cap_y"][1] - fr["cap_y"][0] + 1, 3), "a key as long as the owner asked (D-006), and a millimetre between the rows")
    say(s["tracks"]["default_bars"] in s["tracks"]["lengths"], "a loop starts from a length that is not on offer")
    for m in s["strip"]["metres"]:
        say((len(m["bar"]) + 1) * m["bars"] <= st["lights"], f"{m['bars']} bars of {m['metre']} need more than {st['lights']} lights")
        say(len(m["bar"]) == int(m["metre"].split("/")[0]), f"{m['metre']} does not have {len(m['bar'])} beats")
        say(m["shows"].startswith(str(m["bars"])), f"{m['metre']}: the words say something else than {m['bars']} bars")
    say(all(x in e["near_row"] + e["far_row"] for y in s["eight"]["seams"] for x in y["keys"].split(" + ")), "[eight].seams names a key that is not there")
    # colours: a promise is measured, not believed
    c, lit = s["colours"], s["screen"]["layout"]["function_colours"]
    kinds = {x: c[x] for x in ("drums", "bass", "chords", "lead", "pad", "mic", "line")}
    for (p, x), (q, y) in combinations(kinds.items(), 2):
        say(I.colour_distance(x, y) >= 14, f"{p} and {q} look too alike ({I.colour_distance(x, y):.1f})")
    near = float(re.search(r"\(([\d.]+) in CIEDE2000", next(d["note"] for d in s["decisions"] if d["id"] == "D-041"))[1])
    say(abs(near - I.colour_distance(c["bass"], lit["V"])) < 0.05, f"D-041 says {near}; it measures {I.colour_distance(c['bass'], lit['V']):.1f}")
    return out


# ---- 3. The works: counts, wires, chips and budgets

def works(s):
    out, el, n, fw, pw = [], s["electronics"], I.counts(s), I.firmware(s), I.power(s)
    say = lambda ok, what: None if ok else out.append(what)
    pins, sen, lig = el["second"], el["sensing"], el["lights"]
    used, names = sum(x["number"] for x in pins["pins"]), [b["name"] for b in el["boards"]]
    say(used <= pins["pins_there"], f"{used} pins used of {pins['pins_there']}")
    pin = lambda word: next(x["number"] for x in pins["pins"] if word in x["use"])
    drivers, switches = sum(lig["drivers"].values()), sum(sen["switches"].values())
    say(pin("analogue") == switches, f"{pin('analogue')} analogue pins for {switches} sixteen-way switches")
    say(pin("groups of sensors") == len(sen["groups"]), "one power pin for each group of sensors")
    say(pin("light drivers") == drivers + 3, f"the light drivers need clock, data, enable and {drivers} selects")
    for b, count in n["sensors"].items():
        say(count <= 16 * sen["switches"].get(b, 0), f"{b}: {count} sensors for {sen['switches'].get(b, 0)} sixteen-way switches")
    for b, lines in n["lines"].items():
        say(lines <= lig["places_a_driver"] * lig["drivers"].get(b, 0), f"{b}: {lines} lines of light for {lig['drivers'].get(b, 0)} drivers of {lig['places_a_driver']}")
    say(set(lig["drivers"]) | set(sen["switches"]) <= set(names), "a driver or a switch is on a board that is not there")
    say(fw["scan_us"] < fw["pass_us"], f"a pass takes {fw['scan_us']} microseconds and has {fw['pass_us']}")
    for c in el["cables"]:
        say(sum(x["ways"] for x in c["carries"]) == el["cable_ways"], f"{c['name']}: {sum(x['ways'] for x in c['carries'])} ways in a cable of {el['cable_ways']}")
    blocks = {b["id"]: b for b in el["blocks"]}
    for b in el["blocks"]:
        say(b["board"] in names or b["id"] == "battery", f"{b['name']} is on a board that is not there: {b['board']}")
    for x in el["links"]:
        say(x["from"] in blocks and x["to"] in blocks and x["sort"] in ("hands", "sound", "data", "power"), f"a link goes nowhere: {x['from']} to {x['to']}")
    say(set(blocks) == {x[k] for x in el["links"] for k in ("from", "to")}, "a block in [[electronics.blocks]] is linked to nothing")
    # what the main processor is given is said the same way wherever it is named
    named = {"memory": "1 GB LPDDR4", "storage": "8 GB eMMC"}
    for i, words in named.items():
        for where, t in ((f"[electronics.main].{i}", el["main"][i]), (f"the block '{blocks[i]['name']}'", blocks[i]["chip"]), ("the parts list", next((p["part"] for p in s["parts"] if p["part"].lower().startswith(i)), ""))):
            say(words in t, f"{where} does not say {words}")
    # every chip named anywhere in the works is in the parts list, or was weighed and left out
    parts = " ".join(" ".join(str(p.get(k, "")) for k in ("maker", "second", "part")) for p in s["parts"])
    weighed = " ".join(" ".join(d.get("considered", [])) for d in s["decisions"]) + s["electronics"]["main"]["if_the_gate_fails"]
    for where, t in strings({k: s[k] for k in ("electronics", "sound_path", "power", "firmware", "keys", "knobs", "wheel", "screen", "tests")}):
        for chip in re.findall(r"\b(?=[A-Z0-9-]*\d{2})(?=[A-Z0-9-]*[A-Z]{2})[A-Z][A-Z0-9-]{4,}\b", t):
            say(chip in parts or chip in weighed or re.match(r"(LPDDR|C69300|D-\d|R-\d|S-\d)", chip), f"{where} names {chip}, which is not in the parts list")
    # power and memory
    load = next(x for x in s["power"]["budget"] if "sensors" in x["load"])
    say(abs(load["flat_out"] - n["all_sensors"] * sen["milliamps_a_sensor"] * 3.3 / 1000) < 0.01, f"every sensor on takes {n['all_sensors'] * sen['milliamps_a_sensor'] * 3.3 / 1000:.2f} W, not {load['flat_out']}")
    say(pw["normal_hours"] >= 5, f"T-7 asks for five hours of play; the sums give {pw['normal_hours']:.1f}")
    room = s["firmware"]["room"]
    bars, bpm, said = re.search(r"of (\d+) bars at (\d+) beats a minute, stereo, take about (\d+) MB", room["memory"]).groups()
    mb = s["tracks"]["count"] * int(bars) * 4 * 60 / int(bpm) * 48000 * 2 * 4 / 1e6
    say(abs(mb - int(said)) < 3, f"[firmware.room].memory says {said} MB; it comes to {mb:.0f}")
    clips, bars, bpm, said = re.search(r"all (\d+) clips .*?, (\d+) bars at (\d+) beats a minute, takes about ([\d.]+) GB", room["storage"]).groups()
    gb = int(clips) * int(bars) * 4 * 60 / int(bpm) * 48000 * 2 * 3 / 1e9
    say(int(clips) == s["tracks"]["count"] * s["tracks"]["clips"]["each_track"] and abs(gb - float(said)) < 0.05, f"[firmware.room].storage says {clips} clips and {said} GB; it comes to {gb:.2f}")
    return out


# ---- 4. A number said in words is the number it repeats

def said(s):
    f, n, k, p = s["face"], I.counts(s), s["keys"], {x["part"].split(":")[0]: x for x in s["parts"]}
    D = {d["id"]: i for i, d in enumerate(s["decisions"])}
    P = {x["part"]: i for i, x in enumerate(s["parts"])}
    el, t = s["electronics"], s["tracks"]
    part = lambda start: next(i for w, i in P.items() if w.startswith(start))
    pins = sum(x["number"] for x in el["second"]["pins"])
    watts = next(x["flat_out"] for x in s["power"]["budget"] if "sensors" in x["load"])
    line = lambda *names: sum(s["parts"][part(w)]["number"] * s["parts"][part(w)]["each"][0] for w in names)
    clips = t["count"] * t["clips"]["each_track"]
    table = [
        ("production_power", r"(\w+) tracks that hold anything, (\d+) clips in (\w+) sections", [t["count"], clips, t["sections"]["count"]]),
        ("body.closing", r"two ends and (\w+) screws", [s["parts"][part("End screw")]["number"]]),
        ("knobs.ring", r"(\w+) windows in four groups of four", [s["knobs"]["lights_each"] - 4]),
        ("electronics.second.pins[2].use", r"the (\w+) groups of sensors", [len(el["sensing"]["groups"])]),
        ("electronics.second.pins[3].use", r"data, (\w+) selects", [sum(el["lights"]["drivers"].values())]),
        ("electronics.lights.dimming", r"at least ([\d,]+) refreshes", [round(1e6 / 216, -2)]),
        ("power.other_supplies", r"^(\w+) small boosts", [s["parts"][part("Boost supply")]["number"]]),
        (f"parts[{part('Foot strip')}].part", r"240 x 6 x ([\d.]+) mm", [s["body"]["feet"]]),
        (f"decisions[{D['D-006']}].title", r"(\d+) mm", [k["row_pitch"]]),
        (f"decisions[{D['D-007']}].title", r"([\d.]+) mm wide", [k["sharp"][0]]),
        (f"decisions[{D['D-104']}].title", r"([\d.]+) mm above", [k["sharp_above_naturals"]]),
        (f"decisions[{D['D-104']}].why", r"still stands ([\d.]+) mm", [round(k["sharp_above_naturals"] - k["travel"], 3)]),
        (f"decisions[{D['D-008']}].title", r"(\d+) mm apart", [k["white_pitch"]]),
        (f"decisions[{D['D-008']}].why", r"fit in (\d+) mm", [s["body"]["width"]]),
        (f"decisions[{D['D-009']}].title", r"(\d+) mm higher", [k["step_between_rows"]]),
        (f"decisions[{D['D-009']}].why", r"sharps by ([\d.]+) mm", [round(k["step_between_rows"] - k["sharp_above_naturals"], 3)]),
        (f"decisions[{D['D-014']}].title", r"(\d+) bars", [t["default_bars"]]),
        (f"decisions[{D['D-052']}].why", r"for ([\d.]+) dollars", [round(line("Tapper, ", "Tapper's driver"), 2)]),
        (f"decisions[{D['D-086']}].why", r"under all (\d+)", [n["switches"]]),
        (f"decisions[{D['D-053']}].costs", r"about (\d+) dollars in parts, (\d+) of them", [round(sum(x["number"] * x["each"][0] for x in s["parts"] if x["group"] == "Sockets")), round(line("6.35 mm socket"))]),
        (f"decisions[{D['D-089']}].costs", r"about (\d+) dollars", [round(line("Battery pack", "Battery's steel tin"))]),
        (f"decisions[{D['D-090']}].costs", r"about (\d+) dollars", [round(line("Speaker amplifier", "Speaker, ", "Speaker's holder", "Leads to the two speakers"))]),
        (f"decisions[{D['D-105']}].note", r"as it was, ([\d.]+) mm high\. Drawn, it is ([\d.]+)", [s["body"]["height"], round(s["body"]["height"] - 3.8, 3)]),
        (f"decisions[{D['D-094']}].title", r"(\d+) even lights", [n["strip"]]),
        (f"decisions[{D['D-096']}].considered[3]", r"(\d+) pins where (\d+) are needed", [30, pins]),
        (f"decisions[{D['D-097']}].why", r"All (\d+) sensors at full speed draw ([\d.]+) W", [n["all_sensors"], watts]),
        (f"decisions[{D['D-101']}].title", r"(\d+) dollars", [s["cost"]["price"]["dollars"]]),
    ]
    out = []
    for path, pattern, want in table:
        m = re.search(pattern, at(s, path), re.I)
        if not m:
            out.append(f"{path} no longer says what tools/check.py reads there: bring the check up to date")
        elif [number(x) for x in m.groups()] != [float(x) for x in want]:
            out.append(f"{path} says {', '.join(m.groups())}; it should be {', '.join(render.num(x) for x in want)}")
    # and wherever a file counts something the design has a number of, in words or in figures, it is that number
    how_many = {"knobs": {n["knobs"], n["knobs"] - 1}, "tracks": {t["count"]}, "clips": {t["clips"]["each_track"], clips}, "sections": {t["sections"]["count"]}, "processors": {2}, "boards": {len(el["boards"]), len(el["boards"]) - 1, 2},
                "chord keys": {n["eight"]}, "keys": {n["front"], n["back"], n["keys"], n["eight"], n["switches"], 2}, "sensors": {n["all_sensors"], *n["sensors"].values(), el["sensing"]["a_knob"], el["sensing"]["the_wheel"]}, "even lights": {n["strip"]}, "light drivers": {sum(el["lights"]["drivers"].values())}}
    count = re.compile(r"(?<![\w.-])(\d+|" + "|".join(WORDS) + r") (" + "|".join(sorted(how_many, key=len, reverse=True)) + r")\b", re.I)
    about_others = re.compile(r"^(turned_down|requirements|sources|rivals|tests|strength)|\.(quote|asked|considered)\b")
    for where, words in [(w, x) for w, x in strings(s) if not about_others.search(w)] + [(str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")) for p in live() if (p.parts[-2] != "source" or ".tab." in p.name) and p.name != "check.py"]:
        for a, what in count.findall(words):
            if number(a) not in how_many[what.lower()] and number(a) > 1:
                out.append(f"{where} says '{a} {what}'; the design has {' or '.join(str(x) for x in sorted(how_many[what.lower()]))}")
    return out


# ---- 5. The parts: every one decided and priced, and as many as the design holds

def parts(s):
    out, n, el = [], I.counts(s), s["electronics"]
    for i, p in enumerate(s["parts"], 1):
        where = f"{p['id']} {p['part']}"
        if p["id"] != f"P-{i:02d}":
            out.append(f"{where}: the parts are numbered in order")
        out += [f"{where} has no {k}" for k in ("group", "part", "number", "each", "price", "basis") if p.get(k) in (None, "", [])]
        if p["price"] not in ("read", "estimate"):
            out.append(f"{where}: a price is read or it is an estimate")
        if p["price"] == "read" and not (p.get("maker") and re.match(r"LCSC C\d+$", p.get("shop", "")) and "in stock" in p["basis"]):
            out.append(f"{where}: a price that was read names the maker, the shop's number and the stock")
        if not (p.get("maker") or p.get("made_of") or p["group"] in I.MAKING | {"Power", "Boards and cables", "Screen", "Body"}):
            out.append(f"{where}: says neither who makes it nor what it is made of")
        if len(p["each"]) != 2 or not 0 < p["each"][1] <= p["each"][0]:
            out.append(f"{where}: two prices, at 1,000 and at 10,000, the second no higher")
    number = {p["part"].split(":")[0].split(",")[0]: p["number"] for p in s["parts"]}
    first = lambda w: next((p["number"] for p in s["parts"] if p["part"].startswith(w)), None)
    sockets = [x["socket"] for x in s["back"]["sockets"]]
    whites = sum(len(s["face"][r]["naturals_x"]) for r in ("front_row", "back_row"))
    for start, want in (("White key", whites), ("Line of light", whites), ("Leveller", whites), ("Pale sharp", n["keys"] - whites), ("Chord key", n["eight"]), ("Low-profile magnetic", n["switches"]),
                        ("Magnetic sensor", n["all_sensors"]), ("Sixteen-way switch", sum(el["sensing"]["switches"].values())), ("Power switch for a group", len(el["sensing"]["groups"])),
                        ("Colour light, 1 x 1", n["small"]), ("Colour light, brighter", n["under_keys"]), ("White light", n["strip"]), ("Red light", n["strip"]), ("Light driver", sum(el["lights"]["drivers"].values())),
                        ("Knob, cap", n["knobs"]), ("Plug for a flat cable", 2 * len(el["cables"])), ("Flat cable", len(el["cables"])), ("6.35 mm socket", sockets.count("6.35 mm")), ("3.5 mm socket", sockets.count("3.5 mm")),
                        ("USB-C socket", sockets.count("USB-C")), ("Putting the key trays", n["switches"])):
        if first(start) != want:
            out.append(f"the parts list has {first(start)} of '{start}', the design {want}")
    if number and s["cost"]["read_on"] > s["updated"]:
        out.append("prices were read after the spec was last updated")
    return out


# ---- 6. What was turned down stays away; what is private stays out

def tracked():
    """Every file that is, or is about to be, in the repository."""
    names = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    return [ROOT / x for x in sorted(set(names)) if (ROOT / x).is_file()]


def readable(p):
    return p.suffix.lower() in {".md", ".toml", ".py", ".js", ".sh", ".yml", ".yaml", ".txt", ".json", ".csv", ".html", ".css"}


def live():
    """The files that speak for the design, but for the spec itself, which is read text by text, and the pages made from it. tools/prove.py
    is left out too: it breaks the design on purpose, to see that this check notices."""
    made = {ROOT / "spec" / "SPEC.md", ROOT / "spec" / "parts.csv", I.SPEC, rendered.LIST, ROOT / "tools" / "prove.py"}
    return [p for p in tracked() if readable(p) and p not in made and "research" not in p.relative_to(ROOT).parts[:1]]


def refused(s):
    out, never = [], [(w, x["what"]) for x in s["turned_down"] for w in x["never"]]
    quoted = re.compile(r"^(turned_down|requirements)|\.(quote|asked|considered)\b|^sources|^rivals")
    texts = [(w, t) for w, t in strings(s) if not quoted.search(w)] + [(str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")) for p in live()]
    for where, t in texts:
        for word, what in never:
            m = re.search(rf"(?<![\w-]){re.escape(word)}s?(?![\w-])", t, re.I)
            if m:
                out.append(f"{where} says '{m[0]}': {what.lower()} was turned down")
    return out


def private():
    out = []
    here = re.compile(r"(?<![\w.-])/(?:tmp|root|home)/|[A-Z]:\\Users|" + "claude" + r"\.ai/(?:artifact|code/artifact|code/session)")
    for p in tracked():
        if not readable(p):
            continue
        name, t = str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")
        if p != ROOT / "tools" / "check.py":
            out += [f"{name} holds a path or a link that is nobody's business: {m[0]}" for m in here.finditer(t)][:3]
            out += [f"{name} holds an address: write to nobody from here" for m in re.finditer(r"\b(?!sales@|info@|support@)[\w.+-]+@[\w-]+\.(?:com|net|org|io|co|me|dev)\b", t)][:3]
    return out


# ---- 7. Every page and picture comes from the spec as it stands

def pages(s):
    out = []
    texts, _ = render.outputs(s)
    for path, want in texts.items():
        if not path.exists() or path.read_text(encoding="utf-8") != want:
            out.append(f"{path.relative_to(ROOT)} is not what the spec says now: run tools/build.sh")
    out += rendered.problems()
    listed = (ROOT / "research" / "README.md").read_text(encoding="utf-8")
    for p in tracked():
        parts = p.relative_to(ROOT).parts
        if parts[0] == "research" and p.suffix == ".md" and p.name != "README.md":
            head = p.read_text(encoding="utf-8")[:1200]
            if EVIDENCE not in head:
                out.append(f"{'/'.join(parts)} must open by saying that it is evidence, not the design")
            if f"`{parts[1]}{'/' if len(parts) > 2 else ''}`" not in listed:
                out.append(f"{'/'.join(parts)} is not in research/README.md")
        if parts[0] == "spec" and p.name not in ("instrument.toml", "SPEC.md", "spec.pdf", "parts.csv"):
            out.append(f"{'/'.join(parts)}: spec/ holds the design and what is rendered from it, and nothing else")
    # whatever names a file here names one that is there: the spec, a page, a tool
    for where, t in [*strings(s), *((str(p.relative_to(ROOT)), p.read_text(encoding="utf-8")) for p in [*live(), ROOT / "spec" / "SPEC.md"])]:
        named = [("", x) for x in re.findall(r"(?<![\w./{-])((?:spec|tools|drawings|model|research)/[\w.*-][\w./*-]*[\w*])(?![\w{])", t)]
        if where.endswith(".md"):
            named += [(str(Path(where).parent), x) for x in re.findall(r"\]\(([^)#:]+)\)|^\| `((?!spec|tools|drawings|model|research)[\w./*-]+\.\w+)`", t, re.M) for x in x if x]
        for folder, name in named:
            if not any(True for _ in ROOT.glob(str(Path(folder) / name) if not name.startswith("../") else str((ROOT / folder / name).resolve().relative_to(ROOT)))):
                out.append(f"{where} points to {name}, which is not there")
    return out


def main():
    s = I.load()
    checks = (("The spec on its own", record), ("The face", face), ("The works", works), ("Numbers in words", said), ("The parts", parts), ("The 3D model", model.disagreements),
              ("What was turned down", refused), ("What is private", lambda _: private()), ("Pages and pictures", pages))
    bad = 0
    for title, check in checks:
        found = list(dict.fromkeys(check(s)))
        bad += len(found)
        print(f"{title}: {'fine' if not found else len(found)}")
        for x in found:
            print(f"  - {x}")
    print(f"\n{'One design, everywhere.' if not bad else f'{bad} to put right.'} Revision {s['revision']}, {len(s['decisions'])} decisions, {len(s['parts'])} parts.")
    return bad


if __name__ == "__main__":
    sys.exit(bool(main()))
