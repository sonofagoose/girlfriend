"""Builds the 3D model out of spec/instrument.toml, the one source: the sheet of sizes, every part, the assembly, the strength tests,
the pages beside the model and its two pictures, all as the 3D tool's own files.

    python3 tools/shapes.py FOLDER     writes them into FOLDER and removes what is no longer made
    python3 tools/shapes.py            only makes them in memory, and prints the shapes' fingerprint

It needs nothing but Python, so GitHub can tell whether the measured results still belong to these shapes. Only the screen's picture
needs more: tools/screen_outlines.py draws it."""
import json
import math
import re
import sys
import textwrap
from pathlib import Path

import formulas as F
import instrument as I

LETTERS = "cdefgab"
KEY_WORDS = {"Maj": "maj", "Min": "minor", "Sus": "sus", "Dim": "dim", "M7": "maj7", "7": "dom7", "9": "nine", "6": "six"}       # a joint's name can't start with a figure
FIGURES = {"modulus": "MPa", "yield": "MPa", "ultimate": "MPa"}


# ------------------------------------------------------------------------------------------------------------- the moment shown
def loops(s):
    """The tracks of [moment], with how many of a ring's windows have gone by: bar 6, beat 3 is five bars and a half into the song."""
    m, windows = s["moment"], s["knobs"]["windows"]
    now = m["bar"] - 1 + (m["beat"] - 1) / m["beats_in_a_bar"]
    out = []
    for t in m["tracks"]:
        gone = now % t["bars"] if t.get("bars") else 0
        out.append(t | {"gone": gone, "lit": math.ceil(gone / t["bars"] * windows - 1e-9) if t.get("bars") else 0})
    return out


def rings(s):
    """One part for the lit windows of each ring, and one for the dim ones."""
    word, dim, n = {"mic": "voice", "line": "line in"}, s["knobs"]["dim"], s["knobs"]["windows"]
    out = []
    for t in loops(s):
        name, bars = word.get(t["sound"], t["sound"]), t.get("bars")
        if t.get("muted"):
            out.append({"file": f"ring_{t['sound']}", "name": f"Ring, {name}, muted", "about": f"The {name} loop is muted, so all its bars are dim and its rim stays lit.",
                        "colour": f"{t['sound']} {dim['muted']}%", "first": 1, "last": n, "knob": t["knob"]})
        elif bars:
            says = f"{bars} bars, {I.num(t['gone'])} gone."
            out.append({"file": f"ring_{t['sound']}_gone", "name": f"Ring, {name}, bars gone", "about": f"{says} Bars gone are bright, clockwise from the top.",
                        "colour": t["sound"], "first": 1, "last": t["lit"], "knob": t["knob"]})
            out.append({"file": f"ring_{t['sound']}_left", "name": f"Ring, {name}, bars to come", "about": f"{says} Bars to come are dim, so a ring always holds the whole loop.",
                        "colour": f"{t['sound']} {dim['to_come']}%", "first": t["lit"] + 1, "last": n, "knob": t["knob"]})
    return out


def rims(s):
    return [{"file": f"halo_{t['sound']}", "name": f"Rim light, {t['sound']}", "colour": t["sound"], "knob": t["knob"],
             "about": "A muted loop. A click brings it back." if t.get("muted") else "The sound in your hands, on an empty knob."}
            for t in s["moment"]["tracks"] if t.get("muted") or t.get("in_hand")]


# ------------------------------------------------------------------------------------------------------------- the parts
def put_in(v, own):
    """<file>, <first> and so on in a family's lines are each member's own words."""
    if isinstance(v, str):
        return re.sub(r"<(\w+)>", lambda m: str(own[m[1]]) if m[1] in own else m[0], v)
    return v


def entries(s):
    """file name -> what [shapes] says about it. Families are written out one by one, and <bar> and the like are those of [moment]."""
    m, out = s["moment"], {}
    now = {"bar": m["bar"], "beat": m["beat"], "wheel": m["wheel"], "wheel_next": m["wheel"] + 1, "wheel_lights": s["wheel"]["lights"],
           "key_dim": s["colours"]["key_dim"], "wheel_dim": s["wheel"]["dim"], "strip_dim": s["strip"]["dim"]["waiting"]}
    for file, e in s["shapes"].items():
        many = {"rings": rings, "rims": rims}[e["each"]](s) if isinstance(e.get("each"), str) else e.get("each")
        for own in many or [{"file": file}]:
            one = {k: v for k, v in e.items() if k != "each"} | own
            one = {k: put_in(v, now) for k, v in one.items()}
            one["colour"] = colour(s, one["colour"])
            out[own["file"]] = {k: put_in(v, one) for k, v in one.items()}
    return out


