"""Makes the 3D model out of the spec in one go, and holds what came out against the spec.

    python3 tools/model.py                 says whether the model has to be built again, and why
    python3 tools/model.py CAD FOLDER      builds it

CAD is the command of 3D Builds, the CAD tool, which Claude runs. This writes the whole 3D page into FOLDER/project and builds it, looks for
clashes at rest and in motion, plays its scenes, runs the strength tests, weighs every body and measures the outline. If all of that is well, it
keeps the results in model/measured.json, the STEP file and the three pictures. If not, it says what is wrong and keeps nothing. It takes
two minutes, and needs Python's fontTools, and Node with Playwright and the package three.

tools/check.py uses only problems(), which needs nothing but Python: do the results still belong to the shapes in the spec, did every size
come out as the spec says, and does the parts list hold every body, as often as the model does and of the same stuff."""
import gzip
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import instrument as I
import shapes as H

NUM = r"-?\d+(?:\.\d+)?"
NEAR = 0.06                                      # mm: the tool measures curves on a fine net of flat faces, so a round thing reads a little small

# The words that name a material. A part's line in the parts list must hold each one that its shape in the model holds.
STUFF = ["ABS", "polycarbonate", "acetal", "oil-filled", "silicone", r"\d\d Shore A", "301", "304", "stainless", "spring steel", "steel", "C69300", "brass", "acrylic", "clear", "smoked", "tint", "cast", "extruded", "fluorescent orange",
         "FR4", "polyimide", "foam", "ferrite", "neodymium", "6063-T5", "aluminium", "polyester", "copper", "milky", "charcoal"]


# ------------------------------------------------------------------------------------------------------------- what is held against the spec
def sizes(s):
    """What is measured on the finished model: its name, the number the spec gives it, the bodies, and what to take of the box round them all:
    x, y or z for how large it is, with 0 for its low side, 1 for its high side, m for its middle."""
    b, f, ends = s["body"], s["face"], ["cheek_left", "cheek_right"]
    first = {r: next(k["cap"] for k in H.keys(s)[0] if k["row"] == r) for r in ("front", "back")}
    out = [("width", b["width"], ends, "x"), ("depth", b["depth"], ends, "y"), ("height", b["height"], ends + ["feet"], "z"),
           ("the metal's width", b["metal_width"], ["body"], "x"), ("the metal's depth", b["metal_depth"], ["body"], "y"),
           ("the sockets behind the metal", b["metal_depth"] + b["sockets_stand_out"], ["socket_nuts"], "y1"),
           ("the front row's front edge", f["first_cap_y"], [first["front"]], "y0"), ("the wheel's diameter", f["wheel"]["diameter"], ["wheel"], "x"),
           ("the wheel's place", f["wheel"]["centre"][0], ["wheel"], "xm"), ("the wheel's distance from the front", f["wheel"]["centre"][1], ["wheel"], "ym"), ("a knob's diameter", f["knobs"]["diameter"], ["knobs[0]"], "x")]
    out += [(f"the top of the {r} {k}", f["heights"][f"{r}_{k}"], [first[r] if k == "naturals" else f"{r}_sharps"], "z1") for r in ("front", "back") for k in ("naturals", "sharps")]
    out += [(f"knob {i + 1}", x, [f"knobs[{i}]"], "xm") for i, x in enumerate(f["knobs"]["x"])]
    out += [(f"{k['word']}, one of the eight", f["eight"]["columns_x"][k["in_row"]], [k["cap"]], "xm") for k in H.keys(s)[2]]
    sockets = {x["id"]: x for x in s["back"]["sockets"]}
    out += [(f"the {i} socket", sockets[i]["x"], [f"large_sockets[{n}]"], "xm") for n, i in enumerate(i for i, x in sockets.items() if x["socket"] == "6.35 mm")]
    out.append(("the mic socket", sockets["mic"]["x"], ["mic_socket"], "xm"))
    return out


def materials(s, made):
    """Every part whose line in the parts list and whose shape in the model are made of two different things."""
    out = []
    for p in s["parts"]:
        for file in p.get("shapes", []) if p.get("made_of") else []:
            stuff = re.search(r'^\s*material "([^"]+)"', made[f"{file}.part"], re.M)[1]
            if "ink" in stuff.lower() or "laser mark" in stuff.lower():
                continue
            lost = [m[0] for w in STUFF if (m := re.search(rf"(?<!\w){w}(?!\w)", stuff, re.I)) and m[0].lower() not in p["made_of"].lower()]
            if lost:
                out.append(f"{p['id']} {p['part']}: its shape {file} is {stuff}, its line in the parts list says {p['made_of']}")
    return out


