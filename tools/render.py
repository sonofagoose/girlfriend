"""Makes the pages for reading: spec/SPEC.md (the instrument), spec/RECORD.md (who decided what and why, the owner's words, the sources),
spec/parts.csv, and the page that tools/pdf.js prints as spec/spec.pdf.

Every line comes from spec/instrument.toml. If words in that file are on neither page, this script stops and names them, so none can be
left out. Sizes are different: the pages show those a hand, a shop or an enclosure needs, and the rest stay in the file and the 3D model.
Usage: python3 tools/render.py [file for the PDF's page]"""
import csv
import html
import io
import re
import sys
from pathlib import Path

import instrument as I

ROOT, num = I.ROOT, I.num
STATUS = {"owner": "The owner's", "decided": "Decided", "proposed": "Proposed"}


def usd(x, cents=True):
    return f"${x:,.2f}" if cents else f"${x:,.0f}"


def money(x):
    """A price for one part: cents, and under a dollar as fine as it was read."""
    t = f"{x:,.{4 if x < 1 else 2}f}".rstrip("0")
    return t + "0" * (2 - len(t.split(".")[1]))


def show(v, unit=""):
    if unit == "%":
        return f"{v:.0%}"
    if isinstance(v, list):
        if v and all(isinstance(x, (int, float)) for x in v):
            v = (" × " if unit == "mm" and len(v) <= 3 else ", ").join(num(x) for x in v)
            unit = unit.replace("each ", "")
        else:
            v = ", ".join(str(x) for x in v)
    else:
        v = num(v)
    return f"{v} {unit}".strip() if v != "" else "none"


TIMES = re.compile(r"(?<=\d) x (?=\d)")


