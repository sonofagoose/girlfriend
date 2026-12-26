"""Proves that tools/check.py still does its work. It breaks a copy of the spec, and a copy of the repository, in one way at a time, and fails
if the very check that should notice does not. Runs on every push, after the check itself. Usage: python3 tools/prove.py"""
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

ROOT, GOOD = I.ROOT, I.raw()


def one(s, kind, i):
    return next(x for x in s[kind] if x["id"] == i)


def first(status, s=GOOD):
    return next(d["id"] for d in s["decisions"] if d["status"] == status)


def cut(t, *path):
    for k in path[:-1]:
        t = t[k]
    del t[path[-1]]


# ---- the spec, broken in one place: which check has to notice, what the change is, and the change itself. "loading" is the reading of the file
SPEC = {
    "The spec on its own": {
        "keys shorter than the owner agreed to": lambda s: s["keys"].update(row_pitch=48),
        "a strip of fewer lights than the owner agreed to": lambda s: s["face"]["strip"].update(lights=72),
        "a decision that does not exist": lambda s: s["screen"].update(only_shows="as D-999 says"),
        "a proposal passed off as the owner's": lambda s: s["play"].update(rule=f"As {first('proposed')}, owner, says"),
        "one of the owner's decisions listed among the proposals": lambda s: s["play"].update(rule=f"Proposed: {first('proposed')}, {first('owner')}"),
        "a proposal with no cost": lambda s: one(s, "decisions", first("proposed")).pop("costs"),
        "a decision that waits for something that is no question": lambda s: one(s, "decisions", first("proposed")).update(waits_for=first("owner")),
        "a decision that no section carries out": lambda s: s["decisions"].insert(0, one(s, "decisions", "D-001") | {"id": "D-000"}),
        "a source nobody needs": lambda s: s["sources"].append({"id": "S-99", "what": "x", "url": "y"}),
        "words newer than the last update": lambda s: s.update(updated="2026-12-01"),
    },
    "The face": {
        "the wheel on the other side of the eight": lambda s: s["face"]["wheel"]["centre"].__setitem__(0, 100),
        "the eight standing in two columns": lambda s: s["face"]["eight"].update(rows_y=[8, 20, 32, 44]),
        "one more thing on the face": lambda s: s["face"].update(button={"x": 1}),
        "a key off the metal": lambda s: s["face"]["back_row"].update(naturals=[[-115.5 + 21.5 * i, 69] for i in range(12)]),
        "a knob on the screen": lambda s: s["face"]["knobs"].update(innermost=30),
        "seven tracks": lambda s: s["tracks"].update(count=7),
        "a metre that does not fit": lambda s: s["strip"]["metres"][2].update(bars=16, shows="16 bars"),
        "two colours alike": lambda s: s["colours"].update(line=s["colours"]["bass"]),
    },
    "The works": {
        "more sensors than a board can read": lambda s: s["electronics"]["sensing"]["switches"].update(back=1),
        "a light driver too few": lambda s: s["electronics"]["lights"]["drivers"].update(light=2),
        "a cable of too few ways": lambda s: s["electronics"]["cables"][0]["carries"][0].update(ways=1),
        "a chip that is not in the parts list": lambda s: s["electronics"]["main"].update(chip="Rockchip RK3399, six cores"),
        "memory said two ways": lambda s: s["electronics"]["main"].update(memory="2 GB LPDDR4, one chip"),
        "too few hours of play": lambda s: s["power"].update(watt_hours=18),
    },
    "The parts": {
        "a price with no shop": lambda s: one(s, "parts", "processor").pop("shop"),
        "a part with no price": lambda s: one(s, "parts", "wheel_spring").update(each=[0, 0]),
        "a socket on the back that nobody buys": lambda s: one(s, "parts", "jack_large").update(number=3),
    },
    "A size in one place": {
        "a size typed in a sentence": lambda s: s["play"].update(rule=f"{s['play']['rule']} The knobs stand 15.15 mm from the middle of the screen's edge, and the sharps' switches 22.5 mm further back."),
    },
    "Things counted": {
        "six knobs in words": lambda s: s["face"].update(rule=s["face"]["rule"].replace("eight knobs", "six knobs")),
        "thirty sensors in figures": lambda s: s["keys"].update(reading="30 sensors under the switches"),
    },
    "The 3D model": {
        "a size changed and the model not built again": lambda s: s["keys"].update(travel=3.5),
        "a shape changed and the model not built again": lambda s: s["shapes"]["knob"].update(shape=s["shapes"]["knob"]["shape"] + "\n  // another knob\n  let more = 1 mm"),
        "a heavier load, not tested again": lambda s: s["strength"].update(one_foot=900),
        "a wheel that isn't where the spec says": lambda s: s["face"]["wheel"]["centre"].__setitem__(0, 42),
        "a socket moved": lambda s: one(s["back"], "sockets", "pedal").update(x=-39),
        "two names swapped on the eight": lambda s: s["face"]["eight"]["near_row"].reverse(),
        "a part left out of the parts list": lambda s: s["parts"].remove(one(s, "parts", "wheel_spring")),
        "fewer of a part than the model holds": lambda s: one(s, "parts", "knob").update(number=7),
        "a part made of something else than in the model": lambda s: one(s, "parts", "knob").update(made_of="anodised aluminium, about 9 g"),
        "a strength that the test did not give": lambda s: s["strength"].update(at_least=3),
    },
    "How it reads": {
        "a long dash": lambda s: s["play"].update(rule="The hands decide \N{EM DASH} always."),
        "two sentences glued by a semicolon": lambda s: s["play"].update(rule="The hands decide; the machine follows."),
        "a stock phrase": lambda s: s["play"].update(rule="A seamless, robust way to play."),
    },
    "loading": {
        "a decision nobody made": lambda s: s["play"].update(decisions=["D-999"]),
        "a sum that names a size that is not there": lambda s: s["body"].update(width="= metal_width + 2 * end_thicknes"),
        "sums that go round in a circle": lambda s: s["body"].update(metal_width="= width - 10 mm"),
        "words that quote a size that is not there": lambda s: s["play"].update(rule="{keys.travl} mm deep"),
        "a shape that uses a size that is not there": lambda s: s["shapes"]["knob"].update(shape=s["shapes"]["knob"]["shape"] + "\n  let more = sizes.knobs.tall"),
    },
    "What was turned down": {f"'{w}'": lambda s, w=w: s["play"].update(rule=f"{s['play']['rule']} The {w} does it.") for t in GOOD["turned_down"] for w in t["never"]},
}


