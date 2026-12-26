"""Holds everything in this repository to one design: spec/instrument.toml. Runs on every push. Any line it prints is a failure.

It fails if the spec contradicts itself, the owner or the 3D model, if a number is typed where a quote of it belongs, if a page or a picture was
not made from the spec as it stands, if a design that was turned down turns up anywhere outside the short list of refusals, if something private
is about to be made public, or if the text falls into the habits of a machine.

Usage: python3 tools/check.py"""
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import formulas
import instrument as I
import model
import rendered
import render
import shapes

ROOT = I.ROOT
MADE = [ROOT / "spec" / x for x in ("SPEC.md", "RECORD.md", "parts.csv")]
EVIDENCE = ("> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has "
            "changed since. The design is only in `spec/instrument.toml`.")
IN_SPEC, IN_MODEL = {"instrument.toml", "SPEC.md", "RECORD.md", "spec.pdf", "parts.csv"}, {"README.md", "measured.json", "instrument.step.gz", "outside.png", "apart.png", "cut.png"}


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


def called(p):
    return str(p.relative_to(ROOT))


def read(*paths):
    return [(called(p), p.read_text(encoding="utf-8")) for p in paths if p.exists()]


# ---- 1. The spec on its own: nothing missing, nothing pointing nowhere, and what the owner agreed to

def record(s, _):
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
        need = {"owner": ("quote",), "decided": ("why",), "proposed": ("why", "costs")}[d["status"]]
        out += [f"{d['id']} is {d['status']} and has no {k}" for k in need + ("title", "date") if not d.get(k)]
        if not d["where"]:
            out.append(f"{d['id']} is cited by no section: the design does not carry it out")
        if "waits_for" in d and ids.get(d["waits_for"]) != "questions":
            out.append(f"{d['id']} waits for {d['waits_for']}, which is not an open question: draw it, or name what it waits for")
        for what, agreed in d.get("agreed", {}).items():
            now = formulas.look(s, what)
            if now != agreed:
                out.append(f"the owner agreed to {agreed} for {what} ({d['id']}), and the spec has {I.num(now)}: ask them first")
    # every D-, R-, S-, T-, Q- number mentioned anywhere has to exist, here and in the pages people read
    made, cited = [called(p) for p in MADE], set()       # the pages made from the spec are read too: a tool can write something false about a true spec
    for where, t in list(strings(s)) + read(*live(), *MADE):
        for i in re.findall(r"\b(?:D-\d{3}|R-\d{2}|S-\d{2}|T-\d\b|Q-\d{2}|HP-\d)", t):
            if i not in ids:
                out.append(f"{where} points to {i}, which does not exist")
            if not (where.endswith(".id") or where.startswith("sources") or where in made):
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
    if s["cost"]["read_on"] > s["updated"]:
        out.append("prices were read after the spec was last updated")
    return out


# ---- 2. The face: what the owner ruled, and that nothing touches anything else