class Doc:
    """A page as a list of blocks, written out as Markdown and as HTML."""

    def __init__(self, status, titles):
        self.blocks, self.titles, self.status = [], titles, status

    def who(self, ids):
        """Who decided what, each decision under its own status: one proposal in a section never makes the rest look like proposals."""
        said = {word: [i for i in ids if self.status[i] == st] for st, word in STATUS.items()}
        return ". ".join(f"{word}: {', '.join(those)}" for word, those in said.items() if those)

    def name_sections(self, s):
        """Where the spec names one of its sections as [section], the page gives its heading. Done last, when every heading is written."""
        def heading(m):
            t = s
            for k in m[1].split("."):
                t = t[k]
            return self.titles[id(t)]
        named = lambda x: re.sub(r"\[\[?([a-z_.]+)\]?\]", heading, x) if isinstance(x, str) else x
        self.blocks = [(b[0], b[1], [[named(c) for c in r] for r in b[2]], *b[3:]) if b[0] == "t" else tuple(named(x) for x in b) for b in self.blocks]

    def h(self, level, text):
        self.blocks.append(("h", level, TIMES.sub(" × ", text)))

    def p(self, text, kind=""):
        self.blocks.append(("p", TIMES.sub(" × ", text), kind))

    def ul(self, items):
        self.blocks.append(("ul", [TIMES.sub(" × ", x) for x in items]))

    def table(self, head, rows, kind="", widths=()):
        """Widths are each column's share of the paper, in percent; without them the text decides."""
        rows = [[TIMES.sub(" × ", str(c)) for c in r] for r in rows]
        assert all(len(r) == len(head) for r in rows), (head, rows[0] if rows else "")
        assert not widths or (len(widths) == len(head) and sum(widths) == 100), (head, widths)
        self.blocks.append(("t", head, rows, kind, widths))

    def img(self, path, alt, tall=0, panels=0):
        """On paper: tall is the most it may stand, in mm; panels is how many of its panels are shown, where a table beside it says the rest."""
        self.blocks.append(("i", path, alt, tall, panels))

    def md(self):
        out = []
        cell = lambda c: c.replace("|", "\\|").replace("\n", " ")
        for b in self.blocks:
            if b[0] == "h":
                out.append("#" * b[1] + " " + b[2])
            elif b[0] == "p":
                out.append(("> " if b[2] == "quote" else "") + (f"*{b[1]}*" if b[2] == "status" else b[1]))
            elif b[0] == "ul":
                out.append("\n".join(f"- {x}" for x in b[1]))
            elif b[0] == "t":
                out.append("\n".join(["| " + " | ".join(b[1]) + " |", "|" + "---|" * len(b[1])] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in b[2]]))
            elif b[0] == "i":
                out.append(f"![{b[2]}]({b[1]})")
        return "\n\n".join(out) + "\n"

    def html(self):
        def inline(t):
            t = html.escape(t, quote=False)
            t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
            t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
            t = re.sub(r"(?<![\w/.-])((?:D|R|S|T|Q|P|HP)-\d+|\d{4}-\d\d-\d\d)(?![\w/-])", r'<span class="id">\1</span>', t)
            return re.sub(r"(?<![\"=>])(https?://[^\s<;,)]+)", lambda m: f'<a href="{m[1]}">{m[1]}</a>', t)
        out = []
        for b in self.blocks:
            if b[0] == "h":
                out.append(f"<h{b[1]}>{inline(b[2])}</h{b[1]}>")
            elif b[0] == "p":
                out.append(f'<p class="{b[2]}">{inline(b[1])}</p>')
            elif b[0] == "ul":
                out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
            elif b[0] == "t":
                widths = "<colgroup>" + "".join(f'<col style="width:{w}%">' for w in b[4]) + "</colgroup>" if b[4] else ""
                out.append(f'<table class="{b[3]}{" fixed" if widths else ""}{" short" if len(b[2]) <= 8 else ""}">{widths}<thead><tr>' + "".join(f"<th>{inline(x)}</th>" for x in b[1]) + "</tr></thead><tbody>"
                           + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table>")
            elif b[0] == "i":
                out.append(f'<img src="{b[1]}" alt="{html.escape(b[2])}" data-tall="{b[3]}" data-panels="{b[4]}">')
        return "\n".join(out)


def upper(t):
    return t[:1].upper() + t[1:]


def sentences(*things):
    """Whole sentences out of what the spec gives as fragments."""
    return " ".join(upper(x) + ("" if x[-1] in ".?!)\"" else ".") for x in things if x)


def section(d, sec, title, known, level=2, more=()):
    """A heading, who decided it, and a line for each key named here. Words that nobody named are found by left_out()."""
    d.h(level, title)
    d.titles[id(sec)] = title
    if "status" in sec:
        d.p(d.who(sec["decisions"]), "status")
    rows = [(label, upper(show(sec[key], *unit))) for key, label, *unit in known if key in sec] + list(more)
    if rows:
        d.table(["", ""], rows, "facts")


def the_spec(s, titles):
    """spec/SPEC.md: the instrument itself, for whoever builds it or decides on it."""
    d, c, pw, fw = Doc({x["id"]: x["status"] for x in s["decisions"]}, titles), I.costs(s), I.power(s), I.firmware(s)
    b, h, f, k, sc, t = s["body"], s["hood"], s["face"], s["keys"], s["screen"], s["tracks"]
    el, inn, orchid = s["electronics"], s["inside"], next(r for r in s["rivals"] if r["name"] == "Orchid")
    lights, n = el["lights"], I.counts(s)
    by = lambda st: [x for x in s["decisions"] if x["status"] == st]

    d.h(1, "The instrument: specification")
    d.p(f"Revision {s['revision']}, {s['updated']}. {'Called ' + s['name'] + '.' if s['name'] else 'It has no name yet (Q-13).'} Made from `spec/instrument.toml`, so change that file and never this page.")
    d.p(s["summary"])
    d.img("../model/outside.png", "The instrument, from the 3D model")
    d.p(f"**Where the production power is.** {s['production_power']}")
    d.p("Who decided each thing, why, what else was weighed, the owner's own words and the sources are in [`RECORD.md`](RECORD.md). A number like D-107, R-38 or S-90 points there. T, Q and HP numbers are on this page.")
    d.table(["Mark", "What it means", "How many"], [(STATUS[x], upper(s["record"]["statuses"][x]), len(by(x))) for x in ("owner", "decided", "proposed")])
    d.titles[id(s["record"])] = "The top of the specification"
    d.p("\"(Claude's sums)\" marks arithmetic, and \"(Claude's estimate)\" a guess with no price or measurement behind it. Sizes in millimetres, weights in grams, money in US dollars.")

    d.h(2, "At a glance")
    foot = b["width"] * b["depth"] / (orchid["size"][0] * orchid["size"][1])
    d.table(["", ""], [
        ("Size", f"{num(b['width'])} × {num(b['depth'])} × {num(b['height'])} mm, {foot:.0%} of the Orchid's footprint"),
        ("Weight", f"{b['weight']:,} g, where the Orchid is {orchid['weight']:,} g"),
        ("Keys", f"{n['keys']} full-travel keys in two rows, {f['front_row']['notes']} and {f['back_row']['notes']}, {k['row_pitch']} mm long, with speed, release and pressure"),
        ("Controls", f"{n['knobs']} knobs, one wheel, {n['eight']} chord keys. No other button, fader or touch"),
        ("Tracks", f"{t['count']}, each holding anything, with {t['clips']['each_track']} clips. {t['sections']['count']} sections, and any metre"),
        ("Sound", "Sonido, on every track: synth engine or sampler"),
        ("Screen", sc["panel"]["make"]),
        ("In and out", ", ".join(x["label"] for x in s["back"]["sockets"] if x["socket"] not in ("slide switch", "lit key"))),
        ("Processors", f"{el['main']['chip'].split(',')[0]} with {el['main']['memory'].split(',')[0]} and {el['main']['storage']}, and {el['second']['chip'].split(',')[0]}"),
        ("Key to sound", f"{fw['latency_ms']:.1f} ms (Claude's sums)"),
        ("Battery", f"{s['power']['watt_hours']} Wh, about {pw['normal_hours']:.1f} hours of playing, {pw['flat_out_hours']:.1f} flat out (Claude's sums)"),
        ("Cost, landed in the United States", f"{usd(c['landed'][0], False)} each from a run of 1,000, and {usd(c['landed'][1], False)} from 10,000 (Claude's sums)"),
        ("Price", f"{usd(c['price'], False)}, sold {s['cost']['price']['sold']}. {d.who(s['cost']['price']['decisions'])}"),
    ], "facts")
    for x in s["decisions"]:
        if x["status"] != "proposed" and "waits_for" in x:
            d.p(f"**Decided, and not drawn yet: {x['title'][0].lower() + x['title'][1:]}** ({x['id']}, {x['status']}). {x['note']}. It waits for {x['waits_for']}, below.")
    d.img("../drawings/face.png", "The face from above, to scale", tall=205)

    d.h(2, "Waiting for the owner's yes")
    d.p("How it plays and looks, where the owner has not decided yet. The drawings and the 3D model show these as proposed." + (" One that sends you to a question below is not drawn yet." if any("waits_for" in x for x in by("proposed")) else ""))
    d.table(["", "What", "Why", "What it costs to make", "Also weighed"], [(x["id"], x["title"], x.get("why", "") + (" " + x["note"] if x.get("note") else "") + (f" See {x['waits_for']}." if "waits_for" in x else ""), upper(x["costs"]), " ".join(x.get("considered", []))) for x in by("proposed")], "small", (7, 22, 34, 17, 20))
    d.h(3, "Open questions")
    d.table(["", "Question", "It decides"], [(x["id"], x["question"], upper(x["decides"])) for x in s["questions"]])

    d.h(2, "How it compares")
    me = dict(name="**This**", dollars=c["price"], size=[b["width"], b["depth"], b["height"]], weight=b["weight"], battery=f"about {pw['normal_hours']:.1f} hours",
              tracks=str(t["count"]), played_on=f"{n['keys']} keys, {n['eight']} chord keys", microphone_48v="one", guitar="yes", sections=f"{t['sections']['count']}, copied live", metre="any, shown in light", sources=[])
    d.table(["", "Price", "Size, mm", "Weight, g", "Battery", "Tracks", "Played on", "48 V microphone", "Guitar", "Sections", "Metre", "Source"],
            [(r["name"], usd(r["dollars"], False) if r.get("dollars") else "not read", show(r["size"], "mm")[:-3] if r.get("size") else "not read", num(r["weight"]) if r.get("weight") else "not read",
              r["battery"], r["tracks"], r["played_on"], r["microphone_48v"], r["guitar"], r["sections"], r["metre"], ", ".join(r["sources"])) for r in [me] + s["rivals"]], "small wrap", (10, 6, 13, 7, 9, 6, 10, 9, 7, 8, 9, 6))

    # ---- the thing itself
    section(d, b, "The body", [
        ("width", "Width, over the ends", "mm"), ("depth", "Depth", "mm"), ("height", "Height, table to the top of the ends", "mm"), ("sockets_stand_out", "Sockets stand out behind", "mm"),
        ("weight", "Weight", "g"), ("metal_width", "Metal, width", "mm"), ("metal_depth", "Metal, depth", "mm"), ("end_thickness", "Each end", "mm thick"), ("ends_reach", "Each end reaches in front of the metal, and behind it", "each mm"), ("floor", "Floor", "mm"), ("back_wall", "Back wall", "mm"),
        ("front_lip_height", "Front lip, above the metal's underside", "mm"), ("feet", "Feet", "mm"),
        ("material", "Metal"), ("closing", "How it closes"), ("main_board_forward", "The main board sits forward while the metal goes on", "mm"), ("heat", "Heat")])
    section(d, h, "The hood", [("slope_degrees", "It lies back", "degrees"), ("starts_at", "Its front edge, from the front of the metal", "mm"), ("front_edge_up", "Its front edge, up from the metal's underside", "mm"), ("length", "Up its slope, to the crest", "mm")], level=3,
            more=[("Its sheets, from the outside in", f"Smoked face {num(h['face'])} mm, black mask {num(h['mask'])} mm, light board {num(h['board'])} mm, each {num(h['sheets'])} mm up the slope")])
    section(d, inn, "What stands on what", [], level=3)
    d.p("Heights above the metal's underside.")
    d.table(["", "mm"], [("Front key board, its underside", num(inn["front_board"])), ("Front key plate, its top", num(inn["front_plate_top"])), ("Back key board, its underside", num(inn["back_board"])), ("Back key plate, its top", num(inn["back_plate_top"])),
                         ("Main board, its underside", num(inn["main_board_under"])), ("The battery's tin, its top", num(inn["tin_top"]))]
            + [(f"{x.replace('_', ' ').replace('naturals', 'white keys').capitalize()}, their tops with the keys up", num(v)) for x, v in f["heights"].items()], "facts")
    d.p("Every other size, down to a hook, is in `spec/instrument.toml` with a word on what it is for, and in the 3D model (`model/instrument.step.gz`), which is made from it.")
    section(d, s["look"], "The look", [("metal", "The metal"), ("ends", "The ends"), ("hood", "The hood's face"), ("keys", "The keys and the eight"), ("wheel", "The wheel and its deck")])

    section(d, f, "The face", [("rule", "The rule"), ("exact_places", "The places"), ("sharps_switch_further_back", "A sharp's switch, behind the white keys' in its row", "mm")])
    d.p("x is measured from the middle, y from the front of the metal.")
    row = lambda r: ", ".join(num(x) for x in r)
    fr, br, w, e8, kn, scr, st = f["front_row"], f["back_row"], f["wheel"], f["eight"], f["knobs"], f["screen"], f["strip"]
    sharps_y = lambda r: num(r["switch_y"] + f["sharps_switch_further_back"])
    d.table(["What", "x", "y"], [
        (f"Front row, {fr['notes']}: white keys", row(fr["naturals_x"]), f"caps {' to '.join(num(y) for y in fr['cap_y'])}, switches {num(fr['switch_y'])}"), ("Front row: sharps", row(fr["sharps_x"]), f"switches {sharps_y(fr)}"),
        (f"Back row, {br['notes']}: white keys", row(br["naturals_x"]), f"caps {' to '.join(num(y) for y in br['cap_y'])}, switches {num(br['switch_y'])}"), ("Back row: sharps", row(br["sharps_x"]), f"switches {sharps_y(br)}"),
        (f"Wheel, {w['diameter']} mm across", num(w["centre"][0]), num(w["centre"][1])), (f"Its deck, {show(w['deck'], 'mm')}, printed {' and '.join(w['printed'])}", num(w["deck_middle"][0]), num(w["deck_middle"][1])),
        (f"The eight, each {show(e8['cap'], 'mm')}, near row: {', '.join(e8['near_row'])}", row(e8["columns_x"]), num(e8["rows_y"][0])), (f"The eight, far row: {', '.join(e8['far_row'])}", row(e8["columns_x"]), num(e8["rows_y"][1])),
        (f"Knobs 1 to {n['knobs']}, {kn['diameter']} mm across", row(kn["x"]), f"{num(kn['up_the_slope'])} up the hood"), (f"Screen's window, {show(scr['window'], 'mm')}", num(scr["centre_x"]), f"{num(scr['up_the_slope'])} up the hood"),
        (f"Strip, {st['lights']} lights in one even row", f"{num(st['first_x'])} to {num(st['last_x'])}", f"{num(st['up_the_slope'])} up the hood")], "small wrap", (42, 38, 20))
    d.p("Marked on the front lip: " + ", ".join(f"{x['word']} under the seam of {' and '.join(x['under'])}" for x in e8["printed_on_the_lip"]) + ".")

    section(d, k, "The keys", [
        ("row_pitch", "Key length, front to back, with its gap", "mm"), ("white_pitch", "White keys, centre to centre", "mm"), ("white_cap", "White key's top, without the gaps", "mm"),
        ("sharp", "Sharp", "mm"), ("sharp_above_naturals", "Sharps stand above the white keys by", "mm"), ("step_between_rows", "The back row stands higher by", "mm"), ("travel", "Travel", "mm"), ("force", "Force"),
        ("switch", "Switch"), ("levelling", "What keeps a key level"), ("plate", "Plate"), ("under_the_front_row", "Under the front row"), ("reading", "How it is read"), ("answer", "Learning your touch")])
    section(d, s["eight"], "The eight", [("what", "What they do"), ("acts_on", "Acts on"), ("one_finger", "One finger")],
            more=[("Near row", ", ".join(e8["near_row"])), ("Far row", ", ".join(e8["far_row"]))])
    d.table(["Pressed together", "Gives"], [(x["keys"], upper(x["gives"])) for x in s["eight"]["seams"]])
    section(d, s["knobs"], "The knobs", [("turned", "What it is"), ("read_by", "How it is read"), ("ring", "Its ring"), ("ring_from_centre", "The ring's inner and outer edge, from the knob's centre", "each mm"), ("lights_each", "Lights in each")])
    section(d, s["wheel"], "The wheel", [("what", "What it is"), ("read_by", "How it is read"), ("ticks", "Ticks"), ("lights", "Lights")])
    section(d, s["strip"], "The strip", [("what", "What it shows"), ("now", "Now"), ("if_the_metre_changes", "If the metre changes")])
    d.table(["Metre", "The strip shows"], [(x["metre"], x["shows"]) for x in s["strip"]["metres"]])
    section(d, sc, "The screen", [("picture", "The picture"), ("only_shows", "It only shows")])
    d.img("../drawings/screen.png", "The screen at rest and while things are held")
    section(d, sc["panel"], "The screen's panel", [("make", "Panel"), ("picture_size", "Picture", "mm"), ("pixel", "Pixel", "mm"), ("glass", "Glass", "mm"), ("place", "Where")], level=3)
    section(d, sc["middle"], "The middle of the screen", [("at_rest", "At rest"), ("while_something_is_held", "While something is held"), ("naming", "Naming a chord"), ("in_the_rings", "In the rings")], level=3)
    lay = sc["layout"]
    section(d, lay, "The picture's sizes", [("cells_per_side", "Keys on each side"), ("order", "Clockwise from the top left"), ("band_top", "Outer and inner ring, top and bottom", "each mm"), ("side_ratio", "Both rings at the sides, against top and bottom", "times as thick"), ("line", "Line between two keys", "mm"),
                                            ("pad", "Room round a name", "mm"), ("minor_m", "The m of a minor, against its letter", "times as tall"), ("staff_space", "Between two lines of the staff", "mm")], level=3,
            more=[("Lettering", ", ".join(f"{x.replace('_', ' ')} {num(v)}" for x, v in lay["fonts"].items()) + " mm")])
    d.table(["Colour on the screen", ""], [(x.replace("_", " ").capitalize(), f"`{v}`") for x, v in lay["colours"].items()] + [(f"The chord {x} of the key", f"`{v}`") for x, v in lay["function_colours"].items()])
    d.h(2, "Drawings")
    d.p("Cut through in two places. The colours only tell the pieces apart, and the numbers are those of the parts list.")
    d.img("../model/cut.png", "The 3D model cut through a key of each row, a knob and the battery, and through the wheel, a sharp and the screen")
    d.img("../drawings/sizes.png", "From above, from behind and from the right, to scale, with every size that matters", tall=258)
    cols = s["colours"]
    section(d, cols, "What the lights mean", [("rule", "The rule"), ("in_the_key", "Keys"), ("the_wheel", "The wheel"), ("a_ring_playing", "A ring while its loop plays"), ("a_ring_muted", "A ring that is muted"), ("a_ring_waiting", "A ring that waits"),
                                             ("the_sound_in_your_hands", "The sound in your hands"), ("never_colour_alone", "Never colour alone")])
    d.table(["Colour", ""], [(x.capitalize(), f"`{v}`") for x, v in cols.items() if isinstance(v, str) and v.startswith("#")])

    # ---- how it plays
    pl = s["play"]
    section(d, pl, "How it plays", [("rule", "The rule"), ("click_or_hold", "Click or hold")])
    d.titles[id(pl["chords"])], d.titles[id(pl["controls"])] = "Chords and notes", "The controls"
    d.h(3, "Chords and notes")
    d.table(["Do this", "It gives", ""], [(x["do"], upper(x["gives"]), d.who(x["decisions"])) for x in pl["chords"]], widths=(29, 54, 17))
    d.img("../drawings/how-it-plays.png", "Both hands on the face, and what each thing does")
    d.h(3, "The controls")
    d.table(["", "Turn", "Push in and turn", "Click", "Hold", ""], [(f"**{x['control']}**", upper(x["turn"]), upper(x["push_and_turn"]), upper(x["click"]), upper(x["hold"]) + (f". Double click: {x['double_click']}" if x.get("double_click") else ""), d.who(x["decisions"])) for x in pl["controls"]], "small wrap", (14, 15, 13, 21, 27, 10))
    section(d, t, "Tracks, clips and sections", [("count", "Tracks"), ("what", "What a track is"), ("lengths", "A loop's length", "bars"), ("default_bars", "It starts from", "bars")])
    d.img("../drawings/sections-and-metres.png", "Clips under a knob, sections under the wheel, and the strip in five metres")
    section(d, t["clips"], "Clips", [("each_track", "Each track"), ("reach", "How to reach them"), ("lit", "A lit key"), ("dark", "A dark key"), ("bright_again", "The bright key again"), ("on_the_screen", "On the screen")], level=3)
    section(d, t["clips_length"], "A new clip's length", [("length_of_a_new_clip", "How it is set")], level=3)
    section(d, t["sections"], "Sections", [("count", "How many"), ("reach", "How to reach them"), ("lit", "A lit key"), ("dark", "A dark key"), ("made_by", "Made by"), ("on_a_change", "On a change"), ("remembers", "Remembers"), ("on_the_screen", "On the screen")], level=3)
    section(d, t["keeping"], "Keeping what was played", [("click", "A click"), ("shown_first", "Shown first"), ("on_a_sounding_clip", "On a clip that sounds"), ("on_a_muted_clip", "On a clip that is muted"), ("timing", "When"), ("no_guessing", "No guessing")], level=3)
    section(d, t["more"], "What else a loop can do", [("new_chords", "New chords"), ("a_muted_loop", "A muted loop"), ("finish", "Finishing a song"), ("kept", "What is kept"), ("tempo_change", "A new tempo"), ("on_waking", "On waking"), ("in_a_minor_key", "In a minor key")], level=3)
    section(d, s["sound"], "Sound", [("engine", "The engine"), ("patches", "Patches"), ("no_menus", "No menus")])
    section(d, s["sound"]["more"], "What a sound holds", [("one_patch", "One patch"), ("how_deep", "How deep a key speaks"), ("the_room", "The room"), ("gain", "Gain")], level=3)

    # ---- the works
    section(d, el, "The electronics", [("what", "What"), ("made_from", "Made from"), ("cable", "The cables between the boards"), ("cable_ways", "Ways in each cable")])
    names = {x["id"]: x["name"] for x in el["blocks"]}
    d.table(["What is inside", "Chip", "On", "Does"], [(x["name"], upper(x.get("chip", "")), x["board"], upper(x["does"])) for x in el["blocks"]])
    d.table(["", "From", "To", "By", "Carries"], [(i, names[x["from"]], names[x["to"]], upper(x["kind"]), upper(x["carries"])) for i, x in enumerate(el["links"], 1)])
    d.p("The same numbers stand on the lines of the picture.")
    d.img("../drawings/system.png", "Every chip and board, and what passes between them", tall=175, panels=1)
    section(d, el["main"], "Main processor", [("chip", "Chip"), ("memory", "Memory"), ("storage", "Storage"), ("runs", "Runs"), ("why", "Why this one"), ("gate", "Proved by"), ("if_the_gate_fails", "If it fails")], level=3)
    sec = el["second"]
    section(d, sec, "Second processor", [("chip", "Chip"), ("runs", "Runs"), ("lights_after_the_power_key", "After the power key"), ("pins_there", "Pins it has")], level=3)
    d.table(["Pins used for", "How many"], [(upper(x["use"]), x["number"]) for x in sec["pins"]] + [("**Used**", f"**{s['worked']['pins']}**")])
    d.h(3, "Boards")
    d.table(["", "Size, mm", "Layers", "Where", "Carries"], [(x["name"], show(x["size"], "mm")[:-3] + (f", with an ear {show(x['ear'], 'mm')[:-3]}" if x.get("ear") else ""), x["layers"], upper(x["place"]), upper(x["carries"])) for x in el["boards"]])
    d.h(3, "Cables")
    d.table(["", "Length, mm", "Carries (ways)"], [(x["name"], x["length"], upper(", ".join(f"{y['what']} ({y['ways']})" for y in x["carries"]))) for x in el["cables"]])
    board = {x["id"]: x["name"].lower() for x in el["boards"]}
    se, across = el["sensing"], lambda x: ", ".join(f"{v} on the {board[b]}" for b, v in x.items())
    section(d, se, "Reading the hands", [("sensor", "Sensor"), ("microseconds_a_reading", "A reading takes", "microseconds"), ("passes_a_second", "Passes a second"), ("slow_channels_a_pass", "Knob sensors read on each pass"),
                                         ("groups", "Groups, powered one by one"), ("milliamps_a_sensor", "Each draws", "mA"), ("resting", "Resting"), ("levels", "Levels")], level=3, more=[
        ("Sensors", f"{n['sensors']}: {se['a_key']} under each of {n['switches']} keys, {se['a_knob']} under each of {n['knobs']} knobs, {se['the_wheel']} under the wheel. That is {across(n['sensors_on'])}"),
        ("All of them on", f"{n['sensors'] * se['milliamps_a_sensor']} mA"), ("Sixteen-way switches", f"{n['pickers']}: {across(se['switches'])}"),
        ("Read on every pass", f"{n['read_every_pass']} sensors, and {se['slow_channels_a_pass']} of the knobs', in {fw['scan_us']} of the {num(fw['pass_us'])} microseconds a pass has (Claude's sums)")])
    section(d, lights, "Lights", [("kinds", "Kinds"), ("places_a_driver", "Lights a driver can hold"), ("why_two_in_front", "Why two under the front row"), ("dimming", "Dimming"), ("daylight", "Daylight")], level=3, more=[
        ("Lights", f"{n['lights']}: {n['small_lights']} small colour, {n['switches']} brighter colour, {n['strip']} white, {n['strip']} red. That is {across(n['lights_on'])}"), ("Drivers", f"{n['light_drivers']}: {across(lights['drivers'])}")])
    section(d, s["sound_path"], "Sound in and out", [("rate", "Rate"), ("microphone", "Microphone"), ("guitar_or_line", "Guitar or line"), ("outputs", "Outputs"), ("headphones", "Headphones"), ("nothing_plugged_in", "With nothing plugged in"), ("own_microphone", "A microphone of its own")])
    section(d, s["back"], "The back, from the left as seen from the front", [])
    d.p("x is measured from the middle, and up from the metal's underside.")
    d.table(["Label", "x, mm", "Up, mm", "Hole, mm", "Socket", "Does"], [(x["label"], x["x"], num(x["up"]), show(x["hole"], "mm")[:-3], upper(x["socket"]), upper(x["does"])) for x in s["back"]["sockets"]])
    d.p(upper(s["back"]["names"]) + ".")
    po = s["power"]
    section(d, po, "Power", [("battery", "Battery"), ("watt_hours", "Energy", "Wh"), ("usable_share", "Share that can be used", "%"), ("place", "Where it sits"), ("power_chip", "Power chip"), ("charging", "Charging"), ("sleep", "Sleep"), ("heat_rule", "Heat and cold"),
                             ("other_supplies", "Other supplies"), ("conversion_share", "Lost in the supplies", "%"), ("measured", "Measured")])
    d.table(["Load, watts", "Playing", "Flat out"], [(x["load"], num(x["normal"], 2), num(x["flat_out"], 2)) for x in po["budget"]]
            + [("**From the battery, with what the supplies lose**", f"**{pw['normal_watts']:.1f}**", f"**{pw['flat_out_watts']:.1f}**"), ("**Hours**", f"**{pw['normal_hours']:.1f}**", f"**{pw['flat_out_hours']:.1f}**")])
    fi = s["firmware"]
    section(d, fi, "Firmware", [("split", "Who does what"), ("clock", "Clock"), ("saving", "Saving"), ("updates", "Updates"), ("rescue", "Rescue"), ("radio", "Radio")], more=[("Room in memory", upper(fi["room"]["memory"])), ("Room in storage", upper(fi["room"]["storage"]))])
    d.table(["From key to sound", "ms"], [(x["step"], num(x["milliseconds"])) for x in fi["latency"]] + [("**All of it**", f"**{fw['latency_ms']:.1f}**")])

    # ---- proof
    sa = s["safety"]
    section(d, sa, "Safety and rules", [("checked_by", "Checked by")], more=[("Last checked", sa["checked_at"][:10])])
    d.ul(sa["rules"])
    d.table(["Where", "What it must pass"], [(x["where"], x["what"]) for x in s["compliance"]])
    d.h(2, "Hard problems and tests")
    d.p("Each is something in the metal and plastic that no page, sum or drawing can settle. It has to be built and touched.")
    d.table(["", "Problem", "Solved already", "Left", "Settled by"], [(x["id"], f"**{x['title']}.** {x['problem']}", x["solved"], x["left"], x["test"]) for x in s["hard_problems"]], "small", (6, 33, 27, 26, 8))
    d.table(["", "Test", "How", "Passes when", "Before"], [(x["id"], x["what"], upper(x["how"]), upper(x["pass"]), upper(x["before"])) for x in s["tests"]], "small")
    d.h(3, "Strength, on the computer")
    d.p(f"Each part must take at least {num(s['strength']['at_least'])} times its load. These are estimates on the 3D model. No real part has been tested.")
    d.table(["", "Part", "Takes, times the load", "Bends, mm"], [(f"{x['title']}. {x['what']}", x["part"].replace("_", " ").capitalize(), num(x["times_the_load"]), num(x["bends_mm"])) for x in s["strength"]["tests"]])
    d.p(s["strength"]["note"])
    m = s["model"]
    section(d, m, "The 3D model", [("what", "What"), ("bodies", "Bodies"), ("only_light_or_print", "Of them, only light or print"), ("not_drawn", "Not drawn"), ("guessed", "Guessed")])

    # ---- money
    co = s["cost"]
    d.h(2, "What it costs")
    d.titles[id(co)] = "What it costs"
    d.p(f"{d.who(co['decisions'])}. Prices read on {co['read_on']}, in {co['currency']}.", "status")
    d.table(["One instrument, dollars (Claude's sums)", "Run of 1,000", "Run of 10,000"], [(g, num(v[0], 2), num(v[1], 2)) for g, v in c["groups"].items() if g not in I.MAKING] + [
        ("**Parts**", f"**{num(c['parts'][0], 2)}**", f"**{num(c['parts'][1], 2)}**"), (f"Lost in building and testing, {co['scrap_share']:.0%}", num(c["scrap"][0], 2), num(c["scrap"][1], 2)),
        ("Building, testing, box", num(c["making"][0], 2), num(c["making"][1], 2)), (f"Duty into the United States, {co['duty_share']:.1%}", num(c["duty"][0], 2), num(c["duty"][1], 2)), ("Sea freight", num(c["freight"][0], 2), num(c["freight"][1], 2)),
        ("**Landed in the United States**", f"**{num(c['landed'][0], 2)}**", f"**{num(c['landed'][1], 2)}**")])
    share = [x / y for x, y in zip(c["read"], c["parts"])]
    d.p(f"Of the parts' cost, {share[0]:.0%} at 1,000 and {share[1]:.0%} at 10,000 rests on prices read on a shop's page. The rest is Claude's estimate, with no quote behind it. A price counts as read when it is {co['what_read_means']}. Quotes for {co['quotes_wanted']} would move the total most.")
    d.p(f"**Watch:** {co['memory_warning']}. **Not counted:** {co['not_costed']}.")
    d.h(3, "Paid once")
    d.table(["", "Dollars", "Basis"], [(x["what"], f"{x['range'][0]:,} to {x['range'][1]:,}", x["basis"]) for x in s["paid_once"]] + [("**All of it**", f"**{c['once'][0]:,} to {c['once'][1]:,}**", "(Claude's sums)")], widths=(45, 21, 34))
    pr = co["price"]
    d.h(3, "Price, and what is kept")
    d.titles[id(pr)] = "Price, and what is kept"
    d.p(d.who(pr["decisions"]), "status")
    kept = [[x / c["price"] for x in r] for r in c["kept"]]
    d.table(["", "Run of 1,000", "Run of 10,000"], [
        (f"Sold at {usd(pr['dollars'], False)}, {pr['sold']}", usd(pr["dollars"], False), usd(pr["dollars"], False)), ("Landed", usd(c["landed"][0], False), usd(c["landed"][1], False)),
        ("Its share of what is paid once", *(f"{usd(c['once'][0] / n, False)} to {usd(c['once'][1] / n, False)}" for n in I.RUNS)),
        ("**Kept from each sale**", *(f"**{usd(c['kept'][i][0], False)} to {usd(c['kept'][i][1], False)}, {kept[i][0]:.0%} to {kept[i][1]:.0%}**" for i in (0, 1))),
        (f"For comparison: {num(co['retail_multiple'])} times landed, a makers' rule of thumb", usd(c["rule"][0], False), usd(c["rule"][1], False))])
    section(d, s["campaign"], "Plan", [("order", "Order")], level=3)

    d.h(2, "Parts")
    d.titles[id(s["parts"])] = "Parts"
    d.p(f"All {len(s['parts'])} lines. The same list for a spreadsheet is `spec/parts.csv`. Each price is for one, in dollars, in a run of 1,000 and of 10,000. \"Read\" is a price read on the shop's page, and \"estimate\" is Claude's. The numbers in the picture are those of the list.")
    d.img("../model/apart.png", "The 3D model pulled apart, each piece with its number and name in the parts list")
    for g in c["groups"]:
        d.h(3, g)
        d.table(["", "Part", "What exactly", "No.", "At 1,000", "At 10,000", "Price", "If it runs out"], [
            (p["id"], p["part"], sentences(", ".join(y for y in (p.get("maker"), p.get("shop")) if y), p.get("made_of", "").replace("; ", ". "), p.get("made"), p.get("does")), num(p["number"]), money(p["each"][0]), money(p["each"][1]),
             p["basis"] if p["basis"].startswith(p["price"]) else f"{p['price']}: {p['basis']}", p.get("second", "")) for p in s["parts"] if p["group"] == g], "small", (6, 17, 24, 4, 6, 6, 21, 16))
    return d


def the_record(s, titles):
    """spec/RECORD.md: who decided what, why, what was turned down, the owner's words and the sources."""
    d = Doc({x["id"]: x["status"] for x in s["decisions"]}, titles)
    by = lambda st: [x for x in s["decisions"] if x["status"] == st]

    def where(x):
        """The headings a decision stands under, as the specification has them."""
        out = []
        for path in x["where"]:
            t = s
            for k in path.split("."):
                t = t[k]
            out.append(d.titles[id(t)])
        return ". ".join(out)

    d.h(1, "The record")
    d.p(f"Revision {s['revision']}, {s['updated']}. Made from `spec/instrument.toml`, so change that file and never this page. The instrument itself is in [`SPEC.md`](SPEC.md). Here is who decided what and why, what was turned down, the owner's own words, and what was read.")
    d.p(s["record"]["rule"])
    d.h(2, "Decisions")
    d.p("The last column names the heading in the specification where each one stands. The proposed ones, with their reasons and costs, are near its top.")
    d.h(3, "The owner's")
    d.table(["", "What", "The owner's words", "Where"], [(x["id"], sentences(x["title"], x.get("note")), f"\"{x['quote']}\"" if x.get("quote") else "", where(x)) for x in by("owner")], "small", (7, 28, 49, 16))
    d.h(3, "Decided by Claude, on the owner's order")
    d.table(["", "What", "Why", "Also weighed", "Where"], [(x["id"], x["title"], sentences(x.get("why"), x.get("note")), " ".join(x.get("considered", [])), where(x)) for x in by("decided")], "small", (7, 19, 31, 28, 15))
    d.h(2, "Turned down, and not coming back")
    d.table(["What", "By", "When", "Why", "Instead"], [(x["what"], x["by"], x["date"], x["why"], x["instead"]) for x in s["turned_down"]], "small wrap", (30, 12, 10, 24, 24))
    d.h(2, "The owner's requirements")
    d.p("In their own words, exactly as dictated. Newer words win over older ones.")
    d.table(["", "When", "Their words", "What it asks for"], [(x["id"], x["date"], f"\"{x['quote']}\"" if x.get("quote") else "", sentences(x["text"], x.get("note"))) for x in s["requirements"]], "small", (6, 9, 45, 40))
    d.h(2, "Sources")
    d.table(["", "What", "Where", "Note"], [(x["id"], x["what"], " , ".join(([x["url"]] if x.get("url") else []) + x.get("also", [])) or "not a page", x.get("note", "")) for x in s["sources"]], "small", (6, 34, 38, 22))
    return d


# Words that a page need not hold: names the tools use, the code of the shapes, and what only the 3D page or the drawings take from the file.
NOT_FOR_PAGES = {"schema", "formulas", "moment", "materials", "shapes", "assembly", "measured", "worked"}
NOT_WORDS = {"id", "key", "sort", "where", "status", "decisions", "sources", "from", "to", "never", "waits_for", "price", "shapes", "page", "follows", "held", "pushed", "asked", "part"}


def left_out(s, *pages):
    """Where the file has words that no page shows."""
    flat = lambda t: re.sub(r"\s+", " ", TIMES.sub(" × ", t.replace("\\|", "|").replace("; ", ". "))).lower().strip(" .")
    text, out = flat(" ".join(pages)), []

    def walk(v, path):
        if isinstance(v, dict):
            for k, x in v.items():
                if k not in NOT_WORDS and not (len(path) == 0 and k in NOT_FOR_PAGES):
                    walk(x, path + [k])
        elif isinstance(v, list):
            for i, x in enumerate(v):
                walk(x, path + [x["id"] if isinstance(x, dict) and "id" in x else str(i)])
        elif isinstance(v, str) and re.search(r"[A-Za-z]{2}", v) and flat(re.sub(r"\[\[?([a-z_.]+)\]?\]", "", v)) not in text:
            out.append(".".join(path) + ": " + v[:80])
    walk(s, [])
    return out


def parts_csv(s):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "group", "part", "number", "maker", "shop", "each_at_1000", "each_at_10000", "line_at_1000", "line_at_10000", "price", "basis", "second_source", "made_of", "how_made", "does"])
    for p in s["parts"]:
        w.writerow([p["id"], p["group"], p["part"], p["number"], p.get("maker", ""), p.get("shop", ""), *p["each"], *(round(p["number"] * e, 4) for e in p["each"]), p["price"], p["basis"], p.get("second", ""), p.get("made_of", ""), p.get("made", ""), p.get("does", "")])
    return out.getvalue()


