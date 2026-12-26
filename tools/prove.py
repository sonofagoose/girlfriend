"""Proves that tools/check.py still does its work. It breaks a copy of the spec, and a copy of the repository, in one way at a time, and
fails if the check lets one through. Runs on every push, after the check itself. Usage: python3 tools/prove.py"""
import copy
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import check
import instrument as I
import model

ROOT, GOOD = I.ROOT, I.load()


def part(s, start):
    return next(p for p in s["parts"] if p["part"].startswith(start))


def decision(s, i):
    return next(d for d in s["decisions"] if d["id"] == i)


# ---- the spec, broken in one place: what the change is, and the change itself
SPEC = {
    "the wheel on the other side of the eight": lambda s: s["face"]["wheel"].update(centre=[100, 29]),
    "the eight standing in two columns": lambda s: s["face"]["eight"].update(columns_x=[72.125, 87.375], rows_y=[8, 20, 32, 44]),
    "one more thing on the face": lambda s: s["face"].update(button={"x": 1}),
    "a knob moved": lambda s: s["face"]["knobs"]["x"].__setitem__(3, -40),
    "two names swapped on the eight": lambda s: s["face"]["eight"]["near_row"].reverse(),
    "a strip of 64 lights": lambda s: s["face"]["strip"].update(lights=64),
    "a key off the metal": lambda s: s["face"]["back_row"]["naturals_x"].__setitem__(11, 119),
    "six knobs in words": lambda s: s["face"].update(rule=s["face"]["rule"].replace("eight knobs", "six knobs")),
    "a decision that does not exist": lambda s: s["screen"].update(only_shows="as D-999 says"),
    "a proposal passed off as the owner's": lambda s: s["play"].update(rule=f"As {next(d['id'] for d in s['decisions'] if d['status'] == 'proposed')}, owner, says"),
    "one of the owner's decisions listed among the proposals": lambda s: s["play"].update(rule="{}: {}, {}".format("Proposed", *(next(d["id"] for d in s["decisions"] if d["status"] == st) for st in ("proposed", "owner")))),
    "a proposal with no cost": lambda s: next(d for d in s["decisions"] if d["status"] == "proposed").pop("costs"),
    "a decision that waits for something that is no question": lambda s: decision(s, "D-105").update(waits_for="D-087"),
    "a decision that waits for a question long answered": lambda s: s["questions"].remove(next(q for q in s["questions"] if q["id"] == decision(s, "D-105")["waits_for"])),
    "a source nobody needs": lambda s: s["sources"].append({"id": "S-99", "what": "x", "url": "y"}),
    "width": lambda s: s["body"].update(width=265),
    "width in words": lambda s: decision(s, "D-008").update(why="It fits in 265 mm."),
    "height": lambda s: s["body"].update(height=50),
    "travel of a key": lambda s: s["keys"].update(travel=4),
    "a socket moved": lambda s: s["back"]["sockets"][3].update(x=-39),
    "a socket renamed": lambda s: s["back"]["sockets"][3].update(label="FOOTSWITCH"),
    "seven tracks": lambda s: s["tracks"].update(count=7),
    "a metre that does not fit": lambda s: s["strip"]["metres"][2].update(bars=16, shows="16 bars"),
    "two colours alike": lambda s: s["colours"].update(line=s["colours"]["bass"]),
    "thirty-two sensors": lambda s: s["keys"].update(reading="32 sensors under the switches"),
    "a sensor too few in the parts list": lambda s: part(s, "Magnetic sensor").update(number=57),
    "a cable of too few ways": lambda s: s["electronics"]["cables"][0]["carries"][0].update(ways=1),
    "a chip that is not in the parts list": lambda s: s["electronics"]["main"].update(chip="Rockchip RK3399, six cores"),
    "memory said two ways": lambda s: s["electronics"]["main"].update(memory="2 GB LPDDR4, one chip"),
    "too few hours of play": lambda s: s["power"].update(watt_hours=18),
    "a price with no shop": lambda s: part(s, "Processor").pop("shop"),
    "a part with no price": lambda s: part(s, "Wave washer").update(each=[0, 0]),
    "a part left out": lambda s: s["parts"].remove(part(s, "Wave washer")),
    "a part that is not in the 3D model": lambda s: part(s, "Wave washer")["model"].append("posts"),
    "a part made of something else than in the 3D model": lambda s: part(s, "Knob, cap").update(made_of="anodised aluminium, about 9 g"),
    "a weight that the 3D model does not give": lambda s: s["body"].update(weight=1200),
    "a strength that the test did not give": lambda s: s["strength"]["runs"][0].update(times_the_load=3.1),
}
SPEC |= {f"'{w}', which was turned down": lambda s, w=w: s["play"].update(rule=f"{s['play']['rule']} The {w} does it.") for t in GOOD["turned_down"] for w in t["never"]}


