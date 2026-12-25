"""Renders spec/instrument.toml as a spec sheet.

Writes spec/SHEET.md, to read on GitHub, and spec/sheet.html, which tools/sheet-pdf.js prints to
spec/sheet.pdf. Every value carries the status of the part of the design it belongs to, and every
decision its own, so the sheet never claims more is settled than the spec does. The outputs are
never edited by hand: tools/check.py fails when either no longer matches the spec.

Usage: python3 tools/sheet.py
"""
import html
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec" / "instrument.toml"
OUT_MD = ROOT / "spec" / "SHEET.md"
OUT_HTML = ROOT / "spec" / "sheet.html"

PARTS = [("body", "Body"), ("keys", "Keys"), ("lights", "Key lights"), ("tracks", "Tracks"),
         ("hood", "Hood"), ("open_area", "Open area"), ("interaction", "Interaction"),
         ("sound", "Sound"), ("io", "Inputs and outputs"), ("power", "Power")]
SUBTITLES = {"keys.front_row": "Front row", "keys.back_row": "Back row", "keys.mechanism": "Mechanism",
             "keys.feel": "Feel", "keys.sensing": "Sensing", "lights.circle_of_fifths": "Circle of fifths",
             "tracks.master": "Master", "hood.knobs": "Knobs", "hood.knobs.at_rest": "Knobs at rest",
             "hood.knobs.hold_track": "Holding a track's knob", "hood.knobs.hold_master": "Holding Master",
             "hood.bar_indicator": "Bar lights", "hood.compass": "Screen",
             "hood.compass.proposed": "Screen, proposed additions", "body.reference_orchid": "The Orchid, for reference",
             "open_area.capture": "Capture bar", "open_area.undo": "Undo key", "open_area.chord_types": "Chord-type keys",
             "open_area.voicing_roller": "Voicing roller", "open_area.morph_wheel": "Morph wheel",
             "derived.piano_for_comparison": "A piano, for comparison"}
META = {"status", "decision", "decisions", "pending"}       # shown under a part's heading, not as rows
REFERENCE = {"body.reference_orchid"}                       # facts about other instruments, not design
WORDS = {"hz": "(Hz)", "leds": "LEDs", "led": "LED", "io": "I/O", "midi": "MIDI", "usb": "USB",
         "cs": "C♯", "ds": "D♯", "fs": "F♯", "gs": "G♯"}
STATUS_WORDS = {"owner": "the owner decided it", "proposed": "Claude proposed it; the owner has not said yes yet",
                "open": "undecided", "superseded": "replaced by a later decision", "rejected": "the owner said no",
                "reference": "a fact about another instrument, for comparison; not design"}


# --------------------------------------------------------------------------------------
# Reading the spec
# --------------------------------------------------------------------------------------

def comment_of(line: str) -> str | None:
    """The inline comment on a line of TOML, if any, skipping '#' inside strings."""
    quote, i = None, 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\" and quote == '"':
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#":
            return line[i + 1:].strip()
        i += 1
    return None


def comments(text: str) -> dict[str, str]:
    """Inline comments by dotted path, for keys inside plain [tables]."""
    out, table = {}, ""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("[["):
            table = None
            continue
        m = re.match(r"^\[([A-Za-z0-9_.]+)\]", s)
        if m:
            table = m.group(1)
            continue
        if table is None:
            continue
        m = re.match(r"^([A-Za-z0-9_]+)\s*=", s)
        if m:
            c = comment_of(s)
            if c:
                out[f"{table}.{m.group(1)}"] = c
    return out


def human(key: str) -> str:
    words = [WORDS.get(w, w) for w in key.split("_")]
    s = " ".join(words)
    return s[0].upper() + s[1:]


def number(x) -> str:
    return f"{x:g}" if isinstance(x, float) else str(x)


def value_text(key: str, v) -> str:
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (int, float)):
        return number(v)
    if isinstance(v, list):
        if all(isinstance(x, (int, float)) for x in v):
            joint = " × " if key.endswith(("size", "glass")) else ", "
            return joint.join(number(x) for x in v)
        if all(isinstance(x, dict) for x in v):
            return "; ".join(", ".join(f"{a}: {b}" for a, b in x.items()) for x in v)
        return "; ".join(str(x) for x in v)
    return str(v)


