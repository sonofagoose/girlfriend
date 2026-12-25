"""Reads the sizes, places and words the 3D model is built from, out of model/source, and compares them with the spec.
tools/check.py runs it, so the model and the spec can never show two designs."""
import math
import re

import instrument as I
import measured

SOURCE = I.ROOT / "model" / "source"
NUM = r"-?\d+(?:\.\d+)?"
NEAR = 0.006                                    # two sizes that differ by less than this are the same size


def text(name):
    return (SOURCE / f"{name}.txt").read_text(encoding="utf-8")


def param(part, name):
    m = re.search(rf"^\s*param {name}: \w+ = ({NUM})", text(f"{part}.part"), re.M)
    if not m:
        raise LookupError(f"model/source/{part}.part.txt has no size called {name}")
    return float(m[1])


def let(part, name):
    """A list of places: written out as [[x, y], ...], as one [x, y], or as row(from: [x, y], to: [x, y], count: n)."""
    m = re.search(rf"^\s*let {name} = (.+)$", text(f"{part}.part"), re.M)
    if not m:
        raise LookupError(f"model/source/{part}.part.txt has no places called {name}")
    r = re.match(rf"row\(from: \[({NUM}), ({NUM})\], to: \[({NUM}), ({NUM})\], count: (\d+)\)", m[1])
    if r:
        x0, y0, x1, y1, n = *map(float, r.groups()[:4]), int(r[5])
        return [[x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * i / (n - 1)] for i in range(n)]
    pairs = [[float(a), float(b)] for a, b in re.findall(rf"\[({NUM}), ({NUM})\]", m[1])]
    return pairs[0] if not m[1].startswith("[[") else pairs


def first(part, pattern, what):
    m = re.search(pattern, text(f"{part}.part"))
    if not m:
        raise LookupError(f"model/source/{part}.part.txt: cannot find {what}")
    return [float(x) for x in m.groups()]


def numbers(sentence, unit):
    """The numbers in a sentence that carry a unit."""
    return [float(x) for x in re.findall(rf"({NUM}) {unit}\b", sentence)]


def words(part):
    """Every word printed by a part, with where its middle is."""
    return {w: [float(x), float(y)] for w, x, y in re.findall(rf'text\("([^"]+)".*?at: \[({NUM}), ({NUM})\]', text(f"{part}.part"))}


def uses():
    """What the assembly is put together from: name -> (part file, copies)."""
    return {n: (f, int(c or 1)) for n, f, c in re.findall(r'^\s*use (\w+) = part\("(\w+)\.part"(?:, copies: (\d+))?', text("main.asm"), re.M)}


def only_light_or_print(part):
    return "mass 0 g" in text(f"{part}.part")