def broken_spec(name):
    s = copy.deepcopy(GOOD)
    SPEC[name](s)
    try:
        found = [x for f in ((check.refused,) if name.endswith("turned down") else (check.record, check.face, check.works, check.said, check.parts, model.disagreements)) for x in f(s)]
    except (KeyError, IndexError, StopIteration, AttributeError) as e:
        found = [f"the check stops: {e!r}"]
    return name, bool(found)


# ---- the repository, with one file broken
def swap(f, old, new):
    def go(r):
        t = (r / f).read_text(encoding="utf-8")
        assert old in t, f"{f} no longer says {old}: bring tools/prove.py up to date"
        (r / f).write_text(t.replace(old, new, 1), encoding="utf-8")
    return go


def add(f, words):
    return lambda r: (r / f).write_bytes(((r / f).read_bytes() if (r / f).exists() else b"") + words.encode())


def put(f, to):
    def go(r):
        (r / to).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(r / f, r / to)
    return go


FILES = {
    "nothing at all": lambda r: None,
    "the spec sheet, by hand": swap("spec/SPEC.md", "eight knobs", "nine knobs"),
    "the parts list, by hand": swap("spec/parts.csv", "P-01", "P-1"),
    "the printed sheet": add("spec/spec.pdf", "x"),
    "a page of the 3D model, by hand": add("model/source/read_spec.tab.txt", " "),
    "another picture among the drawings": put("drawings/face.png", "drawings/another.png"),
    "another picture in the research": put("drawings/face.png", "research/face.png"),
    "another picture in a new folder": put("drawings/face.png", "assets/face.png"),
    "the face's picture, swapped for another": put("drawings/screen.png", "drawings/face.png"),
    "the 3D model's picture, swapped for another": put("drawings/screen.png", "model/outside.png"),
    "another shape": put("model/instrument.step.gz", "model/another.step.gz"),
    "the shape": add("model/instrument.step.gz", "x"),
    "a drawing's code, not run again": add("drawings/face.js", "\n"),
    "the code of the 3D model's pictures, not run again": add("tools/model_pictures.js", "\n"),
    "a part of the 3D model, not weighed again": add("model/source/wheel.part.txt", "\n"),
    "a strength test, not run again": add("model/source/hit_hard.test.txt", "\n"),
    "a part's name, with the old one still in the pictures": swap("spec/instrument.toml", 'part = "Hub"', 'part = "Middle"'),
    "a file that is not there, on the front page": add("README.md", "\nSee `drawings/" + "another.png`.\n"),
    "a file that is not there, in the rules": add("CLAUDE.md", "\nRun tools/" + "another.py first.\n"),
    "a file that is not there, in the spec": swap("spec/instrument.toml", "model/instrument.step.gz", "model/" + "another.step.gz"),
    "a second file for the design": add("spec/face.toml", "x = 1\n"),
    "a report that does not say it is evidence": add("research/another.md", "# The face\n"),
    "a path on somebody's own machine": add("README.md", "\n/ho" + "me/someone/x\n"),
}


def broken_repository(name):
    with tempfile.TemporaryDirectory() as t:
        r = Path(t) / "copy"
        for p in check.tracked():
            to = r / p.relative_to(ROOT)
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(p, to)
        subprocess.run(["git", "init", "-q"], cwd=r, check=True)
        FILES[name](r)
        said = subprocess.run([sys.executable, "tools/check.py"], cwd=r, capture_output=True, text=True)
        return name, said.returncode != 0


def main():
    with ProcessPoolExecutor(4) as a, ThreadPoolExecutor(4) as b:
        spec, files = list(a.map(broken_spec, SPEC, chunksize=4)), list(b.map(broken_repository, FILES))
    missed = [f"the spec, broken: {n}" for n, found in spec if not found] + [f"the repository, broken: {n}" for n, found in files if found == (n == "nothing at all")]
    for x in missed:
        print("  - the check misses this. " + x)
    print(f"{len(spec) + len(files) - 1} ways to break it, {len(missed)} missed.")
    return bool(missed)


if __name__ == "__main__":
    sys.exit(main())
