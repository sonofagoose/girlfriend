"""Renders the spec for reading: spec/SPEC.md, spec/parts.csv, and the page that tools/pdf.js prints as spec/spec.pdf.

Every line comes from spec/instrument.toml. If a section of the spec gains a key that this script does not know, it stops, so
nothing in the spec can be left out of the sheet. Usage: python3 tools/render.py [folder for the PDF's page]"""
import csv
import html
import io
import re
import sys
from pathlib import Path

import instrument as I

ROOT = I.ROOT
STATUS = {"owner": "The owner's", "decided": "Decided", "proposed": "Proposed"}


def num(x, places=None):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, float):
        t = f"{x:,.{places}f}" if places is not None else f"{x:,.4f}".rstrip("0").rstrip(".")
        return t
    return f"{x:,}" if isinstance(x, int) else str(x)


def usd(x, cents=True):
    return f"${x:,.2f}" if cents else f"${x:,.0f}"


def show(v, unit=""):
    if isinstance(v, list):
        if v and all(isinstance(x, (int, float)) for x in v):
            v = (" × " if unit == "mm" and len(v) <= 3 else ", ").join(num(x) for x in v)
            unit = unit.replace("each ", "")
        else:
            v = "; ".join(str(x) for x in v)
    else:
        v = num(v)
    return f"{v} {unit}".strip() if v != "" else "none"


TIMES = re.compile(r"(?<=\d) x (?=\d)")