def face(s, _):
    out, f, b, k = [], s["face"], s["body"], s["keys"]
    fr, br, w, e, kn, sc, st = (f[x] for x in ("front_row", "back_row", "wheel", "eight", "knobs", "screen", "strip"))
    wx, wy, r = *w["centre"], w["diameter"] / 2
    say = lambda ok, what: None if ok else out.append(what)
    # the owner's face (D-080), in numbers
    say(len(e["rows_y"]) == 2 and len(e["columns_x"]) == 4 and len(e["near_row"]) == 4 and len(e["far_row"]) == 4, "the eight must stand in two rows of four (D-080)")
    say(max(fr["naturals_x"]) + k["white_front_width"] / 2 < wx - r < wx + r < min(e["columns_x"]) - e["cap"][0] / 2, "beside the front row comes the wheel, and to its right the eight (D-080)")
    more = set(f) - {"status", "decisions", "rule", "exact_places", "first_cap_y", "switch_in_cap", "sharps_switch_further_back", "front_row", "back_row", "wheel", "eight", "knobs", "screen", "strip", "heights"}
    say(not more, f"[face] holds something the owner's face does not (D-080): {sorted(more)}")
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
        say(min(p[3], q[3]) - max(p[1], q[1]) <= 0.001 or min(p[4], q[4]) - max(p[2], q[2]) <= 0.001, f"{p[0]} and {q[0]} overlap")
    half = b["metal_width"] / 2
    out += [f"{x[0]} hangs over the edge" for x in boxes if x[1] < -half or x[3] > half or x[2] < 0 or x[4] > s["hood"]["starts_at"]]
    ring = s["knobs"]["ring_from_centre"][1]
    hood = [(f"knob {i + 1}", x - ring, kn["up_the_slope"] - ring, x + ring, kn["up_the_slope"] + ring) for i, x in enumerate(kn["x"])]
    hood += [("the screen", sc["centre_x"] - sc["window"][0] / 2, sc["up_the_slope"] - sc["window"][1] / 2, sc["centre_x"] + sc["window"][0] / 2, sc["up_the_slope"] + sc["window"][1] / 2),
             ("the strip", st["first_x"] - 1, st["up_the_slope"] - 0.8, st["last_x"] + 1, st["up_the_slope"] + 0.8)]
    out += [f"{p[0]} and {q[0]} overlap" for p, q in combinations(hood, 2) if min(p[3], q[3]) > max(p[1], q[1]) and min(p[4], q[4]) > max(p[2], q[2])]
    say(sorted(kn["x"])[3] < sc["centre_x"] < sorted(kn["x"])[4], "the screen stands between knobs 4 and 5")
    say(st["pitch"] > 2.5, "the strip's lights stand closer than they can be soldered")
    # one of a kind for each: a track under each knob, and the eight for a knob's clips and for the sections
    n, t = s["counts"], s["tracks"]
    say(t["count"] == n["knobs"], "one track under each knob (D-060)")
    say(t["clips"]["each_track"] == n["eight"] == t["sections"]["count"], "the eight are a knob's clips, or the sections (D-093)")
    say(t["default_bars"] in t["lengths"], "a loop starts from a length that is not on offer")
    for m in s["strip"]["metres"]:
        say((len(m["bar"]) + 1) * m["bars"] <= st["lights"], f"{m['bars']} bars of {m['metre']} need more than {st['lights']} lights")
        say(len(m["bar"]) == int(m["metre"].split("/")[0]), f"{m['metre']} does not have {len(m['bar'])} beats")
        say(m["shows"].startswith(str(m["bars"])), f"{m['metre']}: the words say something else than {m['bars']} bars")
    say(all(x in e["near_row"] + e["far_row"] for y in s["eight"]["seams"] for x in y["keys"].split(" + ")), "[eight].seams names a key that is not there")
    # colours: a promise is measured, not believed
    for p, q in combinations(("drums", "bass", "chords", "lead", "pad", "mic", "line"), 2):
        far = I.colour_distance(s["colours"][p], s["colours"][q])
        say(far >= 14, f"{p} and {q} look too alike ({far:.1f})")
    return out


# ---- 3. The works: counts, wires, chips and budgets