def places(s):
    """(what, what the spec says, what the model says), for everything both of them state."""
    b, f, k = s["body"], s["face"], s["keys"]
    out = []
    say = lambda what, spec, model: out.append((what, spec, model))
    # ---- the body and its ends
    length, depth, end, tilt = param("body", "length"), param("body", "depth"), param("cheek", "thick"), param("body", "tilt")
    foot, proud = let("body", "foot"), param("cheek", "proud")
    back_edge = first("cheek", rf"path\(\[1, -1\.6\], line\(\[153, -1\.6\]\), arc\(\[({NUM}), 0\.4\]", "the end's back edge")[0]
    front_edge = first("cheek", rf"line\(\[({NUM}), 0\.9\]\)", "the end's front edge")[0]
    slope = math.radians(tilt)
    crest = param("body", "crest_r")
    top = foot[1] + 47 * math.sin(slope) - crest * math.cos(slope) + crest + proud
    feet = first("foot", rf"extrude\(plan, ({NUM})\)", "the foot's height")[0]
    say("body.width", b["width"], length + 2 * end)
    say("body.depth", b["depth"], back_edge - front_edge)
    say("body.height", b["height"], round(top + feet, 1))
    say("body.metal_width", b["metal_width"], length)
    say("body.metal_depth", b["metal_depth"], depth)
    say("body.end_thickness", b["end_thickness"], end)
    say("body.ends_reach", b["ends_reach"], [-front_edge, back_edge - depth])
    say("body.floor", b["floor"], param("body", "floor_t"))
    say("body.back_wall", b["back_wall"], param("body", "wall_t"))
    say("body.front_lip_height", b["front_lip_height"], param("body", "lip_h"))
    say("body.hood_slope_degrees", b["hood_slope_degrees"], tilt)
    say("body.hood_front_edge", b["hood_front_edge"], foot)
    say("body.feet", b["feet"], feet)
    # ---- the keys
    back = f["sharps_switch_further_back"]
    for row, plate, board in (("front_row", "front_plate", "front_board"), ("back_row", "back_plate", "back_board")):
        r = f[row]
        white, black = [[x, r["switch_y"]] for x in r["naturals_x"]], [[x, r["switch_y"] + back] for x in r["sharps_x"]]
        for part in (plate, board):
            say(f"face.{row}, white keys ({part})", white, let(part, "naturals"))
            say(f"face.{row}, sharps ({part})", black, let(part, "sharps"))
    head_w, head_l, head_y = first("white_key", rf"head = rect\(({NUM}), ({NUM}), center: \[0, ({NUM})\]", "the key's head")
    tail = first("white_key", rf"\[tail_right, ({NUM})\]\, \[tail_left, ({NUM})\]", "the key's tail")[0]
    for row in ("front_row", "back_row"):
        y = f[row]["switch_y"]
        say(f"face.{row}.cap_y", f[row]["cap_y"], [y + head_y - head_l / 2, y + tail])
    naturals = let("back_plate", "naturals")
    z = {w: float(v) for w, v in re.findall(rf"frame (\w+)_plate_at = place\(origin: \[0, 0, ({NUM})\]", text("main.asm"))}
    sheet, cap, above = param("front_plate", "thick"), first("white_key", rf"let top = ({NUM})", "the key's top")[0], param("black_key", "above")
    travel = {float(x) for x in re.findall(rf"= prismatic\(.*?limit: -({NUM})\.\.0\)", text("main.asm"))}
    say("keys.row_pitch", k["row_pitch"], naturals[0][1] - let("front_plate", "naturals")[0][1])
    say("keys.white_pitch", k["white_pitch"], naturals[1][0] - naturals[0][0])
    say("keys.white_front_width", k["white_front_width"], head_w)
    say("keys.sharp", k["sharp"], [param("black_key", "width"), param("black_key", "length")])
    say("keys.sharp_above_naturals", k["sharp_above_naturals"], above)
    say("keys.step_between_rows", k["step_between_rows"], z["back"] - z["front"])
    say("keys.travel", [k["travel"]], sorted(travel))
    h = f["heights"]
    for what, plate, up in (("front_naturals", "front", 0), ("front_sharps", "front", above), ("back_naturals", "back", 0), ("back_sharps", "back", above)):
        say(f"the height of the {what.replace('_', ' ')}", h[what], z[plate] + sheet + cap + up)
    # ---- the wheel and the eight
    w, e = f["wheel"], f["eight"]
    for part in ("front_plate", "front_board"):
        say(f"face.wheel.centre ({part})", w["centre"], let(part, "wheel"))
        say(f"face.eight, where they are ({part})", [[x, y] for y in e["rows_y"] for x in e["columns_x"]], let(part, "eight"))
    say("face.wheel.diameter", w["diameter"], param("wheel", "wheel_d"))
    say("face.wheel.deck", w["deck"], [param("deck", "width"), param("deck", "depth")])
    say("face.wheel.printed", sorted(w["printed"]), sorted(re.sub(r" +", " ", x) for x in words("deck_art")))
    say("face.eight.cap", e["cap"], [param("tab_key", "width"), param("tab_key", "length")])
    printed = [x for x, _ in sorted(words("tab_word").items(), key=lambda x: x[1][0])]
    say("face.eight, their names", e["near_row"] + e["far_row"], printed)
    place = dict(re.findall(r"joint \w+_word = fixed\(tabs\[(\d)\]\.\w+, (word_\w+)\.seat", text("main.asm")))
    number = dict(re.findall(r'use (word_\w+) = part\("tab_word\.part", word: (\d)', text("main.asm")))
    say("face.eight, each name on its own key", list(range(8)), [int(number[place[str(i)]]) for i in range(8)])
    lip = words("lip_words")
    for line in e["printed_on_the_lip"]:
        word, a, c = re.match(r"(\w+) under (\w+) and (\w+)", line).groups()
        x = [e["columns_x"][e["near_row"].index(n)] for n in (a, c)]
        say(f"face.eight.printed_on_the_lip, {word}", sum(x) / 2, lip[word][0] if word in lip else None)
    # ---- the hood
    kn, sc, st = f["knobs"], f["screen"], f["strip"]
    for part in ("light_mask", "light_board", "hood_face"):
        say(f"face.knobs ({part})", [[x, kn["up_the_slope"]] for x in kn["x"]], let(part, "knobs"))
    say("face.knobs.diameter", kn["diameter"], param("knob", "knob_d"))
    say("knobs.ring_from_centre", s["knobs"]["ring_from_centre"], [param("light_mask", "ring_in"), param("light_mask", "ring_out")])
    ring, rim = first("light_board", r"ring = spin\(.*?count: (\d+)\)", "the ring's lights")[0], first("light_board", r"rim = spin\(.*?count: (\d+)\)", "the rim's lights")[0]
    say("knobs.lights_each", s["knobs"]["lights_each"], ring + rim)
    say("wheel.lights", s["wheel"]["lights"], first("front_board", r"under_wheel = move\(spin\(.*?count: (\d+)\)", "the wheel's lights")[0])
    win = first("light_mask", rf"screen_window = rect\(({NUM}), ({NUM}), center: \[({NUM}), ({NUM})\]", "the screen's window")
    say("face.screen", [*sc["window"], sc["centre_x"], sc["up_the_slope"]], win)
    say("screen.panel.glass", s["screen"]["panel"]["glass"], first("screen", rf"rect\(({NUM}), ({NUM}), center", "the glass"))
    lights = [[st["first_x"] + (st["last_x"] - st["first_x"]) * i / (st["lights"] - 1), st["up_the_slope"]] for i in range(st["lights"])]
    say("face.strip (light_mask)", lights, let("light_mask", "crest"))
    say("face.strip (light_board)", lights, let("light_board", "crest_lights"))
    # ---- the back
    body = text("body.part")
    holes = body[body.index("sketch back_holes_plan"):body.index("back_holes = cut")]
    cut = []
    for line in holes.splitlines():
        for d, x, y in re.findall(rf"circle\(d: ({NUM}), center: \[({NUM}), ({NUM})\]\)", line):
            if float(d) > 5:                    # the smaller ones are for the socket's screws
                cut.append([float(x), float(y), float(d)])
        for a, c, x, y in re.findall(rf"rect\(({NUM}), ({NUM}), center: \[({NUM}), ({NUM})\]", line):
            cut.append([float(x), float(y), float(a), float(c)])
        for d, at in re.findall(rf"repeat\(circle\(d: ({NUM})\), at: \[(.*?\])\]", line):
            cut += [[float(x), float(y), float(d)] for x, y in re.findall(rf"\[({NUM}), ({NUM})\]", at)]
    sockets = s["back"]["sockets"]
    say("back.sockets, the holes in the back wall", [[x["x"], x["up"], *x["hole"]] for x in sockets], sorted(cut))
    say("back.sockets, the names marked over them", {x["label"]: -x["x"] for x in sockets}, {n: v[0] for n, v in words("back_words").items()})
    # ---- boards, cables, battery, plates
    size = {x["name"]: x for x in s["electronics"]["boards"]}
    say("Main board's size", size["Main board"]["size"], [param("main_board", "length"), param("main_board", "depth")])
    for name, part in (("Light board", "light_board"), ("Front key board", "front_board"), ("Back key board", "back_board")):
        say(f"{name}'s size", size[name]["size"], [param(part, "length"), first(part, rf"edge = rect\(length, ({NUM})", "the board's depth")[0]])
    cable = lambda part: first(part, rf"20 ways, 0\.5 mm apart, ({NUM}) mm long", "the cable's length")[0]
    say("electronics.cables, their lengths", [x["length"] for x in s["electronics"]["cables"]], [cable(f"cable_{x}") for x in ("front", "main", "lights", "screen")])
    cell = first("battery", rf"left = rect\(({NUM}), ({NUM})", "a cell")
    said = re.search(rf"({NUM}) x ({NUM}) x ({NUM}) mm each", s["power"]["battery"])
    say("power.battery, the size of a cell", [float(x) for x in said.groups()] if said else None, [*cell, param("battery", "cell_t")])
    made = {p["part"].split(":")[0].split(",")[0]: p.get("made_of", "") for p in s["parts"]}
    thick = lambda part, pattern: [float(x) for x in re.findall(pattern, made[part])]
    say("parts, the key plate's thickness", thick("Key plate", rf"hard, ({NUM}) mm"), [sheet])
    say("parts, the leveller's wire", thick("Leveller under each white key", rf"steel, ({NUM}) mm"), [param("leveller", "wire_d")])
    say("parts, an end's thickness", thick("End", rf"orange, ({NUM}) mm"), [end])
    say("parts, the thickness of each board", [thick(x, rf"black, ({NUM}) mm")[0] for x in size], [param(x, "thick") for x in ("main_board", "light_board", "front_board", "back_board")])
    say("look.keys, the line of light", [float(x) for x in re.findall(rf"({NUM}) mm line of light", s["look"]["keys"])], [param("white_key", "line_w")])
    return out