def colour(s, c):
    """'#5a5c62' is itself, 'gold' stands under [colours], 'drums 35%' is that light turned down, and a dotted name is a place in the spec."""
    name, _, share = c.partition(" ")
    hexed = name if name.startswith("#") else F.look(s, name if "." in name else f"colours.{name}")
    part = float(share.rstrip("%")) / 100 if share else 1
    return "#" + "".join(f"{math.floor(int(hexed[i:i + 2], 16) * part + 0.5):02x}" for i in (1, 3, 5))


def material(s, key, word="material"):
    m = s["materials"][key]
    return f'{word} "{m["name"]}" (density: {m["density"]:g} g/mm3' + "".join(f", {k}: {m[k]:g} {u}" for k, u in FIGURES.items() if k in m) + ")"


def to_buy(s, file, e):
    """What to order. A part that says nothing else is ordered by the maker and number in the parts list."""
    if "order" in e:
        return F.filled(s, e["order"])
    for p in s["parts"]:
        if file in p.get("shapes", []):
            what = p["part"] if p["part"][1:2].isupper() else p["part"][0].lower() + p["part"][1:]       # a name such as USB-C keeps its capitals
            return ", ".join(x for x in (p.get("maker", ""), what) if x)
    return ""


def in_quotes(s, text):
    """Words printed on a part come from the spec: "{face.wheel.printed[0]}"."""
    return re.sub(r'"[^"\n]*"', lambda m: F.filled(s, m[0]), text)


def body_of(s, given, text):
    """A shape's lines in the 3D tool's language, with the shared sheet and the formulas it uses on top."""
    mine, text = F.for_shape(given, in_quotes(s, text.strip("\n")))
    sheet = ['  use sizes = part("sizes.part")'] if "sizes." in text or mine else []
    return "\n".join(sheet + mine + [text.rstrip()])


def part(s, given, file, e):
    out = ["partdown 3", f'part "{e["name"]}" {{']
    out += [f"  // {x}" for x in e.get("about", "").strip().split("\n") if x]
    out += [f"  // rough: {e['rough']}"] if "rough" in e else []
    out += ["  " + material(s, e["material"]), f'  color "{e["colour"]}"']
    if "made" in e:
        out += [f"  made by {e['made']}"] + ([f"  or made by {e['or_made']}"] if "or_made" in e else [])
    else:
        out += ["  bought", f'  designation "{to_buy(s, file, e)}"']
    out += ["  mass 0 g"] if e.get("weightless") else [f"  mass {e['grams']:g} g"] if "grams" in e else []
    return "\n".join(out + ["", body_of(s, given, e["shape"]), "}"]) + "\n"


# ------------------------------------------------------------------------------------------------------------- the assembly
def keys(s):
    """Every key: its name, its row, its place in the row, the cap it wears, and its number among the switch stems and the white keys."""
    whites, sharps, eight, used = [], [], [], {}
    f = s["face"]
    for row in ("front", "back"):
        r = f[f"{row}_row"]
        octave = int(re.match(r"C(\d)", r["notes"])[1])
        n = len(r["naturals"])
        for i in range(n):
            letter = LETTERS[i % 7]
            last = row == "back" and i == n - 1
            cap = f"{letter}_end_keys" if last else f"{letter}_keys[{used.setdefault(letter, 0)}]"
            used[letter] = used.get(letter, 0) + (not last)
            whites.append({"key": f"{letter}{octave + i // 7}", "row": row, "at": i, "cap": cap, "note": f"{letter.upper()}{octave + i // 7}"})
        for i in range(len(r["sharps"])):
            w = s["keys"]["sharp_after_white"][i]
            sharps.append({"key": f"{LETTERS[w % 7]}s{octave + w // 7}", "row": row, "at": i, "cap": f"{row}_sharps[{i}]", "note": f"{LETTERS[w % 7].upper()}♯{octave + w // 7}"})
    words = f["eight"]["near_row"] + f["eight"]["far_row"]
    for i, w in enumerate(words):
        far = i >= len(f["eight"]["near_row"])
        eight.append({"key": KEY_WORDS[w], "word": w, "row": "front", "at": i, "far": int(far), "seat": "seat_far" if far else "seat", "side": "far" if far else "near", "in_row": i - 4 * far, "cap": f"tabs[{i}]"})
    count = 0
    for row in ("front", "back"):                                      # the stems are numbered row by row, whites before sharps, the eight last
        for k in [k for k in whites if k["row"] == row] + [k for k in sharps if k["row"] == row]:
            k["stem"], count = count, count + 1
    for k in eight:
        k["stem"], count = count, count + 1
    for i, k in enumerate(whites + sharps + eight):
        k["line"] = i
    for kind in (whites, sharps):
        for i, k in enumerate(kind):
            k |= {"n": i, "is_sharp": int(kind is sharps)}
    return whites, sharps, eight