def works(s, _):
    out, el, n, fw = [], s["electronics"], I.counts(s), I.firmware(s)
    say = lambda ok, what: None if ok else out.append(what)
    pins, sen, lig, boards = el["second"], el["sensing"], el["lights"], {b["id"]: b["name"] for b in el["boards"]}
    say(s["worked"]["pins"] <= pins["pins_there"], f"{s['worked']['pins']} pins used of {pins['pins_there']}")
    say(set(lig["drivers"]) | set(sen["switches"]) <= set(boards), "a driver or a switch is on a board that is not there")
    for b, count in n["sensors_on"].items():
        say(count <= 16 * sen["switches"].get(b, 0), f"{boards[b]}: {count} sensors for {sen['switches'].get(b, 0)} sixteen-way switches")
        say(n["lines_on"][b] <= lig["places_a_driver"] * lig["drivers"].get(b, 0), f"{boards[b]}: {n['lines_on'][b]} lines of light for {lig['drivers'].get(b, 0)} drivers of {lig['places_a_driver']}")
    say(fw["scan_us"] < fw["pass_us"], f"a pass takes {fw['scan_us']} microseconds and has {fw['pass_us']}")
    for c in el["cables"]:
        ways = sum(x["ways"] for x in c["carries"])
        say(ways == el["cable_ways"], f"{c['name']}: {ways} ways in a cable of {el['cable_ways']}")
    blocks = {b["id"]: b for b in el["blocks"]}
    for b in el["blocks"]:
        say(b["board"] in boards.values() or b["id"] == "battery", f"{b['name']} is on a board that is not there: {b['board']}")
    for x in el["links"]:
        say(x["from"] in blocks and x["to"] in blocks and x["sort"] in ("hands", "sound", "data", "power"), f"a link goes nowhere: {x['from']} to {x['to']}")
    say(set(blocks) == {x[k] for x in el["links"] for k in ("from", "to")}, "a block in [[electronics.blocks]] is linked to nothing")
    # what the main processor is given is said the same way wherever it is named
    listed = {p["key"]: p for p in s["parts"]}
    for i, words in (("memory", "1 GB LPDDR4"), ("storage", "8 GB eMMC")):
        for where, t in ((f"[electronics.main].{i}", el["main"][i]), (f"the block '{blocks[i]['name']}'", blocks[i]["chip"]), ("the parts list", listed[i]["part"])):
            say(words in t, f"{where} does not say {words}")
    # every chip named anywhere in the works is in the parts list, or was weighed and left out
    parts = " ".join(" ".join(str(p.get(k, "")) for k in ("maker", "second", "part")) for p in s["parts"])
    weighed = " ".join(" ".join(d.get("considered", [])) for d in s["decisions"]) + el["main"]["if_the_gate_fails"]
    for where, t in strings({k: s[k] for k in ("electronics", "sound_path", "power", "firmware", "keys", "knobs", "wheel", "screen", "tests")}):
        for chip in re.findall(r"\b(?=[A-Z0-9-]*\d{2})(?=[A-Z0-9-]*[A-Z]{2})[A-Z][A-Z0-9-]{4,}\b", t):
            say(chip in parts or chip in weighed or re.match(r"(LPDDR|C69300|D-\d|R-\d|S-\d)", chip), f"{where} names {chip}, which is not in the parts list")
    hours = I.power(s)["normal_hours"]
    say(hours >= 5, f"T-7 asks for five hours of play; the sums give {hours:.1f}")
    return out


# ---- 4. The parts: every one decided and priced

def parts(s, _):
    out = []
    for p in s["parts"]:
        where = f"{p['id']} {p['part']}"
        out += [f"{where} has no {k}" for k in ("group", "part", "number", "each", "price", "basis") if p.get(k) in (None, "", [])]
        if p["price"] not in ("read", "estimate"):
            out.append(f"{where}: a price is read or it is an estimate")
        if p["price"] == "read" and not (p.get("maker") and re.match(r"LCSC C\d+$", p.get("shop", "")) and "in stock" in p["basis"]):
            out.append(f"{where}: a price that was read names the maker, the shop's number and the stock")
        if not (p.get("maker") or p.get("made_of") or p["group"] in I.MAKING | {"Power", "Boards and cables", "Screen", "Body"}):
            out.append(f"{where}: says neither who makes it nor what it is made of")
        if len(p["each"]) != 2 or not 0 < p["each"][1] <= p["each"][0]:
            out.append(f"{where}: two prices, at 1,000 and at 10,000, the second no higher")
    has = {x["key"]: x["number"] for x in s["parts"]}
    sockets = [x["socket"] for x in s["back"]["sockets"]]
    for key, name in (("jack_large", "6.35 mm"), ("jack_small", "3.5 mm"), ("usb_socket", "USB-C")):
        if has[key] != sockets.count(name):
            out.append(f"the parts list has {has[key]} sockets of {name}, the back {sockets.count(name)}")
    return out


# ---- 5. Numbers and words: a size stands in one place, a count is right, and the text reads as if a person wrote it

ABOUT_OTHERS = re.compile(r"^(turned_down|requirements|sources|rivals|shapes|assembly|materials)\b|\.(quote|asked|considered|never|url|note_on_page)\b")
HABITS = {"a long dash": r"—|\w – \w", "a semicolon that joins two sentences": r"; (?![^.]*\bmm\b;)", "a stock phrase": r"\b(?:delv(?:e|es|ing)|leverag\w+|seamless\w*|robust\w*|crucial\w*|pivotal|testament to|tapestry|"
          r"game-chang\w+|cutting-edge|load-bearing|holistic\w*|meticulous\w*|underscor\w+|in essence|at its core|worth noting|circle back|deep dive|not (?:just|only|merely)\b[^.]*\bbut)\b"}