def broken_spec(where, name):
    given = copy.deepcopy(GOOD)
    SPEC[where][name](given)
    try:
        s = I.load(given)
        import shapes
        shapes.project(s, given)
        stops = ""
    except SystemExit as e:
        stops = str(e)
    if where == "loading":
        return bool(stops)
    return not stops and bool(dict(check.CHECKS)[where](s, given))


# ---- the repository, with one file broken: the change, and words of the failure that must follow
def swap(f, old, new):
    def go(r):
        t = (r / f).read_text(encoding="utf-8")
        assert old in t, f"{f} no longer says {old}: bring tools/prove.py up to date"
        (r / f).write_text(t.replace(old, new, 1), encoding="utf-8")
    return go


def add(f, words):
    def go(r):
        (r / f).parent.mkdir(parents=True, exist_ok=True)
        with open(r / f, "ab") as file:
            file.write(words.encode())
    return go


def put(f, to):
    def go(r):
        (r / to).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(r / f, r / to)
    return go


FILES = {
    "the spec sheet, by hand": (swap("spec/SPEC.md", "eight knobs", "nine knobs"), "SPEC.md is not what the spec says"),
    "the record, by hand": (add("spec/RECORD.md", "\nMore.\n"), "RECORD.md is not what the spec says"),
    "the parts list, by hand": (swap("spec/parts.csv", "P-01", "P-1"), "parts.csv is not what the spec says"),
    "the printed sheet": (add("spec/spec.pdf", "x"), "spec.pdf was changed by hand"),
    "a word of the spec, with the pages not made again": (swap("spec/instrument.toml", "Solid brass knobs", "Heavy brass knobs"), "RECORD.md is not what the spec says"),
    "a part's name, with the old one still in the pictures": (swap("spec/instrument.toml", 'part = "Hub"', 'part = "Middle"'), "apart.png shows an older design"),
    "a shape of its own, beside the spec's": (add("model/source/wheel.part.txt", "part wheel {}\n"), "model/ holds"),
    "a second file for the design": (add("spec/face.toml", "x = 1\n"), "spec/ holds"),
    "another picture among the drawings": (put("drawings/face.png", "drawings/another.png"), "no tool makes"),
    "another picture in the research": (put("drawings/face.png", "research/face.png"), "no tool makes"),
    "another picture in a new folder": (put("drawings/face.png", "assets/face.png"), "no tool makes"),
    "the face's picture, swapped for another": (put("drawings/screen.png", "drawings/face.png"), "face.png was changed by hand"),
    "the 3D model's picture, swapped for another": (put("drawings/screen.png", "model/outside.png"), "outside.png was changed by hand"),
    "another STEP file": (put("model/instrument.step.gz", "model/another.step.gz"), "no tool makes"),
    "the STEP file": (add("model/instrument.step.gz", "x"), "step.gz was changed by hand"),
    "a drawing's code, not run again": (add("drawings/face.js", "\n"), "face.png shows an older design"),
    "the code of the 3D model's pictures, not run again": (add("tools/model_pictures.js", "\n"), "outside.png shows an older design"),
    "what the 3D tool weighed, by hand": (swap("model/measured.json", '"grams": ', '"grams": 1'), "is not what the spec says"),
    "a file that is not there, on the front page": (add("README.md", "\nSee `drawings/" + "another.png`.\n"), "which is not there"),
    "a file that is not there, in the rules": (add("CLAUDE.md", "\nRun tools/" + "another.py first.\n"), "which is not there"),
    "a report that does not say it is evidence": (add("research/another.md", "# The face\n"), "must open by saying"),
    "a path on somebody's own machine": (add("README.md", "\n/ho" + "me/someone/x\n"), "nobody's business"),
}