def in_the_parts_list(s, made):
    """The parts list and the model hold the same things, and as many of each."""
    out, line, used = [], {}, H.uses(made["main.asm"])
    files = {f for f, _ in used.values()}
    for p in s["parts"]:
        for file in p.get("shapes", []):
            if file in line:
                out.append(f"{p['id']} and {line[file]} both claim the shape {file}")
            line[file] = p["id"]
            if file not in files:
                out.append(f"{p['id']} {p['part']}: the 3D model does not use the shape {file}")
        copies = [sum(n for f, n in used.values() if f == file) for file in p.get("shapes", [])]
        sums = {0}
        for c in copies:
            sums |= {x + c for x in sums}
        if copies and p["number"] not in sums:
            out.append(f"{p['id']} {p['part']}: {p['number']} in the parts list, {copies} in the 3D model")
    light_or_ink = lambda f: f.startswith("screen_now") or f == "sizes" or "\n  mass 0 g\n" in made[f"{f}.part"]
    return out + [f"the 3D model's {f} is in no line of the parts list" for f in sorted(files) if f not in line and not light_or_ink(f)]


def problems(s, given):
    """Every place where the spec and the 3D model say two different things."""
    made, m = H.shapes(s, given), s["measured"]
    out = in_the_parts_list(s, made) + materials(s, made)
    if m["from"] != H.fingerprint(s, given):
        out.append("the shapes have changed since the 3D model was built, weighed and tested: run tools/build.sh with CAD and MODEL")
    for what, want, _, _ in sizes(s):
        got = m["sizes"].get(what)
        if got is None or abs(got - want) > NEAR:
            out.append(f"{what}: the spec says {I.num(want)} mm, the 3D model {got}")
    least, tests = s["strength"]["at_least"], {t["id"]: t for t in s["strength"]["tests"]}
    for t in tests.values():
        if "times_the_load" not in t:
            out.append(f"strength, {t['title'].lower()}: the test has not been run")
        elif t["times_the_load"] < least or t["bends_mm"] > t["most_bend"]:
            out.append(f"strength, {t['title'].lower()}: {t['times_the_load']} times the load and {t['bends_mm']} mm, where it has to be {least} times and {t['most_bend']} mm")
    return out + [f"the strength test {x} is not in the spec" for x in m["tests"] if x not in tests]


# ------------------------------------------------------------------------------------------------------------- making it
def boxes(listed):
    """Every body the tool lists, with its box and its weight."""
    out = {}
    for name, box, grams in re.findall(r'^"([^"]+)": about (.*? mm),.*?(?:, (' + NUM + r") g)?$", listed, re.M):
        out[name] = ([float(x) for x in re.findall(rf"({NUM})(?=\.\.|,| mm)", box)], float(grams or 0))
    return out


def side(all_boxes, names, which):
    """One side of the box round some bodies."""
    ours = [b for n, (b, _) in all_boxes.items() if n in names or n.split("[")[0] in names]
    k = 2 * "xyz".index(which[0])
    low, high = min(b[k] for b in ours), max(b[k + 1] for b in ours)
    return round({"": high - low, "0": low, "1": high, "m": (low + high) / 2}[which[1:]], 2)