def by_hand():
    """The pages that people write here. Everything else is made from the spec, or is evidence."""
    return [p for p in live() if p.suffix == ".md"]


def typed_twice(s, given):
    """A size with three figures or more, typed in words where the spec already holds it."""
    sizes, out = {}, []

    def gather(t, path):
        if isinstance(t, dict):
            for k, v in t.items():
                gather(v, f"{path}.{k}" if path else k)
        elif isinstance(t, list):
            for i, v in enumerate(t):
                gather(v, f"{path}.{v['id']}" if isinstance(v, dict) and "id" in v else f"{path}[{i}]")
        elif isinstance(t, (int, float)) and not isinstance(t, bool):
            n = f"{abs(t):.4f}".rstrip("0").rstrip(".")
            if len(n.replace(".", "").strip("0")) > 2:
                sizes.setdefault(n, path)
    for k in ("body", "hood", "inside", "face", "counts", "keys", "key_switch", "leveller", "landing", "knobs", "wheel", "strip", "screen", "back", "electronics", "power", "measured", "cost"):
        gather(s[k], k)
    for where, t in [(w, x) for w, x in strings(given) if not ABOUT_OTHERS.search(w) and not formulas.is_formula(x)] + read(*by_hand()):
        for n in re.findall(r"(?<![\w.#-])(\d[\d,]*(?:\.\d+)?)(?![\w.]*\d)", formulas.IN_WORDS.sub("", t)):
            size = sizes.get(n.replace(",", "").rstrip("."))
            if size:
                out.append(f"{where} types {n}, which the spec holds as {size}: write {{{size}}} there, or {{({n})}} if it is something else")
    return out


def counted(s, _):
    """Wherever a file counts something the design has a number of, in words or in figures, it is that number."""
    n, t, el = I.counts(s), s["tracks"], s["electronics"]
    how_many = {"knobs": {n["knobs"], n["knobs"] - 1}, "tracks": {t["count"]}, "clips": {t["clips"]["each_track"], n["clips"]}, "sections": {t["sections"]["count"]}, "processors": {2}, "boards": {len(el["boards"]), len(el["boards"]) - 1, 2},
                "chord keys": {n["eight"]}, "keys": {n["front"], n["back"], n["keys"], n["eight"], n["switches"], 2}, "sensors": {n["sensors"], *n["sensors_on"].values(), el["sensing"]["a_knob"], el["sensing"]["the_wheel"]}, "even lights": {n["strip"]}, "light drivers": {n["light_drivers"]}}
    count = re.compile(r"(?<![\w.-])(\d+|" + "|".join(formulas.SPELLED) + r") (" + "|".join(sorted(how_many, key=len, reverse=True)) + r")\b", re.I)
    out = []
    for where, words in [(w, x) for w, x in strings(s) if not ABOUT_OTHERS.search(w) and not w.startswith(("tests", "strength"))] + read(*(p for p in live() if p.name != "check.py")):
        for a, what in count.findall(words):
            number = formulas.SPELLED.index(a.lower()) if a.lower() in formulas.SPELLED else int(a)
            if number > 1 and number not in how_many[what.lower()]:
                out.append(f"{where} says '{a} {what}'; the design has {' or '.join(map(str, sorted(how_many[what.lower()])))}")
    return out


def reads_well(s, _):
    """The habits that give a machine away, in the spec's own words and in the pages written by hand. What others said stays as they said it."""
    texts = [(w, x) for w, x in strings(s) if not ABOUT_OTHERS.search(w) and not re.search(r"\.(made_of|material)$|^worked", w)] + read(*by_hand())
    return [f"{where} has {habit}: {t[max(0, m.start() - 30):m.end() + 30]!r}" for where, t in texts for habit, tell in HABITS.items() if (m := re.search(tell, t, re.I))]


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
    apart = {*MADE, I.SPEC, rendered.LIST, ROOT / "tools" / "prove.py"}
    return [p for p in tracked() if readable(p) and p not in apart and "research" not in p.relative_to(ROOT).parts[:1]]