# --------------------------------------------------------------------------------------
# Blocks, rendered to Markdown and to HTML
# --------------------------------------------------------------------------------------
# ("h", level, text) heading; ("p", text, cls) paragraph; ("table", headers, rows, widths) where a
# cell is a string or a ("status", word) badge or a ("swatch", colour, text) or a ("link", url);
# ("list", items) bullets.

def md_escape(s: str) -> str:
    return (str(s).replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")
            .replace("*", "\\*").replace("_", "\\_").replace("\n", " "))


def md_cell(c) -> str:
    if isinstance(c, tuple):
        kind = c[0]
        if kind == "status":
            return f"**{c[1]}**" if c[1] == "owner" else c[1]
        if kind == "swatch":
            return f"`{c[1]}`" if c[2] == c[1] else f"`{c[1]}` {md_escape(c[2])}"
        if kind == "link":
            return f"<{c[1]}>"
        if kind == "refs":
            return md_escape(c[1])
    return md_escape(c)


def to_md(blocks) -> str:
    out = []
    for b in blocks:
        if b[0] == "h":
            out.append("#" * b[1] + " " + b[2] + "\n")
        elif b[0] == "p":
            text = md_escape(b[1])
            out.append((f"*{text}*" if b[2] == "note" else text) + "\n")
        elif b[0] == "list":
            out += [f"- {md_cell(i)}" for i in b[1]]
            out.append("")
        elif b[0] == "table":
            heads, rows = b[1], b[2]
            out.append("| " + " | ".join(heads) + " |")
            out.append("|" + "|".join("---" for _ in heads) + "|")
            for r in rows:
                out.append("| " + " | ".join(md_cell(c) for c in r) + " |")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def h_cell(c) -> str:
    if isinstance(c, tuple):
        kind = c[0]
        if kind == "status":
            return f'<span class="badge {c[1]}">{c[1]}</span>'
        if kind == "swatch":
            return f'<span class="swatch" style="background:{c[1]}"></span>{html.escape(c[2])}'
        if kind == "link":
            u = html.escape(c[1])
            return f'<a href="{u}">{u}</a>'
        if kind == "refs":
            return f'<span class="refs">{html.escape(c[1])}</span>'
    return html.escape(str(c))