class Doc:
    """A page as a list of blocks, written out as Markdown and as HTML."""

    def __init__(self):
        self.blocks = []

    def h(self, level, text):
        self.blocks.append(("h", level, TIMES.sub(" × ", text)))

    def p(self, text, kind=""):
        self.blocks.append(("p", TIMES.sub(" × ", text), kind))

    def ul(self, items):
        self.blocks.append(("ul", [TIMES.sub(" × ", x) for x in items]))

    def table(self, head, rows, kind=""):
        rows = [[TIMES.sub(" × ", str(c)) for c in r] for r in rows]
        assert all(len(r) == len(head) for r in rows), (head, rows[0] if rows else "")
        self.blocks.append(("t", head, rows, kind))

    def img(self, path, alt):
        self.blocks.append(("i", path, alt))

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
                out.append(f'<table class="{b[3]}"><thead><tr>' + "".join(f"<th>{inline(x)}</th>" for x in b[1]) + "</tr></thead><tbody>"
                           + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table>")
            elif b[0] == "i":
                out.append(f'<img src="{b[1]}" alt="{html.escape(b[2])}">')
        return "\n".join(out)


def section(d, sec, title, known, level=2, tables=(), note=True):
    """A heading, who decided it, and a line for every key of the section. A key nobody named here stops the render."""
    d.h(level, title)
    ids = sec.get("decisions") or ([sec["decision"]] if "decision" in sec else [])
    if "status" in sec:
        d.p(f"{STATUS[sec['status']]}{': ' + ', '.join(ids) if ids else ''}", "status")
    rows, seen = [], {"status", "decisions", "decision", *tables}
    for key, label, *unit in known:
        seen.add(key)
        if key in sec:
            rows.append((label, show(sec[key], *unit)))
    left = [k for k in sec if k not in seen and not isinstance(sec[k], dict) and not (isinstance(sec[k], list) and sec[k] and isinstance(sec[k][0], dict))]
    if left:
        raise SystemExit(f"tools/render.py does not know these keys of '{title}': {left}")
    if rows:
        d.table(["", ""], rows, "facts")


def build(s):
    d, c, pw, fw = Doc(), I.costs(s), I.power(s), I.firmware(s)
    b, f, k, sc, t = s["body"], s["face"], s["keys"], s["screen"], s["tracks"]
    el, orchid = s["electronics"], next(r for r in s["rivals"] if r["name"] == "Orchid")
    by = lambda st: [x for x in s["decisions"] if x["status"] == st]
    where = lambda x: ", ".join(f"`{w}`" for w in x["where"])

    d.h(1, "The instrument: specification")
    d.p(f"Revision {s['revision']}, {s['updated']}. {'Called ' + s['name'] + '.' if s['name'] else 'It has no name yet (Q-13).'} "
        "Rendered from `spec/instrument.toml`, the only place the design is kept. Do not edit this page.")
    d.p(s["summary"])
    d.p(f"**Where the production power is.** {s['production_power']}")
    d.table(["Mark", "What it means", "How many"], [(STATUS[x], s["statuses"][x], len(by(x))) for x in ("owner", "decided", "proposed")])
    d.p("\"(Claude's sums)\" marks arithmetic, and \"(Claude's estimate)\" a guess with no price or measurement behind it. Sizes in millimetres, weights in grams, money in US dollars.")

    d.h(2, "At a glance")
    foot = b["width"] * b["depth"] / (orchid["size"][0] * orchid["size"][1])
    lights = el["lights"]
    d.table(["", ""], [
        ("Size", f"{num(b['width'])} × {num(b['depth'])} × {num(b['height'])} mm, {foot:.0%} of the Orchid's footprint"),
        ("Weight", f"{b['weight']:,} g; the Orchid is {orchid['weight']:,} g"),
        ("Keys", f"{k['count']} full-travel keys in two rows, {f['front_row']['notes']} and {f['back_row']['notes']}, {k['row_pitch']} mm long, with speed, release and pressure"),
        ("Controls", f"{s['knobs']['count']} knobs, one wheel, eight chord keys. No other button, fader or touch"),
        ("Tracks", f"{t['count']}, each holding anything, with {t['clips']['each_track']} clips; {t['sections']['count']} sections; any metre"),
        ("Sound", "Sonido, on every track: synth engine or sampler"),
        ("Screen", f"{sc['panel'].split(':')[1].strip()}"),
        ("In and out", "microphone with 48 V, guitar or line, pedal, left, right, headphones, MIDI in and out, USB-C, two small speakers"),
        ("Processors", f"{el['main']['chip'].split(',')[0]} with {el['main']['memory'].split(',')[0]} and {el['main']['storage']}; {el['second']['chip'].split(',')[0]}"),
        ("Key to sound", f"{fw['latency_ms']:.1f} ms (Claude's sums)"),
        ("Battery", f"{s['power']['watt_hours']} Wh, about {pw['normal_hours']:.1f} hours of playing, {pw['flat_out_hours']:.1f} flat out (Claude's sums)"),
        ("Cost, landed in the United States", f"{usd(c['landed'][0], False)} each from a run of 1,000; {usd(c['landed'][1], False)} from 10,000 (Claude's sums)"),
        ("Price", f"{usd(c['price'], False)}, sold direct (proposed, D-101)"),
    ], "facts")
    d.img("../drawings/face.png", "The face from above, to scale")

    d.h(2, "Waiting for the owner's yes")
    d.p("How it plays and looks, where the owner has not decided yet. The drawings and the 3D model show these as proposed.")
    d.table(["", "What", "Why", "What it costs to make", "Also weighed"], [(x["id"], x["title"], x.get("why", "") + (" " + x["note"] if x.get("note") else ""), x["costs"], " ".join(x.get("considered", []))) for x in by("proposed")], "small")

    d.h(2, "How it compares")
    me = dict(name="**This**", dollars=c["price"], size=[b["width"], b["depth"], b["height"]], weight=b["weight"], battery=f"about {pw['normal_hours']:.1f} hours",
              tracks=str(t["count"]), played_on=f"{k['count']} keys, 8 chord keys", microphone_48v="one", guitar="yes", sections=f"{t['sections']['count']}, copied live", metre="any, shown in light", sources=[])
    d.table(["", "Price", "Size, mm", "Weight, g", "Battery", "Tracks", "Played on", "48 V microphone", "Guitar", "Sections", "Metre", "Source"],
            [(r["name"], usd(r["dollars"], False) if r.get("dollars") else "not read", show(r["size"], "mm")[:-3] if r.get("size") else "not read", num(r["weight"]) if r.get("weight") else "not read",
              r["battery"], r["tracks"], r["played_on"], r["microphone_48v"], r["guitar"], r["sections"], r["metre"], ", ".join(r["sources"])) for r in [me] + s["rivals"]], "small")

    # ---- the thing itself
    section(d, b, "The body", [
        ("width", "Width, over the ends", "mm"), ("depth", "Depth", "mm"), ("height", "Height, table to the top of the ends", "mm"), ("sockets_stand_out", "Sockets stand out behind", "mm"),
        ("weight", "Weight", "g"), ("metal_width", "Metal, width", "mm"), ("metal_depth", "Metal, depth", "mm"), ("end_thickness", "Each end", "mm thick"), ("floor", "Floor", "mm"), ("back_wall", "Back wall", "mm"),
        ("front_lip_height", "Front lip", "mm high"), ("hood_slope_degrees", "Hood lies back", "degrees"), ("hood_front_edge", "Hood's front edge: from the front of the metal, and up from its underside", "each mm"), ("feet", "Feet", "mm"),
        ("material", "Metal"), ("closing", "How it closes"), ("heat", "Heat")])
    d.img("../drawings/sides.png", "The back and the right-hand side, to scale")

    section(d, f, "The face", [("rule", "The rule")])
    d.p("x is measured from the middle, y from the front of the metal.")
    row = lambda r: ", ".join(num(x) for x in r)
    fr, br, w, e8, kn, scr, st = f["front_row"], f["back_row"], f["wheel"], f["eight"], f["knobs"], f["screen"], f["strip"]
    d.table(["What", "x", "y"], [
        (f"Front row, {fr['notes']}: white keys", row(fr["naturals_x"]), f"caps {row(fr['cap_y'])}; switches {fr['switch_y']}"), ("Front row: sharps", row(fr["sharps_x"]), "switches 22.5 further back"),
        (f"Back row, {br['notes']}: white keys", row(br["naturals_x"]), f"caps {row(br['cap_y'])}; switches {br['switch_y']}"), ("Back row: sharps", row(br["sharps_x"]), "switches 22.5 further back"),
        (f"Wheel, {w['diameter']} mm across", num(w["centre"][0]), num(w["centre"][1])), (f"Its deck, {show(w['deck'], 'mm')}, printed {' and '.join(w['printed'])}", num(w["centre"][0]), num(w["centre"][1])),
        (f"The eight, near row: {', '.join(e8['near_row'])}", row(e8["columns_x"]), num(e8["rows_y"][0])), (f"The eight, far row: {', '.join(e8['far_row'])}", row(e8["columns_x"]), num(e8["rows_y"][1])),
        (f"Each of the eight, {show(e8['cap'], 'mm')}; marked on the front lip: {', '.join(e8['printed_on_the_lip'])}", "", ""),
        (f"Knobs 1 to 8, {kn['diameter']} mm across", row(kn["x"]), f"{num(kn['up_the_slope'])} up the hood"), (f"Screen's window, {show(scr['window'], 'mm')}", num(scr["centre_x"]), f"{num(scr['up_the_slope'])} up the hood"),
        (f"Strip, {st['lights']} lights in one even row", f"{num(st['first_x'])} to {num(st['last_x'])}", f"{num(st['up_the_slope'])} up the hood")], "small")
    d.table(["Height above the metal's underside, keys up", "mm"], [(x.replace("_", " ").capitalize(), num(v)) for x, v in f["heights"].items()])

    section(d, k, "The keys", [
        ("count", "How many"), ("rows", "Rows"), ("row_pitch", "Key length, front to back", "mm"), ("white_pitch", "White keys, centre to centre", "mm"), ("white_front_width", "White key's front", "mm wide"),
        ("sharp", "Sharp", "mm"), ("sharp_above_naturals", "Sharps stand above the white keys by", "mm"), ("step_between_rows", "The back row stands higher by", "mm"), ("travel", "Travel", "mm"), ("force", "Force"),
        ("switch", "Switch"), ("levelling", "What keeps a key level"), ("plate", "Plate"), ("under_the_front_row", "Under the front row"), ("reading", "How it is read"), ("colour", "Colour")])
    section(d, s["eight"], "The eight", [("what", "What they do"), ("pitch", "Centre to centre", "mm"), ("acts_on", "Acts on"), ("one_finger", "One finger")], tables=("seams",))
    d.table(["Pressed together", "Gives"], [(x["keys"], x["gives"]) for x in s["eight"]["seams"]])
    section(d, s["knobs"], "The knobs", [("count", "How many"), ("turned", "What it is"), ("read_by", "How it is read"), ("ring", "Its ring"), ("lights_each", "Lights in each")])
    section(d, s["wheel"], "The wheel", [("what", "What it is"), ("read_by", "How it is read"), ("ticks", "Ticks"), ("lights", "Lights")])
    section(d, s["strip"], "The strip", [("lights", "Lights"), ("what", "What it shows"), ("now", "Now"), ("red", "Red"), ("if_the_metre_changes", "If the metre changes")], tables=("metres",))
    d.table(["Metre", "The strip shows"], [(x["metre"], x["shows"]) for x in s["strip"]["metres"]])
    section(d, sc, "The screen", [("panel", "Panel"), ("picture_size", "Picture", "mm"), ("pixel", "Pixel", "mm"), ("glass", "Glass", "mm"), ("place", "Where"), ("picture", "The picture"), ("only_shows", "Only shows")])
    section(d, sc["middle"], "The middle of the screen", [("at_rest", "At rest"), ("while_something_is_held", "While something is held"), ("naming", "Naming a chord")], level=3)
    lay = sc["layout"]
    section(d, lay, "The picture's sizes", [("cells_per_side", "Keys on each side"), ("order", "Clockwise from the top left"), ("band_top", "Outer and inner ring, top and bottom", "each mm"), ("side_ratio", "At the sides, thicker by"), ("line", "Line between two keys", "mm"),
                                            ("pad", "Room round a name", "mm"), ("minor_m", "The m of a minor, against its letter"), ("staff_space", "Between two lines of the staff", "mm")], level=3)
    d.table(["Lettering, mm", ""], [(x.replace("_", " ").capitalize(), num(v)) for x, v in lay["fonts"].items()])
    d.table(["Colour on the screen", ""], [(x.replace("_", " ").capitalize(), f"`{v}`") for x, v in lay["colours"].items()] + [(f"The chord {x} of the key", f"`{v}`") for x, v in lay["function_colours"].items()])
    d.img("../drawings/screen.png", "The screen at rest and while things are held")
    cols = s["colours"]
    hexes = {x: v for x, v in cols.items() if isinstance(v, str) and v.startswith("#")}
    section(d, cols, "What the lights mean", [("rule", "The rule"), ("in_the_key", "Keys"), ("a_ring_playing", "A ring while its loop plays"), ("a_ring_muted", "A ring that is muted"), ("a_ring_waiting", "A ring that waits"),
                                             ("the_sound_in_your_hands", "The sound in your hands"), ("never_colour_alone", "Never colour alone")], tables=tuple(hexes))
    d.table(["Colour", ""], [(x.capitalize(), f"`{v}`") for x, v in hexes.items()])

    # ---- how it plays
    pl = s["play"]
    section(d, pl, "How it plays", [("rule", "The rule"), ("click_or_hold", "Click or hold")])
    d.img("../drawings/how-it-plays.png", "Both hands on the face, and what each thing does")
    d.h(3, "Chords and notes")
    d.table(["Do this", "It gives", "", ""], [(x["do"], x["gives"], STATUS[x["status"]], x["decision"]) for x in pl["chords"]])
    d.h(3, "The controls")
    d.table(["", "Turn", "Push in and turn", "Click", "Hold", ""], [(f"**{x['control']}**", x["turn"], x["push_and_turn"], x["click"], x["hold"] + (f". Double click: {x['double_click']}" if x.get("double_click") else ""), f"{STATUS[x['status']]}, {x['decision']}") for x in pl["controls"]], "small")
    section(d, t, "Tracks, clips and sections", [("count", "Tracks"), ("what", "What a track is"), ("default_bars", "A loop starts from", "bars")])
    d.img("../drawings/sections-and-metres.png", "Clips under a knob, sections under the wheel, and the strip in five metres")
    section(d, t["clips"], "Clips", [("each_track", "Each track"), ("reach", "How to reach them"), ("lit", "A lit key"), ("dark", "A dark key"), ("bright_again", "The bright key again"), ("on_the_screen", "On the screen")], level=3)
    section(d, t["clips_length"], "A new clip's length", [("length_of_a_new_clip", "How it is set")], level=3)
    section(d, t["sections"], "Sections", [("count", "How many"), ("reach", "How to reach them"), ("lit", "A lit key"), ("dark", "A dark key"), ("made_by", "Made by"), ("on_a_change", "On a change"), ("remembers", "Remembers"), ("on_the_screen", "On the screen")], level=3)
    section(d, t["sections_push"], "What is not a stop", [("never_a_stop", "The rule")], level=3)
    section(d, t["keeping"], "Keeping what was played", [("click", "A click"), ("shown_first", "Shown first"), ("on_a_sounding_clip", "On a clip that sounds"), ("on_a_muted_clip", "On a clip that is muted"), ("timing", "When"), ("no_guessing", "No guessing")], level=3)
    section(d, t["more"], "What else a loop can do", [("new_chords", "New chords"), ("sampler", "Sampler"), ("a_muted_loop", "A muted loop"), ("finish", "Finishing a song"), ("kept", "What is kept"), ("tempo_change", "A new tempo"), ("on_waking", "On waking"), ("in_a_minor_key", "In a minor key")], level=3)
    section(d, s["sound"], "Sound", [("engine", "The engine"), ("patches", "Patches"), ("one_patch", "One patch"), ("seven_names", "What the other seven knobs shape"), ("gain", "Gain"), ("no_menus", "No menus")])

    # ---- the works
    section(d, el, "The electronics", [("what", "What"), ("made_from", "Made from")])
    d.img("../drawings/system.png", "Every chip and board, and what passes between them")
    section(d, el["main"], "Main processor", [("chip", "Chip"), ("memory", "Memory"), ("storage", "Storage"), ("runs", "Runs"), ("why", "Why this one"), ("gate", "Proved by"), ("if_the_gate_fails", "If it fails")], level=3)
    sec = el["second"]
    section(d, sec, "Second processor", [("chip", "Chip"), ("runs", "Runs"), ("lights_after_the_power_key", "After the power key"), ("pins_there", "Pins it has")], level=3, tables=("pins",))
    d.table(["Pins used for", "How many"], [(x["use"], x["number"]) for x in sec["pins"]] + [("**Used**", f"**{sum(x['number'] for x in sec['pins'])}**")])
    d.h(3, "Boards")
    d.table(["", "Size, mm", "Layers", "Where", "Carries"], [(x["name"], show(x["size"], "mm")[:-3] + (f", with an ear {show(x['ear'], 'mm')[:-3]}" if x.get("ear") else ""), x["layers"], x["place"], x["carries"]) for x in el["boards"]])
    d.h(3, "Cables")
    d.p("One kind everywhere: flat, 20 ways, 0.5 mm apart, straight, at the right-hand end.")
    d.table(["", "Length, mm", "Carries (ways)"], [(x["name"], x["length"], "; ".join(f"{y['what']} {y['ways']}" for y in x["carries"])) for x in el["cables"]])
    section(d, el["sensing"], "Reading the hands", [("under_keys_and_eight", "Sensors under the keys and the eight"), ("under_knobs", "Under the knobs"), ("under_wheel", "Under the wheel"), ("sensor", "Sensor"), ("switches", "Sixteen-way switches"),
                                                   ("fast_channels", "Read on every pass"), ("slow_channels_a_pass", "Knob sensors read on each pass"), ("microseconds_a_reading", "A reading takes", "microseconds"), ("passes_a_second", "Passes a second"), ("groups", "Groups, powered one by one"),
                                                   ("resting", "Resting"), ("levels", "Levels")], level=3)
    section(d, lights, "Lights", [("small_colour", "Small colour lights: rings, rims, wheel, the eight"), ("key_colour", "Brighter colour lights: under the keys"), ("white", "White: the strip"), ("red", "Red: beside each white one"), ("drivers", "Drivers"),
                                  ("places_a_driver", "Lights a driver can hold"), ("dimming", "Dimming"), ("daylight", "Daylight")], level=3)
    section(d, s["sound_path"], "Sound in and out", [("rate", "Rate"), ("microphone", "Microphone"), ("guitar_or_line", "Guitar or line"), ("outputs", "Outputs"), ("headphones", "Headphones"), ("speakers", "Speakers"), ("own_microphone", "A microphone of its own")])
    d.h(3, "The back, from the left as seen from the front")
    d.table(["Label", "x, mm", "Socket", "Does"], [(x["label"], x["x"], x["socket"], x["does"]) for x in s["back_panel"]])
    po = s["power"]
    section(d, po, "Power", [("battery", "Battery"), ("watt_hours", "Energy", "Wh"), ("usable_share", "Share that can be used"), ("place", "Where it sits"), ("power_chip", "Power chip"), ("charging", "Charging"), ("sleep", "Sleep"), ("heat_rule", "Heat"),
                             ("other_supplies", "Other supplies"), ("conversion_share", "Lost in the supplies")])
    d.table(["Load, watts", "Playing", "Flat out"], [(x["load"], num(x["normal"], 2), num(x["flat_out"], 2)) for x in po["budget"]]
            + [("**From the battery, with what the supplies lose**", f"**{pw['normal_watts']:.1f}**", f"**{pw['flat_out_watts']:.1f}**"), ("**Hours**", f"**{pw['normal_hours']:.1f}**", f"**{pw['flat_out_hours']:.1f}**")])
    d.p(po["derived"]["note"])
    fi = s["firmware"]
    section(d, fi, "Firmware", [("split", "Who does what"), ("clock", "Clock"), ("saving", "Saving"), ("updates", "Updates"), ("rescue", "Rescue"), ("no_radio", "No radio in it")])
    d.table(["From key to sound", "ms"], [(x["step"], num(x["milliseconds"])) for x in fi["latency"]] + [("**All of it**", f"**{fw['latency_ms']:.1f}**")])
    d.ul([f"Memory: {fi['derived']['memory']}.", f"Storage: {fi['derived']['storage']}."])

    # ---- proof
    sa = s["safety"]
    d.h(2, "Safety and rules")
    d.p(f"{STATUS[sa['status']]}: {', '.join(sa['decisions'])}", "status")
    d.p(f"**Checked by:** {sa['checked_by']}")
    d.ul(sa["rules"])
    d.table(["Where", "What it must pass"], [(x["where"], x["what"]) for x in s["compliance"]])
    d.h(2, "Hard problems and tests")
    d.table(["", "Problem", "Settled by"], [(x["id"], f"**{x['title']}.** {x['problem']}", x["test"]) for x in s["hard_problems"]])
    d.table(["", "Test", "How", "Passes when", "Before"], [(x["id"], x["what"], x["how"], x["pass"], x["before"]) for x in s["tests"]], "small")
    d.h(3, "Strength, on the computer")
    d.p(f"Each part must take at least {num(s['strength']['pass_mark'])} times its load. Estimates on the 3D model, not tests of a real part.")
    d.table(["", "Part", "Takes, times the load", "Bends, mm"], [(x["name"], x["part"], num(x["times_the_load"]), num(x["bends_mm"])) for x in s["strength"]["runs"]])
    d.p(s["strength"]["note"])
    m = s["model"]
    section(d, m, "The 3D model", [("what", "What"), ("bodies", "Bodies"), ("not_drawn", "Not drawn"), ("guessed", "Guessed")])

    # ---- money
    co = s["cost"]
    d.h(2, "What it costs")
    d.p(f"{STATUS[co['status']]}: {', '.join(co['decisions'])}. Prices read on {co['read_on']}.", "status")
    d.table(["One instrument, dollars (Claude's sums)", "Run of 1,000", "Run of 10,000"], [(g, num(v[0], 2), num(v[1], 2)) for g, v in c["groups"].items() if g not in I.MAKING] + [
        ("**Parts**", f"**{num(c['parts'][0], 2)}**", f"**{num(c['parts'][1], 2)}**"), (f"Lost in building and testing, {co['scrap_share']:.0%}", num(c["scrap"][0], 2), num(c["scrap"][1], 2)),
        ("Building, testing, box", num(c["making"][0], 2), num(c["making"][1], 2)), (f"Duty into the United States, {co['duty_share']:.1%}", num(c["duty"][0], 2), num(c["duty"][1], 2)), ("Sea freight", num(c["freight"][0], 2), num(c["freight"][1], 2)),
        ("**Landed in the United States**", f"**{num(c['landed'][0], 2)}**", f"**{num(c['landed'][1], 2)}**")])
    share = [x / y for x, y in zip(c["read"], c["parts"])]
    d.p(f"Of the parts' cost, {share[0]:.0%} at 1,000 and {share[1]:.0%} at 10,000 rests on prices read on a shop's page. The rest is Claude's estimate, with no quote behind it. A price counts as read when it is {co['what_read_means'][2:]}. {co['what_estimate_means']}.")
    d.p(f"**Watch:** {co['memory_warning']}. **Not counted:** {co['not_costed']}.")
    d.h(3, "Paid once")
    d.table(["", "Dollars", "Basis"], [(x["what"], f"{x['range'][0]:,} to {x['range'][1]:,}", x["basis"]) for x in s["paid_once"]] + [("**All of it**", f"**{c['once'][0]:,} to {c['once'][1]:,}**", "(Claude's sums)")])
    d.h(3, "Price, and what is kept")
    pr = co["price"]
    d.p(f"{STATUS[pr['status']]}: {', '.join(pr['decisions'])}", "status")
    kept = [[x / c["price"] for x in r] for r in c["kept"]]
    d.table(["", "Run of 1,000", "Run of 10,000"], [
        (f"Sold at {usd(pr['dollars'], False)}, {pr['sold']}", usd(pr["dollars"], False), usd(pr["dollars"], False)), ("Landed", usd(c["landed"][0], False), usd(c["landed"][1], False)),
        ("Its share of what is paid once", *(f"{usd(c['once'][0] / n, False)} to {usd(c['once'][1] / n, False)}" for n in I.RUNS)),
        ("**Kept from each sale**", *(f"**{usd(c['kept'][i][0], False)} to {usd(c['kept'][i][1], False)}, {kept[i][0]:.0%} to {kept[i][1]:.0%}**" for i in (0, 1))),
        (f"For comparison: {num(co['retail_multiple'])} times landed, {co['rule_from'] if 'rule_from' in co else 'the usual rule'}", usd(c["rule"][0], False), usd(c["rule"][1], False))])
    known = {"status", "decisions", "currency", "read_on", "what_read_means", "what_estimate_means", "scrap_share", "duty_share", "retail_multiple", "not_costed", "memory_warning", "price"}
    if set(co) - known:
        raise SystemExit(f"tools/render.py does not know these keys of [cost]: {set(co) - known}")

    d.h(2, "Parts")
    d.p(f"All {len(s['parts'])} lines. The same list for a spreadsheet is `spec/parts.csv`. \"Read\" is a price read on the shop's page; \"estimate\" is Claude's.")
    for g in c["groups"]:
        d.h(3, g)
        d.table(["", "Part", "What exactly", "No.", "Each, at 1,000", "at 10,000", "Price", "If it runs out"], [
            (p["id"], p["part"], ". ".join(x for x in ("; ".join(y for y in (p.get("maker"), p.get("shop")) if y), p.get("made_of", ""), p.get("made", ""), p.get("does", "")) if x), num(p["number"]), num(p["each"][0], 4 if p["each"][0] < 0.1 else 2), num(p["each"][1], 4 if p["each"][1] < 0.1 else 2),
             f"{p['price']}: {p['basis']}", p.get("second", "")) for p in s["parts"] if p["group"] == g], "small parts")

    # ---- the record
    d.h(2, "Decisions")
    d.p("What each one says is in the section it names. Here is who decided it, why, and what else was weighed. The proposed ones are near the top of this page.")
    d.h(3, "The owner's")
    d.table(["", "What", "The owner's words", "Where"], [(x["id"], x["title"] + (f". {x['note']}" if x.get("note") else ""), f"\"{x['quote']}\"" if x.get("quote") else "", where(x)) for x in by("owner")], "small")
    d.h(3, "Decided by Claude, on the owner's order")
    d.table(["", "What", "Why", "Also weighed", "Where"], [(x["id"], x["title"], x.get("why", "") + (" " + x["note"] if x.get("note") else ""), " ".join(x.get("considered", [])), where(x)) for x in by("decided")], "small")
    d.h(3, "Turned down, and not coming back")
    d.table(["What", "By", "When", "Why", "Instead"], [(x["what"], x["by"], x["date"], x["why"], x["instead"]) for x in s["turned_down"]], "small")
    d.h(2, "Open questions")
    d.table(["", "Question", "It decides"], [(x["id"], x["question"], x["decides"]) for x in s["questions"]])
    d.h(2, "Plan")
    ca = s["campaign"]
    d.p(f"{STATUS[ca['status']]}: {', '.join(ca['decisions'])}. {ca['order'][0].upper() + ca['order'][1:]}.")
    d.h(2, "The owner's requirements")
    d.p("In their own words, exactly as dictated. Newer words win over older ones.")
    d.table(["", "When", "Their words", "What it asks for"], [(x["id"], x["date"], f"\"{x['quote']}\"" if x.get("quote") else "", x["text"] + (f" {x['note']}" if x.get("note") else "")) for x in s["requirements"]], "small")
    d.h(2, "Sources")
    d.table(["", "What", "Where", "Note"], [(x["id"], x["what"], " ; ".join(([x["url"]] if x.get("url") else []) + x.get("also", [])) or "not a page", x.get("note", "")) for x in s["sources"]], "small")
    top = {"schema", "revision", "updated", "name", "summary", "production_power", "statuses", "body", "face", "keys", "eight", "knobs", "wheel", "strip", "screen", "colours", "play", "tracks", "sound", "electronics", "sound_path", "back_panel",
           "power", "firmware", "safety", "compliance", "hard_problems", "tests", "strength", "model", "campaign", "rivals", "cost", "parts", "paid_once", "requirements", "decisions", "turned_down", "questions", "sources"}
    if set(s) - top:
        raise SystemExit(f"tools/render.py does not know these sections of the spec: {set(s) - top}")
    return d


def parts_csv(s):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "group", "part", "number", "maker", "shop", "each_at_1000", "each_at_10000", "line_at_1000", "line_at_10000", "price", "basis", "second_source", "made_of", "how_made", "does"])
    for p in s["parts"]:
        w.writerow([p["id"], p["group"], p["part"], p["number"], p.get("maker", ""), p.get("shop", ""), *p["each"], *(round(p["number"] * e, 4) for e in p["each"]), p["price"], p["basis"], p.get("second", ""), p.get("made_of", ""), p.get("made", ""), p.get("does", "")])
    return out.getvalue()