def refused(s, _):
    out, never = [], [(w, x["what"]) for x in s["turned_down"] for w in x["never"]]
    quoted = re.compile(r"^(turned_down|requirements)|\.(quote|asked|considered)\b|^sources|^rivals")
    for where, t in [(w, t) for w, t in strings(s) if not quoted.search(w)] + read(*live()):
        for word, what in never:
            m = re.search(rf"(?<![\w-]){re.escape(word)}s?(?![\w-])", t, re.I)
            if m:
                out.append(f"{where} says '{m[0]}': {what.lower()} was turned down")
    return out


def private(*_):
    out = []
    here = re.compile(r"(?<![\w.-])/(?:tmp|root|home)/|[A-Z]:\\Users|" + "claude" + r"\.ai/(?:artifact|code/artifact|code/session)")
    for name, t in read(*(p for p in tracked() if readable(p) and p != ROOT / "tools" / "check.py")):
        out += [f"{name} holds a path or a link that is nobody's business: {m[0]}" for m in here.finditer(t)][:3]
        out += [f"{name} holds an address: write to nobody from here" for m in re.finditer(r"\b(?!sales@|info@|support@)[\w.+-]+@[\w-]+\.(?:com|net|org|io|co|me|dev)\b", t)][:3]
    return out


# ---- 7. Every page and picture comes from the spec as it stands

def pages(s, given):
    out = []
    texts, _ = render.outputs(s)
    for path, want in texts.items():
        if not path.exists() or path.read_text(encoding="utf-8") != want:
            out.append(f"{called(path)} is not what the spec says now: run tools/build.sh")
    shapes.project(s, given)                     # the 3D model's own pages can still be written: they stop with a word if not
    out += rendered.problems()
    listed = (ROOT / "research" / "README.md").read_text(encoding="utf-8")
    for p in tracked():
        folder, *more = p.relative_to(ROOT).parts
        if folder == "research" and p.suffix == ".md" and p.name != "README.md":
            if EVIDENCE not in p.read_text(encoding="utf-8")[:1200]:
                out.append(f"{called(p)} must open by saying that it is evidence, not the design")
            if f"`{more[0]}{'/' if len(more) > 1 else ''}`" not in listed:
                out.append(f"{called(p)} is not in research/README.md")
        for place, may_hold in (("spec", IN_SPEC), ("model", IN_MODEL)):
            if folder == place and "/".join(more) not in may_hold:
                out.append(f"{called(p)}: {place}/ holds the design and what is made from it, and nothing else")
    # whatever names a file here names one that is there: the spec, a page, a tool
    for where, t in [*strings(s), *read(*live(), *MADE)]:
        named = [("", x) for x in re.findall(r"(?<![\w./{-])((?:spec|tools|drawings|model|research)/[\w.*-][\w./*-]*[\w*])(?![\w{])", t)]
        if where.endswith(".md"):
            named += [(str(Path(where).parent), x) for x in re.findall(r"\]\(([^)#:]+)\)|^\| `((?!spec|tools|drawings|model|research)[\w./*-]+\.\w+)`", t, re.M) for x in x if x]
        for folder, name in named:
            if not any(True for _ in ROOT.glob(str(Path(folder) / name) if not name.startswith("../") else str((ROOT / folder / name).resolve().relative_to(ROOT)))):
                out.append(f"{where} points to {name}, which is not there")
    return out


CHECKS = (("The spec on its own", record), ("The face", face), ("The works", works), ("The parts", parts), ("A size in one place", typed_twice), ("Things counted", counted), ("The 3D model", model.problems),
          ("How it reads", reads_well), ("What was turned down", refused), ("What is private", private), ("Pages and pictures", pages))


def main():
    given, bad = I.raw(), 0
    s = I.load(given)
    for title, check in CHECKS:
        found = list(dict.fromkeys(check(s, given)))
        bad += len(found)
        print(f"{title}: {'fine' if not found else len(found)}")
        for x in found:
            print(f"  - {x}")
    print(f"\n{'One design, everywhere.' if not bad else f'{bad} to put right.'} Revision {s['revision']}, {len(s['decisions'])} decisions, {len(s['parts'])} parts.")
    return bad


if __name__ == "__main__":
    sys.exit(bool(main()))