def make(cad, folder):
    project, runs = folder / "project", folder / "runs"
    H.write(project)
    shutil.rmtree(runs, ignore_errors=True)

    def run(name, *options):
        here = runs / name
        shutil.copytree(project, here / "project")
        done = subprocess.run([cad, "project", *options], cwd=here, capture_output=True, text=True)
        (here / "said.txt").write_text(done.stdout + done.stderr, encoding="utf-8")
        return done.stdout + done.stderr
    s = I.load()
    tests = [t["id"] for t in s["strength"]["tests"]]
    whole = run("whole")                                                            # the others then find the shapes already built
    listed = Path(re.search(r"^All \d+ are in (\S+)", whole, re.M)[1]).read_text(encoding="utf-8")
    with ThreadPoolExecutor(4) as four:
        jobs = [("clashes", "--check", "no_collisions(sweep: [])"), ("motion", "--move"), ("scenes", "--try", "scenes.png"), ("step", "--step", "instrument.step"), ("built", "--built", "built.json"), *((t, "--test", t) for t in tests)]
        said = dict(zip([x[0] for x in jobs], four.map(lambda x: run(*x), jobs)))
    wrong = [] if "CHECK no_collisions(sweep: []): passes." in said["clashes"] else ["at rest: " + x for x in re.findall(r"^.*(?:OVERLAP|no_collisions).*$", said["clashes"], re.M)]
    wrong += [] if "No overlaps were found" in said["motion"] else ["in motion: " + x for x in re.findall(r"^.*(?:OVERLAP|^ERROR).*$", said["motion"], re.M)]
    known = re.compile(r'Cut files leave these out.*\["cheek\.part"\]|If you changed the design, other than|If the person asked for a redesign')       # the ends' screw heads are sunk deeper than a laser file may say
    wrong += [f"{name}: {x}" for name, words in (("the build", whole), ("the scenes", said["scenes"])) for x in re.findall(r"^ERROR .*$", words, re.M) if not known.search(x)]
    m = {"from": H.fingerprint(s, I.raw()), "each": {}, "tests": {}, "sizes": {}}
    all_boxes = boxes(listed)
    count = re.search(rf"^(\d+) bodies, ({NUM}) kg \(weight excludes the (\d+) with no material\)", whole, re.M)
    m |= {"bodies": int(count[1]), "only_light_or_print": int(count[3]), "grams": round(sum(g for _, g in all_boxes.values()))}
    for n, (_, grams) in all_boxes.items():
        m["each"][n.split("[")[0]] = m["each"].get(n.split("[")[0], 0) + grams
    m["each"] = {n: round(g, 1) for n, g in sorted(m["each"].items()) if g}
    for t in tests:
        bends, times = re.search(rf"Deflection: \w+, at ({NUM}) mm", said[t]), re.search(rf"Safety factor ({NUM})", said[t])
        if not (bends and times):
            wrong.append(f"{t}: the test gave no answer")
            continue
        m["tests"][t] = {"times_the_load": float(times[1]), "bends_mm": round(float(bends[1]), 2)}
    m["sizes"] = {what: side(all_boxes, names, which) for what, _, names, which in sizes(s)}
    print(f"{m['bodies']} bodies, {m['grams']} g; " + ", ".join(f"{t} {x['times_the_load']} times, {x['bends_mm']} mm" for t, x in m["tests"].items()))
    kept = I.MEASURED.read_text(encoding="utf-8")
    I.MEASURED.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    wrong += problems(I.load(), I.raw())
    if wrong:
        I.MEASURED.write_text(kept, encoding="utf-8")
        raise SystemExit("nothing is kept, since the model is not right:\n" + "\n".join(f"  - {x[:600]}" for x in wrong))
    with open(I.ROOT / "model" / "instrument.step.gz", "wb") as to, gzip.GzipFile(filename="", mode="wb", fileobj=to, compresslevel=9, mtime=0) as z:
        z.write((runs / "step" / "instrument.step").read_bytes())
    H.write(project)                                                                # its words name weights, which may be new
    for t in tests:                                                                 # each test as the tool finished it, with its answer
        for end in ("test", "stress"):
            shutil.copy(runs / t / "project" / f"{t}.{end}.txt", project)
    with ThreadPoolExecutor(3) as three:
        for done in three.map(lambda view: subprocess.run(["node", str(I.ROOT / "tools" / "model_pictures.js"), str(runs / "built" / "built.json"), view], capture_output=True, text=True), ("outside", "apart", "cut")):
            if done.returncode:
                raise SystemExit("a picture of the 3D model was not made:\n" + done.stderr[-2000:])
    import rendered
    print("stamped", ", ".join(rendered.stamp("model")))


def old():
    """Why the model has to be built again, if it has."""
    import rendered
    return problems(I.load(), I.raw()) + [x for x in rendered.problems() if x.startswith("model/")]


if __name__ == "__main__":
    if len(sys.argv) == 3:
        make(sys.argv[1], Path(sys.argv[2]).resolve())
    elif len(sys.argv) == 1:
        why = old()
        print("\n".join(["The 3D model has to be built again:", *(f"  - {x}" for x in why)]) if why else "The 3D model is up to date.")
        sys.exit(bool(why))
    else:
        raise SystemExit(__doc__)