CSS = """@page { size: A4; margin: 14mm 13mm 15mm; } * { box-sizing: border-box; } body { font: 9.2pt/1.42 Inter, sans-serif; color: #17171b; margin: 0; }
h1 { font: 700 23pt/1.1 'Inter Display', Inter, sans-serif; letter-spacing: -0.4pt; margin: 0 0 6pt; } h2 { font: 700 14.5pt/1.15 'Inter Display', Inter, sans-serif; margin: 20pt 0 5pt; break-after: avoid; border-top: 1.4pt solid #17171b; padding-top: 6pt; }
h3 { font: 700 10.5pt/1.2 Inter, sans-serif; margin: 12pt 0 3pt; break-after: avoid; } p { margin: 4pt 0; } p.status { color: #6b6257; font-size: 8pt; margin-top: 0; break-after: avoid; } p:has(+ table), p:has(+ .picture) { break-after: avoid; }
.picture { display: flex; gap: 4mm; align-items: flex-start; justify-content: center; margin: 8pt 0; break-inside: avoid; } .slice { position: relative; overflow: hidden; border-radius: 4pt; } .slice img { position: absolute; left: 0; width: 100%; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0 9pt; font-size: 8.4pt; } table.short { break-inside: avoid; } th { text-align: left; font-weight: 700; border-bottom: 0.8pt solid #17171b; } td, th { padding: 2.4pt 7pt 2.4pt 0; vertical-align: top; } td { border-bottom: 0.3pt solid #d8d3ca; } tr { break-inside: avoid; }
table.facts td:first-child { width: 29%; font-weight: 600; } table.facts thead { display: none; } table.small { font-size: 7.2pt; line-height: 1.34; } table.small td:first-child { white-space: nowrap; } code { font: 0.94em ui-monospace, 'DejaVu Sans Mono', monospace; } .id { white-space: nowrap; }
table.fixed { table-layout: fixed; } table.wrap td:first-child { white-space: normal; }
a { color: #17171b; text-decoration-color: #b9b2a6; overflow-wrap: anywhere; } ul { margin: 4pt 0; padding-left: 13pt; }"""


def page(d, s):
    body = d.html().replace('src="../', f'src="file://{ROOT}/')
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The instrument, specification, revision {s["revision"]}</title><style>{CSS}</style></head><body>{body}</body></html>'


def outputs(s):
    """What each page holds, and the page that is printed."""
    titles = {}
    spec, record = the_spec(s, titles), the_record(s, titles)
    for d in (spec, record):
        d.name_sections(s)
    files = {ROOT / "spec" / "SPEC.md": spec.md(), ROOT / "spec" / "RECORD.md": record.md(), ROOT / "spec" / "parts.csv": parts_csv(s)}
    lost = left_out(s, spec.md(), record.md())
    if lost:
        raise SystemExit("tools/render.py: these words of the spec are on no page:\n  " + "\n  ".join(lost))
    return files, page(spec, s)


if __name__ == "__main__":
    files, sheet = outputs(I.load())
    for path, text in files.items():
        path.write_text(text, encoding="utf-8")
        print("made", path.relative_to(ROOT))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(sheet, encoding="utf-8")