def lit(s):
    """What is lit in [moment]: the keys the hand plays, the notes the instrument fills in, and the kinds of chord that are on."""
    m, (whites, sharps, eight) = s["moment"], keys(s)
    by_note = {k["note"]: k for k in whites + sharps}
    played = [by_note[n] for n in m["played"]]
    filled = [by_note[n] for n in m["chord"]["notes"] if n not in m["played"]]
    kinds = [k for w in m["eight"] for k in eight if k["word"] == w]
    return played, filled, kinds


def in_the_key(s):
    """The keys whose notes belong to the key of [moment]."""
    m, (whites, sharps, _) = s["moment"], keys(s)
    half_step = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    of = lambda name: (half_step[name[0]] + ("♯" in name) - ("♭" in name)) % 12
    scale = {(of(m["key"]) + k) % 12 for k in ((0, 2, 4, 5, 7, 9, 11) if m["mode"] == "major" else (0, 2, 3, 5, 7, 8, 10))}
    return [k for k in whites + sharps if of(k["note"]) in scale]


def assembly(s, given):
    a, (whites, sharps, eight) = given["assembly"], keys(s)
    played, filled, kinds = lit(s)
    many = {
        "each_white_key": whites, "each_sharp": sharps, "each_of_the_eight": eight,
        "each_knob": [{"n": i + 1, "at": i} for i in range(len(s["face"]["knobs"]["x"]))],
        "each_ring": [{"n": r["file"], "at": r["knob"] - 1} for r in rings(s) + rims(s)],
        "each_in_the_key": in_the_key(s), "each_played": [k | {"i": i} for i, k in enumerate(played)], "each_filled_in": [k | {"i": i} for i, k in enumerate(filled)],
        "each_kind_on": [k | {"i": i} for i, k in enumerate(kinds)]}
    text = a["shape"]
    for name, all_of_them in many.items():
        lines = "\n".join(put_in(a[name].strip("\n"), k) for k in all_of_them)
        text = re.sub(rf"^ *<{name}>$", lambda m: lines, text, flags=re.M)
    counts = {"played": len(played), "filled_in": len(filled), "kinds_on": len(kinds), "caps": len(whites) + len(sharps) + len(eight), "whites": len(whites), "sharps": len(sharps)}
    text = put_in(text, counts)
    left = re.findall(r"<\w+>", text)
    if left:
        raise SystemExit(f"the assembly has {left[0]}, which tools/shapes.py does not fill")
    return "\n".join(["partdown 3", f'assembly "{a["name"]}" {{', body_of(s, given, text), "}"]) + "\n"


def uses(text):
    """What an assembly is put together from: the name in it -> (the shape's file, how many)."""
    return {n: (f, int(c or 1)) for n, f, c in re.findall(r'^\s*use (\w+) = (?:part|assembly)\("(\w+)\.(?:part|asm)"(?:, copies: (\d+))?', text, re.M)}


def screen_now(s, given):
    a = given["assembly"]["screen_now"]
    names = [f[5:] for f in entries(s) if f.startswith("show_") and f != "show_back"]
    lines = "\n".join(put_in(a["each_colour"].strip("\n"), {"n": n}) for n in names)
    return "\n".join(["partdown 3", f'assembly "{a["name"]}" {{', re.sub(r"^ *<each_colour>$", lambda m: lines, F.filled(s, a["shape"]).strip("\n"), flags=re.M), "}"]) + "\n"


# ------------------------------------------------------------------------------------------------------------- the two pictures it prints
def sunburst(s):
    """The gold rays, as one path in millimetres from the screen's middle, y down: from every point round the gold field's edge towards the middle."""
    h, r = s["hood"], s["hood"]["rays"]
    wide, high = h["gold"][0] / 2, h["gold"][1]
    low = h["gold_middle"] - s["face"]["screen"]["up_the_slope"] - high / 2
    n, m = r["along"], r["up_a_side"]
    edge = [(-wide + 2 * wide * i / n, y) for i in range(n + 1) for y in (low + high, low)] + [(x, low + high * j / m) for j in range(1, m) for x in (wide, -wide)]
    out = []
    for x, y in edge:
        far = math.hypot(x, y)
        ux, uy = x / far, y / far
        thin, thick, start = r["thin"] / 2, (r["thick"][0] + r["thick"][1] * far / wide) / 2, r["start"]
        points = [(ux * start - uy * thin, uy * start + ux * thin), (x * 1.06 - uy * thick, y * 1.06 + ux * thick), (x * 1.06 + uy * thick, y * 1.06 - ux * thick), (ux * start + uy * thin, uy * start - ux * thin)]
        out.append("M" + "L".join(f"{a + 0:.3f} {-b + 0:.3f}" for a, b in points) + "Z")
    return "".join(out)