def to_html(blocks, spec) -> str:
    band = "".join(f'<span style="background:{t["colour"]}"></span>' for t in spec["tracks"]["list"])
    body = [f'<div class="band">{band}</div>']
    for b in blocks:
        if b[0] == "h":
            lvl = b[1]
            body.append(f"<h{lvl}>{html.escape(b[2])}</h{lvl}>")
        elif b[0] == "p":
            cls = f' class="{b[2]}"' if b[2] else ""
            body.append(f"<p{cls}>{html.escape(b[1])}</p>")
        elif b[0] == "list":
            body.append("<ul>" + "".join(f"<li>{h_cell(i)}</li>" for i in b[1]) + "</ul>")
        elif b[0] == "table":
            heads, rows, widths = b[1], b[2], b[3]
            cols = "".join(f'<col style="width:{w}">' for w in widths) if widths else ""
            th = "".join(f"<th>{html.escape(h)}</th>" for h in heads)
            trs = "".join("<tr>" + "".join(f"<td>{h_cell(c)}</td>" for c in r) + "</tr>" for r in rows)
            body.append(f"<table><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
    title = f"Spec sheet, revision {spec['revision']}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>
@page {{ size: A4; margin: 16mm 15mm 17mm 15mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Inter, "Helvetica Neue", Arial, sans-serif; font-size: 8.6pt; line-height: 1.45;
  color: #16161a; margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.band {{ display: flex; height: 2.6mm; margin: 0 0 9mm; border-radius: 1.3mm; overflow: hidden; }}
.band span {{ flex: 1; }}
h1 {{ font-family: "Inter Display", Inter, sans-serif; font-weight: 700; font-size: 25pt; letter-spacing: -0.02em;
  line-height: 1.05; margin: 0 0 3mm; }}
h2 {{ font-family: "Inter Display", Inter, sans-serif; font-weight: 650; font-size: 13pt; letter-spacing: -0.01em;
  margin: 8mm 0 2.5mm; padding-top: 2.2mm; border-top: 0.7pt solid #16161a; break-after: avoid; }}
h3 {{ font-size: 9.4pt; font-weight: 650; margin: 4.5mm 0 1.6mm; break-after: avoid; }}
p {{ margin: 0 0 2mm; }}
p.lead {{ font-size: 11pt; line-height: 1.4; max-width: 160mm; }}
p.note {{ color: #55555e; }}
p.meta {{ color: #55555e; font-size: 8pt; }}
ul {{ margin: 0 0 3mm; padding-left: 4.5mm; }}
li {{ margin: 0 0 1mm; }}
table {{ width: 100%; border-collapse: collapse; margin: 1mm 0 3.5mm; table-layout: fixed; }}
th {{ text-align: left; font-weight: 600; font-size: 6.8pt; text-transform: uppercase; letter-spacing: 0.07em;
  color: #55555e; border-bottom: 0.7pt solid #16161a; padding: 1mm 2.5mm 1mm 0; }}
td {{ vertical-align: top; padding: 1.25mm 2.5mm 1.25mm 0; border-bottom: 0.3pt solid #dcdce2; overflow-wrap: anywhere; }}
tr {{ break-inside: avoid; }}
a {{ color: inherit; text-decoration: none; overflow-wrap: anywhere; }}
.badge {{ display: inline-block; font-size: 6.4pt; font-weight: 650; letter-spacing: 0.05em; text-transform: uppercase;
  padding: 0.25mm 1.3mm; border-radius: 1.4mm; white-space: nowrap; line-height: 1.5; }}
.badge.owner {{ background: #16161a; color: #ffffff; border: 0.6pt solid #16161a; }}
.badge.proposed {{ border: 0.6pt solid #16161a; color: #16161a; }}
.badge.open {{ border: 0.6pt dashed #8a8a94; color: #55555e; }}
.badge.answered {{ background: #e9e9ee; color: #16161a; border: 0.6pt solid #e9e9ee; }}
.badge.reference {{ border: 0.6pt solid #dcdce2; color: #55555e; }}
.badge.superseded, .badge.rejected {{ border: 0.6pt solid #c4c4cc; color: #8a8a94; text-decoration: line-through; }}
.swatch {{ display: inline-block; width: 2.8mm; height: 2.8mm; border-radius: 0.7mm; vertical-align: -0.45mm;
  margin-right: 1.4mm; border: 0.3pt solid rgba(0,0,0,0.25); }}
.refs {{ color: #55555e; font-size: 7.6pt; }}
</style>
</head>
<body>
{chr(10).join(body)}
</body>
</html>
"""


# --------------------------------------------------------------------------------------
# The sheet
# --------------------------------------------------------------------------------------

def build(spec: dict, text: str) -> list:
    decisions = {d["id"]: d for d in spec["decisions"]}
    notes = comments(text)
    B = []

    def refs(ids) -> str:
        ids = [ids] if isinstance(ids, str) else list(ids or [])
        out = []
        for i in ids:
            d = decisions.get(i)
            out.append(f"{i} ({d['status']})" if d else i)
        return ", ".join(out)

    def get(path):
        node = spec
        for p in path.split("."):
            node = node[p]
        return node

    # the head
    tally: dict[str, int] = {}
    for d in spec["decisions"]:
        tally[d["status"]] = tally.get(d["status"], 0) + 1
    hp = spec["hard_problems"]
    certain = [h for h in hp if "conditional" not in h]
    uncounted = [h for h in hp if h.get("conditional", "").startswith("not counted")]
    answered = sum(1 for q in spec["open_questions"] if q.get("answer"))
    B.append(("h", 1, "Spec sheet"))
    B.append(("p", " ".join(spec["summary"].split()), "lead"))
    B.append(("p", f"Revision {spec['revision']}, {spec['updated']}. Name: {spec['name']}. Rendered from "
              "spec/instrument.toml by tools/sheet.py; never edited by hand. Where this sheet and the spec "
              "differ, the spec is right.", "meta"))
    B.append(("p", f"{len(spec['decisions'])} decisions: " + ", ".join(f"{n} {s}" for s, n in sorted(tally.items()))
              + f". {len(spec['requirements'])} requirements in the owner's words. {len(spec['open_questions'])} "
              f"questions, {len(spec['open_questions']) - answered} open and {answered} answered. {len(hp)} hard problems, "
              f"{len(certain)} of them certain, {len(hp) - len(certain) - len(uncounted)} only if an option that causes them is taken"
              + (f", and {len(uncounted)} in software, listed and not counted." if uncounted else "."),
              "meta"))
    B.append(("table", ["Status", "Means"], [[("status", s), w] for s, w in STATUS_WORDS.items()], ["22%", "78%"]))
    B.append(("p", "Sizes are in millimetres and weights in grams unless a name says otherwise. A line carries its "
              "part's status, unless it names the decision or the open question it rests on: then it carries that one's.",
              "note"))

    # at a glance
    body, keys, hood, oa = spec["body"], spec["keys"], spec["hood"], spec["open_area"]
    fr, br, feel, sens = keys["front_row"], keys["back_row"], keys["feel"], keys["sensing"]
    kn, bars, comp, der = hood["knobs"], hood["bar_indicator"], hood["compass"], spec["derived"]
    orch = body["reference_orchid"]
    tr = spec["tracks"]
    glance = [
        ("Size", f"{body['width']} × {body['depth']} mm; {body['height_at_front_edge']} mm tall at the front edge, "
                 f"{body['height_at_hood']} mm at the hood", body["status"], refs(body["decisions"])),
        ("Against the Orchid", f"{round(der['footprint_vs_orchid'] * 100)}% of its footprint "
                               f"({orch['width']} × {orch['depth']} × {orch['height']} mm)", body["status"], "R-02"),
        ("Keys", f"{fr['keys'] + br['keys']} keys in two identical rows: front {fr['notes']}, back {br['notes']}, "
                 f"the back row {keys['step_between_rows']} mm higher", keys["status"], refs(["D-001", "D-005", "D-009"])),
        ("Key size", f"{keys['white_pitch']} mm white pitch ({number(der['octave'])} mm octave), {keys['key_length']} mm "
                     f"long; black keys {number(keys['black_width'])} mm wide and {number(keys['black_height'])} mm high; "
                     f"{keys['travel']} mm travel", keys["status"], refs(["D-006", "D-007", "D-008"])),
        ("Mechanism", keys["mechanism"]["guide"], keys["mechanism"]["status"], refs(keys["mechanism"]["decision"])),
        ("Feel", f"{feel['force_from_top']} g from the top, {feel['force_rise']}; {feel['click']}",
         feel["status"], refs(feel["decision"]) + ("; pending: " + refs(feel["pending"]) if feel.get("pending") else "")),
        ("Sensing", f"{sens['method']}; {sens['rate_per_key_hz']} readings a second per key; "
                    + ", ".join(sens["outputs"]), sens["status"], refs(sens["decision"])),
        ("Key lights", spec["lights"]["per_key"], spec["lights"]["status"], refs(spec["lights"]["decisions"])),
        ("Tracks", ", ".join(t["name"] for t in tr["list"]) + f", and {tr['master']['name']}; loops are "
                   f"{tr['loop_length_bars']} bars by default", tr["status"], refs([tr["decision"], "D-014"])),
        ("Knobs", f"{kn['count']} endless knobs, {kn['diameter']} mm across and {number(kn['pitch'])} mm apart, each in a "
                  f"ring of {kn['ring_leds']} lights; {kn['sensing']}", kn["status"], refs(kn["decision"])),
        ("Bar lights", f"{bars['lights']} lights in one even row: {bars['grouping']}" if bars.get("row") == "even"
         else f"{bars['lights']} lights in {bars['grouping']}", bars["status"],
         refs([bars["decision"], bars["amended_by"]] if bars.get("amended_by") else bars["decision"])),
        ("Screen", comp["screen"], comp["status"], refs(comp["decisions"])),
        ("Open area", f"{oa['width']} × {oa['depth']} mm: a capture bar, an undo key, {len(oa['chord_types']['keys'])} "
                      f"chord-type keys ({', '.join(oa['chord_types']['keys'])}), a voicing roller and a "
                      f"{oa['morph_wheel']['diameter']} mm morph wheel", oa["status"], refs(oa["decision"])),
        ("Sound", spec["sound"]["engine"], spec["sound"]["status"], ""),
        ("Inputs and outputs", "required: " + "; ".join(spec["io"]["required"]) + ". Undecided: "
                               + "; ".join(spec["io"]["undecided"]), spec["io"]["status"], ""),
        ("Power", spec["power"]["note"], spec["power"]["status"], refs(["Q-06"])),
    ]
    B.append(("h", 2, "At a glance"))
    B.append(("table", ["Item", "Value", "Status", "Rests on"],
              [[a, b, ("status", c), ("refs", d)] for a, b, c, d in glance], ["15%", "55%", "11%", "19%"]))

    # production power and hard problems
    pp = spec["power_and_problems"]
    B.append(("h", 2, "Production power and hard problems"))
    B.append(("p", pp["production_power"], ""))
    B.append(("p", f"Hard problems: {pp['hard_problem_count']} certain. {pp['hard_problem_count_note']}", ""))
    B.append(("table", ["Id", "Problem", "Applies", "What makes it hard"],
              [[h["id"], h["title"], h.get("conditional", "always"), h["problem"]] for h in hp],
              ["7%", "18%", "17%", "58%"]))

    # the design, part by part
    B.append(("h", 2, "The design, part by part"))

    questions = {q["id"]: q for q in spec["open_questions"]}

    def row_status(path: str, k: str, v, st: str) -> str:
        """A line that names the decisions it rests on carries their status, where they agree; a line
        that names only unanswered questions is open. Otherwise it carries its part's."""
        if st == "reference":
            return st
        said = value_text(k, v) + " " + notes.get(f"{path}.{k}", "")
        ds = {decisions[i]["status"] for i in re.findall(r"\bD-\d{3}\b", said) if i in decisions}
        qs = [questions[i] for i in re.findall(r"\bQ-\d{2}\b", said) if i in questions]
        if len(ds) == 1:
            return ds.pop()
        if not ds and qs and not any(q.get("answer") for q in qs):
            return "open"
        return st

    def part(path: str, node: dict, status: str, level: int, title: str):
        st = "reference" if path in REFERENCE else node.get("status", status)
        B.append(("h", level, title))
        line = [f"Status: {st}."]
        rest_on = node.get("decisions", node.get("decision"))
        if rest_on:
            line.append("Rests on " + refs(rest_on) + ".")
        if node.get("pending"):
            line.append("Proposals pending: " + refs(node["pending"]) + ".")
        rows, subtables = [], []
        for k, v in node.items():
            if k in META or isinstance(v, dict):
                continue
            if isinstance(v, list) and v and all(isinstance(x, dict) for x in v) and not (path == "tracks" and k == "list"):
                cols = list(dict.fromkeys(c for x in v for c in x))
                subtables.append((human(k), [human(c) for c in cols] + ["Status"],
                                  [[str(x.get(c, "")) for c in cols] + [("status", st)] for x in v]))
                continue
            if path == "tracks" and k == "list":
                for t in v:
                    rows.append([t["name"], ("swatch", t["colour"], t["colour"]), ("status", st)])
                continue
            if k.endswith("_colour"):
                rows.append([human(k), ("swatch", v, v), ("status", st)])
                continue
            text_v = value_text(k, v)
            note = notes.get(f"{path}.{k}")
            rows.append([human(k), text_v + (f" ({note})" if note else ""), ("status", row_status(path, k, v, st))])
        B.append(("p", " ".join(line), "meta"))
        if rows:
            B.append(("table", ["Item", "Value", "Status"], rows, ["24%", "64%", "12%"]))
        for name, heads, srows in subtables:
            B.append(("h", min(level + 1, 4), f"{title}: {name.lower()}"))
            share = f"{88 / (len(heads) - 1):.0f}%"
            B.append(("table", heads, srows, [share] * (len(heads) - 1) + ["12%"]))
        for k, v in node.items():
            if isinstance(v, dict) and k not in META:
                sub = f"{path}.{k}"
                part(sub, v, st, min(level + 1, 4), SUBTITLES.get(sub, human(k)))

    for key, title in PARTS:
        part(key, spec[key], spec[key].get("status", "open"), 3, title)

    # derived values
    B.append(("h", 2, "Derived values"))
    B.append(("p", "Computed from the design values; tools/check.py recomputes each one and fails on a mismatch.", "note"))
    rows = [[human(k), number(v) + (f" ({notes[f'derived.{k}']})" if f"derived.{k}" in notes else "")]
            for k, v in der.items() if not isinstance(v, dict)]
    B.append(("table", ["Value", "Is"], rows, ["30%", "70%"]))
    pc = der["piano_for_comparison"]
    B.append(("h", 3, SUBTITLES["derived.piano_for_comparison"]))
    B.append(("table", ["Value", "Is"], [[human(k), value_text(k, v)] for k, v in pc.items()], ["30%", "70%"]))

    # open questions
    B.append(("h", 2, "Open questions"))
    def so_far(q):
        bits = []
        if q.get("answer"):
            bits.append("Answered: " + q["answer"])
        if q.get("found"):
            bits.append("Found: " + q["found"])
        if q.get("research"):
            bits.append("Research: " + q["research"])
        return " ".join(bits)
    B.append(("p", "A question with an answer stays listed, marked answered, so its history is kept.", "note"))
    B.append(("table", ["Id", "State", "Question", "Decides", "So far"],
              [[q["id"], ("status", "answered" if q.get("answer") else "open"), q["question"], q.get("decides", ""),
                so_far(q)] for q in spec["open_questions"]],
              ["7%", "11%", "30%", "26%", "26%"]))

    # the paperwork
    B.append(("h", 2, "Paperwork"))
    B.append(("p", "Which of the papers a hardware product needs exist yet.", "note"))
    B.append(("table", ["Paper", "State"], [[human(k), v] for k, v in spec["deliverables"].items()], ["26%", "74%"]))

    # requirements
    B.append(("h", 2, "Requirements, in the owner's words"))
    B.append(("p", "Newer words win over older ones. Quotes were dictated by speech to text and are kept exactly.", "note"))
    B.append(("table", ["Id", "Date", "Requirement", "The owner's words"],
              [[r["id"], r["date"], r["text"], "“" + r["quote"] + "”"] for r in spec["requirements"]],
              ["7%", "11%", "36%", "46%"]))

    # decisions
    B.append(("h", 2, "Decision log"))
    B.append(("p", "What each decision decides. Its reasons, costs, alternatives and the owner's words are in the spec.", "note"))
    def decided(d):
        if d.get("what"):
            return d["what"]
        chosen = next((o for o in d.get("options", []) if o["id"] == d.get("decided")), None)
        if chosen:
            return f"Option {chosen['id']}: {chosen.get('what', '')}"
        if d.get("why"):
            return d["why"]
        return "In the owner's words: “" + d["owner_quote"] + "”" if d.get("owner_quote") else ""

    def decides(d):
        out = [decided(d)]
        if d.get("amended_by"):                         # what has changed it since, so an old wording is not read as current
            note = d.get("amendment_note")
            out.append("Amended since by " + refs(d["amended_by"]) + (": " + note[0].lower() + note[1:] if note else "."))
        if d.get("superseded_by"):
            out.append("Replaced by " + refs(d["superseded_by"]) + ".")
        return " ".join(o for o in out if o)
    B.append(("table", ["Id", "Status", "Date", "Decision", "What it decides"],
              [[d["id"], ("status", d["status"]), d["date"], d["title"], decides(d)]
               for d in spec["decisions"]],
              ["7%", "12%", "11%", "18%", "52%"]))

    # sources
    B.append(("h", 2, "Sources"))
    B.append(("table", ["Id", "Source", "Where"],
              [[s["id"], s["what"] + (" Note: " + s["note"] if s.get("note") else ""),
                ("link", s["url"]) if s.get("url") else s.get("where", "")]
               for s in spec["sources"]], ["7%", "58%", "35%"]))
    return B


def render(spec: dict | None = None, text: str | None = None) -> dict[Path, str]:
    text = text if text is not None else SPEC.read_text()
    spec = spec if spec is not None else tomllib.loads(text)
    blocks = build(spec, text)
    return {OUT_MD: to_md(blocks), OUT_HTML: to_html(blocks, spec)}


if __name__ == "__main__":
    for path, out in render().items():
        path.write_text(out)
        print(f"wrote {path.relative_to(ROOT)} ({len(out):,} bytes)")