CSS = """@page { size: A4; margin: 14mm 13mm 15mm; } * { box-sizing: border-box; } body { font: 9.2pt/1.42 Inter, sans-serif; color: #17171b; margin: 0; }
h1 { font: 700 23pt/1.1 'Inter Display', Inter, sans-serif; letter-spacing: -0.4pt; margin: 0 0 6pt; } h2 { font: 700 14.5pt/1.15 'Inter Display', Inter, sans-serif; margin: 20pt 0 5pt; break-after: avoid; border-top: 1.4pt solid #17171b; padding-top: 6pt; }
h3 { font: 700 10.5pt/1.2 Inter, sans-serif; margin: 12pt 0 3pt; break-after: avoid; } p { margin: 4pt 0; } p.status { color: #6b6257; font-size: 8pt; margin-top: 0; } img { display: block; width: 100%; margin: 8pt 0; break-inside: avoid; border-radius: 4pt; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0 9pt; font-size: 8.4pt; } th { text-align: left; font-weight: 700; border-bottom: 0.8pt solid #17171b; } td, th { padding: 2.4pt 7pt 2.4pt 0; vertical-align: top; } td { border-bottom: 0.3pt solid #d8d3ca; } tr { break-inside: avoid; }
table.facts td:first-child { width: 29%; font-weight: 600; } table.facts thead { display: none; } table.small { font-size: 7.2pt; line-height: 1.34; } table.small td:first-child { white-space: nowrap; } code { font: 0.94em ui-monospace, 'DejaVu Sans Mono', monospace; }
table.parts td:first-child { width: 28pt; } a { color: #17171b; text-decoration-color: #b9b2a6; overflow-wrap: anywhere; } ul { margin: 4pt 0; padding-left: 13pt; }"""


def page(d, s):
    body = d.html().replace('src="../drawings/', f'src="file://{ROOT}/drawings/')
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The instrument, specification, revision {s["revision"]}</title><style>{CSS}</style></head><body>{body}</body></html>'


def outputs(s):
    d = build(s)
    return {ROOT / "spec" / "SPEC.md": d.md(), ROOT / "spec" / "parts.csv": parts_csv(s)}, page(d, s)


if __name__ == "__main__":
    spec = I.load()
    files, sheet = outputs(spec)
    for path, text in files.items():
        path.write_text(text, encoding="utf-8")
        print("rendered", path.relative_to(ROOT))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(sheet, encoding="utf-8")