def sunburst_svg(s):
    moved = re.sub(r"(-?[\d.]+) (-?[\d.]+)", lambda m: f"{float(m[1]) + 150:.3f} {float(m[2]) + 40:.3f}", sunburst(s))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="300mm" height="80mm" viewBox="0 0 300 80"><path d="{moved}" fill="{s["colours"]["gold"]}"/></svg>\n'


# ------------------------------------------------------------------------------------------------------------- the strength tests
def with_unit(v, unit):
    return [f"{x:g} {unit}" if x else 0 for x in v]


def test(s, t):
    """One strength test in the 3D tool's own form. Every place and load comes from [strength], and so from the sizes."""
    out = {"title": t["title"], "format": "5.0", "target": s["strength"]["at_least"], "maxDeflection": f"{t['most_bend']:g} mm", "down": [0, 0, -1], "body": t["part"], "clamps": [], "forces": []}
    for c in t["held"]:
        out["clamps"].append({"name": c["name"], "faces": [with_unit(c["face"], "mm")]} | ({"rests": True} if c.get("rests") else {}) |
                             ({"between": {k: with_unit(v, "mm") for k, v in c["between"].items()}} if "between" in c else {}))
    for f in t["pushed"]:
        for i, at in enumerate(f["at"] if isinstance(f["at"][0], list) else [f["at"]]):
            out["forces"].append({"name": f["name"] + (f" {i + 1}" if isinstance(f["at"][0], list) else ""), "spot": with_unit(at, "mm"),
                                  "force": with_unit(f["newtons"], "N"), "supports": False})
    out["inputs"] = t["follows"]
    return json.dumps(out, ensure_ascii=False, indent=1) + "\n"


# ------------------------------------------------------------------------------------------------------------- all of it
def shapes(s, given):
    """Every file that decides what the model is: name -> text."""
    own = {f: e for f, e in entries(s).items()}
    out = {f"{f}.part": part(s, given, f, e) for f, e in own.items()}
    out["main.asm"], out["screen_now.asm"] = assembly(s, given), screen_now(s, given)
    used = [e["shape"] for e in own.values()] + [v for v in given["assembly"].values() if isinstance(v, str)]
    out["sizes.part"] = "\n".join(["partdown 3", 'part "Sizes" {', "  // Every size that two parts share, from the instrument's one spec file. Move one, and all that follows from it moves too.",
                                   *("  " + x for x in F.sheet(given, used)), "}"]) + "\n"
    out["sunburst.svg"] = sunburst_svg(s)
    return out


ONLY_LOOKS = re.compile(r'^\s*(?://|part "|assembly "|color "|designation "|bought$|made by |or made by ).*\n', re.M)


def fingerprint(s, given, looks=False):
    """One mark for all the shapes and the strength tests. A new name, colour, maker or remark leaves it as it is, since it changes no weight
    and no strength; with looks, those count too, since they are in the pictures and in the STEP file."""
    made = shapes(s, given) | {f"{t['id']}.test": test(s, t) for t in s["strength"]["tests"]}
    return I.sha(*(f"{n}\n{made[n] if looks else ONLY_LOOKS.sub('', made[n])}" for n in sorted(made)))


def project(s, given):
    """The whole 3D page but its screen picture: name -> text, as the page stores it."""
    import model_pages
    made = shapes(s, given)
    out = {f"{n}.txt": t for n, t in made.items()}
    out |= {f"{t['id']}.test.txt": test(s, t) for t in s["strength"]["tests"]}
    out |= {f"{n}.tab.txt": t for n, t in model_pages.outputs(s, made).items()}
    page = s["model"]["page"]
    out["design.json"] = json.dumps({"v": 1, "createdOnFiles": page["created"], "title": s["assembly"]["name"], "units": "engineering", "couldInjure": True, "risks": ["injury"], "suggest": page["suggest"],
                                     "safetyCheck": {"risks": ["injury"], "outcome": "done", "at": s["safety"]["checked_at"]}}, ensure_ascii=False, indent=1) + "\n"
    out["saved-views.json"] = json.dumps({"views": page["views"]}, ensure_ascii=False) + "\n"
    out["manifest.txt"] = json.dumps(page["manifest"]) + "\n"
    return out


def write(folder):
    import screen_outlines
    s, given, folder = I.load(), I.raw(), Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    made = project(s, given) | {"screen_am11.svg.txt": screen_outlines.svg(s)}
    for old in folder.iterdir():
        if re.search(r"\.(part|asm|tab|test|svg)\.txt$", old.name) and old.name not in made:
            old.unlink()
    for name, text in made.items():
        path = folder / name
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
    return made


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(f"{len(write(sys.argv[1]))} files of the 3D model written.")
    else:
        print(fingerprint(I.load(), I.raw()))