def broken_repository(name):
    """What the whole check says of a copy of the repository, with one file broken."""
    with tempfile.TemporaryDirectory() as t:
        r = Path(t) / "copy"
        for p in check.tracked():
            to = r / p.relative_to(ROOT)
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(p, to)
        subprocess.run(["git", "init", "-q"], cwd=r, check=True)
        change, notice = FILES.get(name, (lambda r: None, ""))
        change(r)
        said = subprocess.run([sys.executable, "tools/check.py"], cwd=r, capture_output=True, text=True)
        return said.returncode != 0 and notice in said.stdout


def main():
    ways = [(where, name) for where in SPEC for name in SPEC[where]]
    with ProcessPoolExecutor(4) as a, ThreadPoolExecutor(4) as b:
        spec, files = a.map(broken_spec, *zip(*ways), chunksize=8), b.map(broken_repository, [*FILES, "nothing at all"])
        missed = [f"{where}: {name}" for (where, name), found in zip(ways, spec) if not found]
        *files, untouched = files
    missed += [f"the repository: {name}" for name, found in zip(FILES, files) if not found]
    if untouched:
        missed.append("the check fails on a copy that nobody broke")
    for x in missed:
        print("  - missed. " + x)
    print(f"{len(ways) + len(FILES)} ways to break it, {len(missed)} missed.")
    return bool(missed)


if __name__ == "__main__":
    sys.exit(main())
