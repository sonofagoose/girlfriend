"""Keeps what the CAD tool weighed and tested in model/measured.json, with a fingerprint of the source it did that on, and compares it with
the spec. So a weight or a strength result in the spec is always the one the model gives today.

Usage: python3 tools/measured.py FILE...     the CAD tool's own words: its run of the whole model, its list of bodies, and its four strength tests"""
import json
import re
import sys
from pathlib import Path

import instrument as I

KEPT = I.ROOT / "model" / "measured.json"
NUM = r"-?\d+(?:\.\d+)?"


def source():
    """The files whose change would change a weight or a test: the parts, the assembly and the tests, but not the pages."""
    return sorted(p for p in (I.ROOT / "model" / "source").glob("*.txt") if ".tab." not in p.name)


def read(files):
    out = {"each": {}, "tests": {}}
    for t in (Path(f).read_text(encoding="utf-8") for f in files):
        whole = re.search(rf"^(\d+) bodies, ({NUM}) kg \(weight excludes the (\d+) with no material\)", t, re.M)
        if whole:
            out |= {"bodies": int(whole[1]), "grams": round(float(whole[2]) * 1000), "only_light_or_print": int(whole[3])}
        for name, copy, grams in re.findall(rf'^"(\w+)(?:\[(\d+)\])?": about .*, ({NUM}) g$', t, re.M):
            out["each"].setdefault(name, {})[copy] = float(grams)
        for name, words in re.findall(r'^TEST "[^"]+" \((\w+)\.test\.txt\)(.*?)(?=^TEST |\Z)', t, re.M | re.S):
            bends, times = re.search(rf"Deflection: \w+, at ({NUM}) mm", words), re.search(rf"Safety factor ({NUM})", words)
            out["tests"][name] = {"times_the_load": float(times[1]), "bends_mm": round(float(bends[1]), 2)}
    out["each"] = {k: round(sum(v.values()), 1) for k, v in sorted(out["each"].items())}
    missing = [k for k in ("bodies", "grams") if k not in out] + [k for k in ("each", "tests") if not out[k]]
    if missing:
        raise SystemExit(f"nothing in those files says: {', '.join(missing)}")
    return {"from": I.sha(*source())} | out


def problems(s):
    if not KEPT.exists():
        return ["model/measured.json has not been made: see model/README.md"]
    m, out = json.loads(KEPT.read_text()), []
    if m["from"] != I.sha(*source()):
        out.append("the 3D model has changed since it was weighed and tested: do both again, as model/README.md says")
    if s["body"]["weight"] != m["grams"]:
        out.append(f"body.weight says {s['body']['weight']} g, the 3D model weighs {m['grams']} g")
    if s["model"]["bodies"] != m["bodies"] or s["model"]["only_light_or_print"] != m["only_light_or_print"]:
        out.append(f"[model] says {s['model']['bodies']} bodies, {s['model']['only_light_or_print']} of them only light or print; the 3D model has {m['bodies']} and {m['only_light_or_print']}")
    for r in s["strength"]["runs"]:
        got = m["tests"].get(r["test"])
        if not got or [r["times_the_load"], r["bends_mm"]] != [got["times_the_load"], got["bends_mm"]]:
            out.append(f"strength, {r['name'].lower()}: the spec says {r['times_the_load']} times and {r['bends_mm']} mm, the test {got}")
        elif got["times_the_load"] < s["strength"]["pass_mark"]:
            out.append(f"strength, {r['name'].lower()}: {got['times_the_load']} times the load is under the mark of {s['strength']['pass_mark']}")
    out += [f"the strength test {x} is not in the spec" for x in m["tests"] if x not in {r["test"] for r in s["strength"]["runs"]}]
    for p in s["parts"]:
        said = re.search(rf"about ({NUM}) g\b", p.get("made_of", ""))
        grams = sum(m["each"].get(n, 0) for n in p.get("model", [])) / p["number"]
        if said and abs(float(said[1]) - grams) > 0.6:
            out.append(f"{p['id']} {p['part']}: about {said[1]} g in the parts list, {grams:.1f} g in the 3D model")
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    got = read(sys.argv[1:])
    KEPT.write_text(json.dumps(got, indent=1) + "\n")
    print(f"kept {got['bodies']} bodies, {got['grams']} g, {len(got['tests'])} tests")
