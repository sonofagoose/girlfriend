"""Which files are made by a tool, what each is made from, and whether it still is. The fingerprints are in tools/rendered.json.

A picture that was not made from the design as it stands fails the check, whoever put it there: that is how a refused design is kept
from coming back. Usage: python3 tools/rendered.py drawings | model    (stamps what has just been made)"""
import json
import sys

import instrument as I
import shapes

ROOT, LIST = I.ROOT, I.ROOT / "tools" / "rendered.json"
PICTURES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".pdf", ".bmp", ".tif", ".tiff", ".heic"}
SHAPES = {".step", ".stp", ".stl", ".3mf", ".obj", ".glb", ".gz"}
SKIP = {".git", "node_modules", "__pycache__"}


def files(*patterns):
    return sorted(p for x in patterns for p in ROOT.glob(x) if p.is_file())


def made():
    """Every made file, with what it is made from: files, and words worked out from the spec."""
    s, given = I.load(), I.raw()
    spec = files("spec/instrument.toml", "model/measured.json", "tools/instrument.py", "tools/formulas.py", "tools/shapes.py")
    shared = files("tools/spec.js", "drawings/lib/*")
    out = {}
    for js in files("drawings/*.js"):
        out[f"drawings/{js.stem}.png"] = spec + [js] + shared
    out["spec/spec.pdf"] = spec + files("tools/render.py", "tools/pdf.js", "drawings/*.png", "model/*.png")
    # the 3D model's: its shape for other programs, and its pictures, whose numbers and names are the parts list's
    shape = shapes.fingerprint(s, given, looks=True)
    names = json.dumps([[p["id"], p["part"], p.get("shapes")] for p in s["parts"]])
    screen = json.dumps([s["screen"], s["moment"]]), *files("drawings/lib/picture.js", "tools/screen_outlines.py")
    out["model/instrument.step.gz"] = [shape, *screen]
    for name in ("outside", "apart", "cut"):
        out[f"model/{name}.png"] = [shape, names, *screen, *files("tools/model_pictures.js", "tools/spec.js")]
    return out


def stamp(which):
    """Records that every made file under a folder is what its sources make now. The spec's PDF goes with the drawings."""
    kept = json.loads(LIST.read_text()) if LIST.exists() else {}
    now = {name: {"from": I.sha(*src), "is": I.sha(ROOT / name)} for name, src in made().items()
           if (name.startswith("model/")) == (which == "model") and (ROOT / name).exists()}
    kept = {n: v for n, v in kept.items() if n.startswith("model/") != (which == "model")} | now
    LIST.write_text(json.dumps(dict(sorted(kept.items())), indent=1) + "\n")
    return now


def problems():
    kept, out, all_made = json.loads(LIST.read_text()) if LIST.exists() else {}, [], made()
    how = lambda n: "run tools/build.sh" + (" with CAD and MODEL" if n.startswith("model/") else "")
    for name, src in all_made.items():
        path = ROOT / name
        if not path.exists():
            out.append(f"{name} has not been made: {how(name)}")
        elif name not in kept:
            out.append(f"{name} was not made by the tools: {how(name)}, or delete it")
        elif kept[name]["is"] != I.sha(path):
            out.append(f"{name} was changed by hand: {how(name)}")
        elif kept[name]["from"] != I.sha(*src):
            out.append(f"{name} shows an older design: {how(name)}")
    out += [f"tools/rendered.json lists {n}, which is not there" for n in kept if n not in all_made]
    for p in ROOT.rglob("*"):
        if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts) and p.suffix.lower() in PICTURES | SHAPES:
            name = str(p.relative_to(ROOT))
            if name not in all_made:
                out.append(f"{name} is a picture or a shape that no tool makes: delete it")
    return out


if __name__ == "__main__":
    if sys.argv[1:] not in (["drawings"], ["model"]):
        raise SystemExit(__doc__)
    print("stamped", ", ".join(stamp(sys.argv[1])))