def same(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[x], b[x]) for x in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < NEAR
    return a == b


# The words that name a material. A part's line in the parts list must hold each one that its shape in the model holds.
STUFF = ["ABS", "polycarbonate", "acetal", "oil-filled", "silicone", r"\d\d Shore A", "301", "304", "stainless", "spring steel", "steel", "C69300", "brass", "acrylic", "clear", "smoked", "tint", "cast", "extruded", "fluorescent orange",
         "FR4", "polyimide", "foam", "ferrite", "neodymium", "6063-T5", "aluminium", "polyester", "copper", "milky", "charcoal"]


def materials(s):
    """Every part whose line in the parts list and whose shape in the model are made of two different things."""
    out, used = [], uses()
    for p in s["parts"]:
        for n in (n for n in p.get("model", []) if p.get("made_of") and n in used):
            stuff = re.search(r'^\s*material "([^"]+)"', text(f"{used[n][0]}.part"), re.M)[1]
            if "ink" in stuff.lower() or "laser mark" in stuff.lower():
                continue
            lost = [m[0] for w in STUFF if (m := re.search(rf"(?<!\w){w}(?!\w)", stuff, re.I)) and m[0].lower() not in p["made_of"].lower()]
            if lost:
                out.append(f"{p['id']} {p['part']}: the 3D model's {n} is {stuff}, the parts list says {p['made_of']}")
    return out


def disagreements(s):
    """Every place where the spec and the 3D model say two different things, and every part one has and the other has not."""
    out = [f"{what}: the spec says {a}, the 3D model {b}" for what, a, b in places(s) if not same(a, b)]
    used = uses()
    named = {}
    for p in s["parts"]:
        for n in p.get("model", []):
            if n in named:
                out.append(f"{p['id']} and {named[n]} both claim the model's {n}")
            named[n] = p["id"]
            if n not in used:
                out.append(f"{p['id']} {p['part']}: the 3D model has no {n}")
        copies = [used[n][1] for n in p.get("model", []) if n in used]
        sums = {0}
        for c in copies:
            sums |= {x + c for x in sums}
        if copies and p["number"] not in sums:
            out.append(f"{p['id']} {p['part']}: {p['number']} in the parts list, {copies} in the 3D model")
    out += [f"the 3D model's {n} is in no line of the parts list" for n, (f, _) in used.items() if n not in named and not only_light_or_print(f)]
    return out + materials(s) + measured.problems(s)


if __name__ == "__main__":
    spec = I.load()
    bad = disagreements(spec)
    print("\n".join(bad) or f"the spec and the 3D model agree on all {len(places(spec))} things they both state")
    raise SystemExit(bool(bad))
