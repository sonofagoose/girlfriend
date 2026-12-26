"""Writes the 3D model's own pages from the spec: what every control does, the spec, the inside, the cost, how it is built, and
(tools/model_play.py) a page to play. They stand in model/source as *.tab.txt. tools/render.py writes them, and tools/check.py
fails if one was not made from the spec as it stands.

A row's name and value fit in 30 characters together. Text in {braces} is worked out by the model from its own sizes."""
import json
import math
import re

import instrument as I
import model

VERSION = "2.118"
UP = [0, -0.35, 1]
ACROSS = [round(v, 4) for v in (0, -math.sin(math.radians(18.5)), math.cos(math.radians(18.5)))]     # square to the hood's slope
UNDER = [0, -ACROSS[1], -ACROSS[2]]


def rng(name, a, b):
    return [f"{name}[{i}]" for i in range(a, b)]


def cap(note):
    letter, octave = note[0].lower(), int(note[-1])
    return "g_end_keys" if note == "G5" else f"{letter}_keys[{octave - 3}]"


FRONT_CAPS = [cap(n) for n in ("C3", "D3", "E3", "F3", "G3", "A3", "B3")]
BACK_CAPS = [cap(n) for n in ("C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5", "G5")]
WORDS = ["word_maj", "word_minor", "word_sus", "word_dim", "word_maj7", "word_dom7", "word_nine", "word_six"]
RINGS = [f"ring_{t}_{k}" for t in ("drums", "bass", "lead", "line") for k in ("gone", "left")] + ["ring_mic", "halo_chords", "halo_mic"]
SWITCHES = ["front_switches", "front_sharp_switches", "tab_switches", "back_switches", "back_sharp_switches"]
WHEEL = ["deck", "deck_art", "bearing", "hub", "clip", "wheel_magnet", "wave_spring", "wheel", "wheel_art", "wheel_glow", "wheel_dots"]
BATTERY = ["battery", "battery_tray", "battery_lid", "battery_film", "battery_strip"]
SOCKETS = ["mic_socket", "volts_switch", "large_sockets", "small_sockets", "usb_socket", "power_switch", "power_key"]
FRONT = (["front_plate", "gaskets[0]", "gaskets[1]"] + SWITCHES[:3] + rng("stems", 0, 12) + rng("stems", 32, 40) + FRONT_CAPS + ["front_sharps", "tabs"] + WORDS
         + rng("lines", 0, 7) + rng("rails", 0, 7) + rng("wires", 0, 7) + ["front_board", "tapper", "kind_glows", "key_glows[0]"] + WHEEL)
BACK = (["back_plate", "gaskets[2]", "gaskets[3]"] + SWITCHES[3:] + rng("stems", 12, 32) + BACK_CAPS + ["back_sharps"]
        + rng("lines", 7, 19) + rng("rails", 7, 19) + rng("wires", 7, 19) + ["back_board", "key_glows[1]", "key_glows_soft"])
HOOD = (["hood_face", "light_mask", "light_board", "screen", "picture", "beat_lights", "beat_now", "sunburst", "knob_bearings", "knob_domes", "knob_washers",
         "knob_magnets", "knobs", "hood_strips"] + RINGS)
SPEAKERS = ["speakers", "speaker_holders", "speaker_seals"]
MAIN = ["main_board", "heat_pad"] + SOCKETS + SPEAKERS
CABLES = ["cable_front", "cable_main", "cable_lights", "cable_screen"]


NUMBER = "no one two three four five six seven eight nine ten eleven twelve".split()


def copies(name):
    """How many of a part the model has, in words."""
    return NUMBER[model.uses()[name][1]]


def of(s, name, which=0):
    """What the parts list says a part is made of."""
    return next(p["made_of"] for p in s["parts"] if name in p.get("model", [])).split("; ")[which]


def plain(t):
    """The spec's words without its own references, such as (D-060, owner), and with a proper sign between two sizes."""
    t = re.sub(r"(?<=\d) x (?=\d)", " × ", t)
    t = re.sub(r"\s*\((?:[DRSTQ]|HP)-\d+[^)]*\)", "", t)
    return re.sub(r"\s*\(Claude's (?:sums|starting values|estimate)[^)]*\)", "", t)


def say(*sentences):
    out = []
    for t in sentences:
        t = plain(t).strip() if t else ""
        if t:
            out.append(t[0].upper() + t[1:] + ("" if t[-1] in ".:!?" else "."))
    return " ".join(out)


def row(name, value, note=None, parts=None, **more):
    shown = re.sub(r"\{[^}]*\}", "1234", value)
    assert len(name) + len(shown) <= 30, f"too long for its row: {name} | {value}"
    r = {"name": name, "value": value}
    if parts:
        r["parts"] = parts
    if note:
        r["note"] = note
    return r | more


def tab(title, about, **more):
    return {"title": title, "about": about, "show": "model", "format": VERSION} | more


# ---------------------------------------------------------------------------------------------- what every control does
def controls(s):
    p, t, c, st, sc = s["play"], s["tracks"], s["colours"], s["strip"], s["screen"]
    ch = {x["do"].split(",")[0]: x for x in p["chords"]}
    by = {x["control"].split(",")[0].split(" (")[0]: x for x in p["controls"]}

    def does(name):
        x = by[name]
        return say(*(f"{w}: {x[k]}" for k, w in (("turn", "Turn"), ("push_and_turn", "Push and turn"), ("click", "Click"), ("double_click", "Double-click"), ("hold", "Hold")) if x.get(k)))
    clips, sections, keep, plain_keys = t["clips"], t["sections"], t["keeping"], ch["No kind of chord on"]["gives"]
    return tab("See controls", "What every knob, key and wheel does", headline="Two hands, no menus", note="Click a line to see how.", look=[0, -0.62, 1], rows=[
        row("Front row", "the root", say(f"With a kind of chord on: {ch['Front row']['gives']}", f"With none on, {plain_keys}"), FRONT_CAPS + ["front_sharps"], label="Root"),
        row("Back row", "the top note", say(ch["Back row"]["gives"]), BACK_CAPS + ["back_sharps"], label="Top note"),
        row("Your own notes", "just as played", say(ch["Play the third"]["do"] + ": " + ch["Play the third"]["gives"]), FRONT_CAPS + BACK_CAPS + ["front_sharps", "back_sharps"]),
        row("Split", "hold a knob, touch a key", say(ch["Hold a knob and touch a key"]["gives"]), ["knobs[1]"] + FRONT_CAPS + ["front_sharps"]),
        row("The eight", "the kind of chord", say(s["eight"]["what"], s["eight"]["one_finger"], "; ".join(f"{x['keys']}: {x['gives']}" for x in s["eight"]["seams"])), ["tabs"], label="Kind of chord", zoom=True),
        row("Wheel", "morph, volume, stop", does("The wheel"), ["wheel"], label="Morph, volume, stop", zoom=True),
        row("Empty knob", "try, then keep", does("An empty knob"), ["knobs[6]"], zoom=True, look=UP),
        row("Knob with a loop", "level, mute", does("A knob with a loop"), ["knobs"], label="Eight tracks", look=UP),
        row("Rings", "where each loop is", say(c["a_ring_playing"], f"Muted: {c['a_ring_muted']}", f"Waiting: {c['a_ring_waiting']}", f"The sound in your hands: {c['the_sound_in_your_hands']}"), RINGS, zoom=True, look=UP),
        row("Clips", "hold a knob", say(clips["reach"], f"Lit: {clips['lit']}", f"Dark: {clips['dark']}", f"Press the bright one again: {clips['bright_again']}"), ["knobs[2]", "tabs"], zoom=True),
        row("Keep", "click the knob", say(f"A click {keep['click']}", f"First, {keep['shown_first']}", f"On a sounding clip, {keep['on_a_sounding_clip']}; on a muted one, {keep['on_a_muted_clip']}"), ["knobs[2]", "halo_chords", "beat_lights"], zoom=True, look=UP),
        row("Sections", "hold the wheel in", say(sections["reach"], f"Lit: {sections['lit']}", f"Dark: {sections['dark']}", f"A new one is made by {sections['made_by']}", sections["on_a_change"]), ["wheel", "tabs"], zoom=True),
        row("Key", "Maj + Min, one finger", does("Maj and Min together"), ["tabs[0]", "tabs[1]", "wheel"], zoom=True),
        row("Tempo", "Sus + Dim, one finger", does("Sus and Dim together"), ["tabs[2]", "tabs[3]", "wheel"], zoom=True),
        row("Screen", "key, chord, notes", say(sc["picture"], f"In the middle: {sc['middle']['at_rest']}", f"While something is held, {sc['middle']['while_something_is_held']}"), ["screen", "picture"], label="Key, chord, notes", zoom=True, look=UP),
        row("Strip", "bar and beat", say(st["what"], st["now"], f"In red: {keep['shown_first'].replace('those bars glow red on the strip', 'the bars a click will keep')}"), ["beat_lights", "beat_now"], label="Bar and beat", zoom=True, look=UP),
        row("Pedal", "keep, then next", say(by["The pedal"]["click"]), ["large_sockets[1]"], look="back", zoom=True),
    ])


# ---------------------------------------------------------------------------------------------- the spec
def spec(s):
    n, pw, b, k, el, sp = I.counts(s), I.power(s), s["body"], s["keys"], s["electronics"], s["sound_path"]
    other, sockets = s["rivals"][0], {x["label"]: x for x in s["back"]["sockets"]}
    chips = {x["part"]: x.get("maker", "") for x in s["parts"]}
    open_ = [d for d in s["decisions"] if d["status"] == "proposed"]
    undrawn = [d for d in s["decisions"] if d["status"] != "proposed" and "waits_for" in d]
    does = lambda *labels: say(*(f"{x}: {sockets[x]['does']}" if len(labels) > 1 else sockets[x]["does"] for x in labels))
    back = lambda name, value, labels, parts: row(name, value, does(*labels), parts, look="back", zoom=True)
    corner = lambda x, y, z: [x, y, z]
    size = [{"from": corner("cheek_left.xmin", "cheek_left.ymin - 14 mm", "feet.zmin"), "to": corner("cheek_right.xmax", "cheek_left.ymin - 14 mm", "feet.zmin"), "text": "{length:0} mm"},
            {"from": corner("cheek_right.xmax + 14 mm", "cheek_right.ymin", "feet.zmin"), "to": corner("cheek_right.xmax + 14 mm", "cheek_right.ymax", "feet.zmin"), "text": "{length:1} mm"},
            {"from": corner("cheek_right.xmax + 14 mm", "cheek_right.ymax", "feet.zmin"), "to": corner("cheek_right.xmax + 14 mm", "cheek_right.ymax", "cheek_right.zmax"), "text": "{length:1} mm"}]
    let = {"wide": "(cheek_right.xmax - cheek_left.xmin)", "deep": "cheek_right.ysize", "high": "(cheek_right.zmax - feet.zmin)",
           "share": f"100 * wide * deep / ({other['size'][0]} mm * {other['size'][1]} mm)", "knob_one": "knobs.grams / 8"}
    heavy = [["body", "cheek_right", "cheek_left", "front_plate", "back_plate", "gaskets"] + SWITCHES + ["stems"] + sorted({c.split("[")[0] for c in FRONT_CAPS + BACK_CAPS}) + ["front_sharps", "back_sharps", "tabs", "lines", "rails", "wires"],
             ["front_board", "back_board", "front_mat", "deck", "bearing", "hub", "clip", "wheel_magnet", "wave_spring", "wheel", "tapper", "hood_face", "light_mask", "light_board", "screen", "knob_bearings", "knob_domes", "knob_washers", "knob_magnets", "knobs", "hood_strips"],
             ["main_board", "heat_pad"] + SOCKETS + ["socket_nuts", "lead_clip"] + BATTERY + CABLES + SPEAKERS + ["end_screws", "board_screws", "socket_screws", "feet"]]
    let |= {f"part_{i + 1}": " + ".join(x + ".grams" for x in g) for i, g in enumerate(heavy)} | {"whole": "part_1 + part_2 + part_3"}
    return tab("Read spec", "Sizes, feel, chips, sockets, power and what is still open", let=let, headline="{wide:0} × {deep:0} × {high:0}, {whole as mass}", note="Every part to size. Click a line for more.", look="home", rows=[
        row("Size", "{wide:0} × {deep:0} × {high:0} mm", say(f"With its feet. The {other['name']} is {' × '.join(I.num(x) for x in other['size'])} mm, so this takes {{share:0}}% of its space on a table"), marks=size),
        row("Weight", "{whole as mass}", say(f"Not drawn: {', '.join(s['model']['not_drawn'])}")),
        row("Keys", f"{n['keys']}, in two alike rows", say(f"{n['front']} in front, {s['face']['front_row']['notes']}, and {n['back']} behind, {s['face']['back_row']['notes']}, {I.num(k['step_between_rows'])} mm higher", f"Each row is {k['row_pitch']} mm deep, its white keys {k['white_pitch']} mm apart, its sharps {k['sharp'][0]} mm wide and {k['sharp_above_naturals']} mm above them"), FRONT_CAPS + BACK_CAPS + ["front_sharps", "back_sharps"]),
        row("Key feel", f"{k['travel']} mm, straight down", say(k["force"], k["levelling"], k["reading"]), ["b_keys[0]", "rails[6]", "wires[6]", "stems[6]", "front_switches[6]"], look="right", section={"axis": "x", "mm": 10.5}, zoom=True),
        row("The eight", "{tabs[1].x - tabs[0].x:2} mm apart", say(k["switch"], s["eight"]["one_finger"]), ["tabs"] + WORDS, zoom=True),
        row("Wheel", "{wheel.wheel_d:0} mm, turns for ever", say(s["wheel"]["what"], s["wheel"]["read_by"], s["wheel"]["ticks"]), ["wheel", "wheel_art", "hub", "bearing"], zoom=True),
        row("Knobs", f"{n['knobs']}, brass, {{knob.knob_d:0}} mm", say(s["knobs"]["turned"], s["knobs"]["read_by"], "{knob_one:0} g each"), ["knobs"], zoom=True, look=[0, -0.6, 1]),
        row("Lights", f"{n['all_lights']}, no flicker", say(el["lights"]["kinds"], el["lights"]["dimming"], el["lights"]["daylight"]), RINGS + ["beat_lights", "beat_now", "wheel_glow", "key_glows", "key_glows_soft", "kind_glows"], look=UP),
        row("Screen", plain(", ".join(s["screen"]["panel"]["make"].split(", ")[:2])).replace(" pixels", ""), say(s["screen"]["panel"]["make"], s["screen"]["only_shows"], s["screen"]["panel"]["place"]), ["screen", "picture"], zoom=True, look=UP),
        row("Processor", " ".join(el["main"]["chip"].split(",")[0].split()), say(el["main"]["chip"], f"{el['main']['memory']}. {el['main']['storage']}", el["main"]["runs"], f"First to prove: {el['main']['gate']}"), ["main_board"], hide=HOOD, zoom=True),
        row("Second", el["second"]["chip"].split(",")[0], say(el["second"]["chip"], el["what"].split(". ")[2], f"It reads every key {el['sensing']['passes_a_second']:,} times a second"), ["back_board"], hide=[x for x in BACK if x != "back_board"], zoom=True),
        row("Key to sound", f"{I.firmware(s)['latency_ms']:.1f} ms", say("; ".join(f"{x['step'].lower()} {x['milliseconds']}" for x in s["firmware"]["latency"]) + ". (Claude's sums)")),
        back("Microphone", "XLR or 6.35, 48 V", ("MIC", "48 V"), ["mic_socket", "volts_switch"]),
        back("Guitar or line", sockets["GUITAR / LINE"]["socket"], ("GUITAR / LINE",), ["large_sockets[0]"]),
        back("Pedal", sockets["PEDAL"]["socket"], ("PEDAL",), ["large_sockets[1]"]),
        back("Outputs", "two, 6.35 mm", ("OUT L / MONO", "OUT R"), ["large_sockets[2]", "large_sockets[3]"]),
        back("Headphones", sockets["PHONES"]["socket"], ("PHONES",), ["small_sockets[0]"]),
        back("MIDI", "in and out, 3.5 mm", ("MIDI IN", "MIDI OUT"), ["small_sockets[1]", "small_sockets[2]"]),
        back("USB-C", "charge, sound, MIDI", ("USB-C",), ["usb_socket"]),
        back("Power key", "sleep and wake", ("POWER",), ["power_key"]),
        row("Speakers", "two, behind the ends", say(sp["speakers"]), ["speakers", "cheek_right", "cheek_left"], look="right", zoom=True),
        row("Battery", f"{s['power']['watt_hours']} Wh, {pw['normal_hours']:.1f} hours", say(f"With everything flat out, {pw['flat_out_hours']:.1f} hours. These are sums, not a test", s["power"]["place"], s["power"]["charging"], s["power"]["sleep"]), BATTERY[:4], hide=BACK + ["battery_strip"], zoom=True),
        row("Body", "one piece of aluminium", say(b["material"], b["heat"]), ["body"]),
        row("Ends", "glowing orange acrylic", say(s["look"]["ends"], next(x for x in s["safety"]["rules"] if "acrylic ends" in x)), ["cheek_right", "cheek_left"]),
        row("Hood", "smoked, gold behind", say(s["look"]["hood"]), ["hood_face", "sunburst"], look=UP, zoom=True),
        row("Tests", f"{len(s['strength']['runs'])}, in their own tabs", say("; ".join(x["name"] for x in s["strength"]["runs"]), "They are estimates on the model, one part at a time. Drops, wear, heat and years of playing are not in them")),
        row("Waiting for your yes", f"{len(open_)}", say("; ".join(d["title"].split(":")[0] if d["title"].startswith(("The look", "The room", "The pedal", "The screen")) else d["title"] for d in open_))),
        *([row("Decided, not drawn", f"{len(undrawn)}", say(*(f"{d['title']}. {d['note'].split(', by the places')[0]}" for d in undrawn)))] if undrawn else []),
        row("Prove first", "key, feel, daylight", say(*(f"{x['title']}: {x['problem']}" for x in s["hard_problems"]))),
        row("Check first", "someone qualified", say(s["safety"]["checked_by"].split(". ", 1)[1], f"Guessed in the model: {' and '.join(s['model']['guessed'])}")),
    ])


# ---------------------------------------------------------------------------------------------- the inside
def inside(s):
    b, k, el = s["body"], s["keys"], s["electronics"]
    board = {x["name"]: x for x in el["boards"]}
    out = lambda parts, x, y="0", z="0": {"parts": parts, "by": [x, y, z]}
    then = lambda a, b: f"min(max(open - {a}, 0) / {round(b - a, 3)}, 1)"          # a stretch of the slider, as 0 to 1
    loose, hood_out, forward, rest_out = then(0, 0.08), then(0.08, 0.5), then(0.5, 0.56), then(0.56, 1)
    rails = ["b_keys[0]", "rails[6]", "wires[6]", "stems[6]", "front_switches[6]"]
    return tab("See inside", "How it opens, and what holds it together", headline=f"Three trays, {copies('end_screws')} screws", note="The hood slides out first, once its two cables are unplugged. The key trays and the main board follow together.", look=[0.7, -0.75, 0.8], moves=[
        out(["cheek_right"] + rng("end_screws", 0, 4), f"300 mm * {then(0, 0.5)}"), out(HOOD + ["cable_lights", "cable_screen"], f"170 mm * {hood_out}"),
        out(FRONT + BACK + ["cable_front", "cable_main"], f"170 mm * {rest_out}"), out(MAIN, f"170 mm * {rest_out}", f"-{b['main_board_forward']} mm * {forward}"),
        out(["socket_nuts", "socket_screws"], "0", f"40 mm * {loose}"), out(["board_screws"], "0", "0", f"-25 mm * {loose}"),
        out(["cheek_left"] + rng("end_screws", 4, 8), f"-190 mm * {then(0, 0.5)}"), out(BATTERY + ["lead_clip"], f"-130 mm * {then(0.08, 0.6)}")], rows=[
        {"name": "Open", "slider": "open", "range": [0, 1], "start": 0, "step": 0.01, "play": True, "value": "{open * 100:0}%"},
        row("Closing", "the hood goes in last", say(b["closing"]), ["body"]),
        row("Front tray", "keys, wheel, eight", say(f"One plate of {k['plate']}", f"Its board carries {board['Front key board']['carries']}"), FRONT, color="green"),
        row("Back tray", f"{I.counts(s)['back']} keys", say(f"The same parts again, {I.num(k['step_between_rows'])} mm higher", f"Its board carries {board['Back key board']['carries']}"), BACK, color="blue"),
        row("Hood tray", "knobs, lights, screen", say(f"Flat sheets in the metal's own slots. The light board carries {board['Light board']['carries']}"), HOOD, color="yellow"),
        row("Main board", "every socket on it", say(f"It carries {board['Main board']['carries']}", board["Main board"]["place"]), MAIN, color="red"),
        row("Cables", f"four, {el['cable_ways']} ways each", say(f"One kind: {el['cable']}", "; ".join(f"{c['name']}, {c['length']} mm" for c in el["cables"])), CABLES, color="orange", hide=["cheek_right"] + rng("end_screws", 0, 4) + ["speakers[0]", "speaker_holders[0]", "speaker_seals[0]"], look=[1, -0.35, 0.5], zoom=True),
        row("Battery", "slides out at the left", say(s["power"]["place"], *s["safety"]["rules"][:2]), BATTERY + ["lead_clip"], color="purple"),
        row("Under a key", "switch, wire, cap", say(k["switch"], k["levelling"]), rails, look="right", section={"axis": "x", "mm": f"10.5 + 170 * {rest_out}"}, zoom=True),
        row("Quiet", "soft edges, soft feet", say(f"Each plate is {k['plate']}", f"Under the front row, {k['under_the_front_row']}"), ["gaskets", "front_mat"]),
        row("Heat", "goes into the floor", say(b["heat"]), ["heat_pad", "body"]),
        row("Speakers", "clipped to the board", say("One at each end of the main board, so no wire crosses to the end pieces"), SPEAKERS),
    ])


# ---------------------------------------------------------------------------------------------- the cost
def cost(s):
    c, k = I.costs(s), s["cost"]
    colour = {"Processor, memory and storage": "red", "Keys and the eight": "green", "Boards and cables": "blue", "Power": "purple", "Body": "orange", "Knobs": "yellow"}
    smooth = lambda a, b: f"{a:.4f} * ({b / a:.6f}) ^ step"
    let, rows, groups = {"many": "max(1000, min(10000, run))", "step": "log10(many / 1000)"}, [], {}
    for g, (a, b) in c["groups"].items():
        if g not in I.MAKING:
            groups[g] = "g" + str(len(groups) + 1)
            let[groups[g]] = smooth(a, b)
    let |= {"parts_": " + ".join(groups.values()), "making": smooth(*c["making"]), "sea": smooth(*c["freight"]), "built": f"parts_ * {1 + k['scrap_share']} + making",
            "duty": f"built * {k['duty_share']}", "landed": "built + duty + sea", "price": str(k["price"]["dollars"]), "least": f"price - landed - {c['once'][1]} / many", "most": f"price - landed - {c['once'][0]} / many"}
    top = max(c["groups"], key=lambda g: c["groups"][g][0] if g in groups else 0)
    rows.append({"name": "Made in one run", "slider": "run", "range": [1000, 10000], "start": 1000, "step": 100, "value": "{many:0}"})
    for g in sorted(groups, key=lambda g: -c["groups"][g][0]):
        mine = sorted((p for p in s["parts"] if p["group"] == g), key=lambda p: -p["number"] * p["each"][0])
        dear = [f"{p['part'].split(':')[0]}{' × ' + str(p['number']) if p['number'] > 1 else ''}, ${p['number'] * p['each'][0]:.2f}" for p in mine[:3]]
        r = row({"Processor, memory and storage": "Processor and memory", "Boards and cables": "Boards, cables"}.get(g, g), "${" + groups[g] + ":2}",
                say("The most of it, at 1,000: " + "; ".join(dear), k["memory_warning"] if g.startswith("Processor") else ""), sorted({m for p in mine for m in p.get("model", [])}) or (["main_board"] if g.startswith("Processor") else ["back_board"] if g == "Reading the hands" else None), bar=f"{groups[g]} / {groups[top]}")
        rows.append(r | ({"color": colour[g]} if g in colour else {}))
    rows += [row("Building, box, freight", "${making + sea:2}", say("; ".join(p["part"] for p in s["parts"] if p["group"] in I.MAKING))),
             row("United States duty", "${duty:2}", say(f"{k['duty_share']:.1%} of what it costs to build. It changes often")),
             row("Each one, landed", "${landed:2}", say(f"Parts, {k['scrap_share']:.0%} lost in building, work, box, freight and duty")),
             row("Price", "${price:0}", say(f"{'Proposed' if k['price']['status'] == 'proposed' else 'Settled'}, sold {k['price']['sold']}", f"The makers' rule of thumb, {k['retail_multiple']} times the landed cost, gives ${{landed * {k['retail_multiple']}:0}}")),
             row("Kept from each", "${least:0} to ${most:0}", say(f"After what is paid once: {c['once'][0]:,} to {c['once'][1]:,} dollars for tools, tests and the board's layout, shared over the run", f"Not in it: {k['not_costed']}"))]
    read = [c["read"][i] / c["parts"][i] for i in (0, 1)]
    return tab("See cost", "Where the money goes, at 1,000 to 10,000 made", let=let, headline="${landed:0} each, landed", note=f"US dollars, read on {k['read_on']}. {read[0]:.0%} of the parts' cost is a shop's price; the rest waits for quotes.", look="home", faint=["hood_face"], rows=rows,
               charts=[{"name": "Cost of each, by how many are made", "x": "run", "label": "Made", "lines": [{"name": "Landed", "y": "landed"}, {"name": "Parts", "y": "parts_"}]}])


# ---------------------------------------------------------------------------------------------- how it is built
def m(add, on, frm, by=None, up=None, slide=None, glue=False):
    return {k: v for k, v in {"add": add, "on": on, "from": frm, "by": by, "up": up, "slide": slide, "glue": glue or None}.items() if v is not None}


def step(title, note=None, moves=None, show=None):
    return {k: v for k, v in {"title": title, "note": note, "moves": moves, "show": show}.items() if v}


def op(title, note=None, by=None, tool=None, frm=None):
    return {k: v for k, v in {"title": title, "note": note, "by": by, "with": tool, "from": frm}.items() if v}


def build(s):
    n, tests = I.counts(s), {t["id"]: t for t in s["tests"]}
    test = lambda i: {"title": tests[i]["what"], "note": say(tests[i]["how"], f"It passes with {tests[i]['pass']}")}
    before = [{"title": "Get every maker's own drawing", "note": "The key switch, the sockets, the battery cells and the speakers first. Check each one's height: the space under the keys is counted in tenths of a millimetre."}] + [test(i) for i in ("T-1", "T-2", "T-3", "T-4", "T-5")]
    buy = [
        {"name": "Aluminium for the body", "note": say(of(s, "body"), "One bar pushed through a die cut to the body's section, {body.length as length} a piece. Ask for the slots to be held to 0.1 mm")},
        {"name": "Stainless sheet for the plates", "note": say(of(s, "front_plate"), "{front_plate.xsize as length} × {front_plate.ysize as length} and {back_plate.xsize as length} × {back_plate.ysize as length}")},
        {"name": "Orange acrylic for the ends", "note": say(of(s, "cheek_right"), "Two pieces of {cheek_right.ysize as length} × {cheek_right.zsize as length}. It is sold for indoor use and may fade in strong sun")},
        {"name": "Dark acrylic for the hood", "note": say(of(s, "hood_face"), "{hood_face.length as length} × {hood_face.width as length}")},
        {"name": "Brass bar, 16 mm", "note": say(of(s, "hub"), "Without lead, since fingers are on it for hours. About 150 mm for the knobs, and a short end for the wheel's hub")},
        {"name": "Wire for the white keys", "note": say(of(s, "wires"), f"About 65 mm for each of the {model.uses()['wires'][1]} white keys")},
        {"name": "Thin sheet for the battery's tin", "note": say(of(s, "battery_tray"), "The thicker for the tray, the thinner for its lid. About 260 × 60 mm of each")},
        {"name": "Silicone for the quiet mat", "note": say(of(s, "front_mat"), "{front_mat.length as length} × {front_mat.ysize as length}")},
        {"name": "Film for the tin's label", "note": say(of(s, "battery_film", 1), "0.1 mm, 226 × 55 mm, sticky on one side. Print the battery's warnings on it")},
        {"name": "Soft foam, 5 mm", "note": "One strip, {battery_strip.length as length} × {battery_strip.width as length}, for the top of the battery's tin."},
        {"name": "Speaker wire", "note": "Two short pairs with plugs for the main board."},
        {"name": "Stiff damping grease", "note": "For the knobs and the wheel. Its stiffness is the feel, so try two or three."},
        {"name": "Thin plastic-safe grease", "note": "For the wires and their rails."},
        {"name": "Clear glue for acrylic and metal", "note": "For the wheel and the magnets. Try it on a scrap: some glues crack or cloud acrylic."},
        {"name": "Double-sided tape, 0.1 mm", "note": "Behind the screen's edge, and under the tapper, the quiet mat and each battery cell."},
    ]
    tools = ["T10 driver", "Spanner for the sockets' nuts", "Small arbor press, or a vice with soft jaws", "Fine tweezers", "Soft cloth and a flat bench", "A cradle that holds the three trays and the main board as they sit in the metal", "USB-C charger, for the first power-on"]
    mold = lambda title, note=None: op(title, note, "mold", "inject", "+z")
    making = [{"parts": [x + ".part" for x in parts], "mark": False, "steps": steps} for parts, steps in (
        (["body"], [op("Push the bar through the die", "In the section drawn. Four thin slits let the die shape the screw holes."), op("Saw it to {body.length as length}", "Square to 0.1 mm, since the ends close against it.", "saw", "circular"),
                    op("Mill two cable notches", "At the right-hand end, for the flat cables.", "mill", "machine", "+x"), op("Mill one at the left-hand end", "For the battery's lead. Take the burrs off all three.", "mill", "machine", "-x"),
                    op("Mill the sockets' holes", "In the back wall.", "mill", "machine", "+y"), op(f"Drill {copies('board_screws')} holes in the floor", "Sink them 0.9 mm, so the screws' heads hide under the rear foot.", "drill", "machine", "-z"),
                    op("Anodise it black", "Mask nothing. Then burn the words in with a laser, through the black.", "coat", "dip")]),
        (["front_plate", "back_plate"], [op("Cut both plates", "The square holes 0.04 mm over, for the coat.", "cut", "laser"), op("Take off the burrs", "Flat to 0.3 mm. A bent plate makes one key feel different from the next."), op("Coat them black", "A thin dip coat, about 0.02 mm a side.", "coat", "dip")]),
        (["cheek"], [op("Cut the two ends", "A left and a right. Leave the laser's bright edge alone: it is what glows.", "cut", "laser"), op("Sink the screw heads", "Four in each, from the outside, {end_screws[0].xsize - 10:1} mm deep at most.", "drill", "machine", "+x"), op("Round the edges a hand can reach", "At least 0.3 mm, then polish them clear again.")]),
        (["hood_face"], [op("Cut the face", "Eight round holes and four straight edges.", "cut", "laser"), op("Print the gold on its back", "Gold rays first, then nothing where a light or the screen shows through.")]),
        (["knob"], [op("Turn the knob in one piece", "Cap and shaft together, so nothing can work loose. Bore under the cap first.", "turn", frm="+z"), op("Cut 60 straight grooves", "All round the side.", "mill", "machine", "+z"), op("Lacquer it", "A clear coat keeps the brass bright.", "coat", "spray")]),
        (["wheel_hub"], [op("Turn the wheel's hub", "From the same brass. The hole in the shaft's end takes the magnet.", "turn", frm="-z")]),
        (["leveller"], [op("Bend the wires on one jig", "All alike. A wire that lies flat on glass is right.", "bend", "machine"), op("Black them", "A black oxide bath, then oil. Wipe them dry.", "coat", "dip")]),
        (["battery_tray", "battery_lid"], [op("Cut the tin's two halves", "The tray and the lid, flat, with a laser."), op("Take off every burr", "They lie against the cells. Run a cloth along each edge: it must not catch."), op("Fold them", "Two long walls and an end on the tray, two short ends on the lid.")]),
        (["black_key", "tab_key", "light_line", "knob_post", "power_key"], [mold("Mould the milky parts", "Milky polycarbonate. For the first instrument, print them in milky resin."), op("Print the words on the eight", "One dark word at the outer end of each.")]),
        (["white_key", "light_mask", "speaker_holder"], [mold("Mould the dark parts", "ABS. One mould holds all eight shapes of white key.")]),
        (["wire_rail", "lead_clip"], [mold("Mould the black clips", "Black acetal: the rails, and the clip over the battery's lead. For the first instrument, print them in tough resin.")]),
        (["wheel_bush", "knob_washer"], [mold("Mould the slippery parts", "Acetal, with oil in it for the wheel's bearing.")]),
        (["deck"], [mold("Mould the wheel's deck", "Smoked acrylic, then its gold curls and small words.")]),
        (["wheel"], [mold("Mould the wheel", "Clear acrylic, cooled slowly so it does not cloud."), op("Print its underside, then coat it", "Gold curls the other way from the deck's, and a hard clear coat over all of it.", "coat", "spray")]),
        (["gasket"], [op("Push out the silicone strip", "They are all the same."), op(f"Cut {copies('gaskets')}, {{gaskets.length as length}} each")]),
        (["front_mat", "battery_strip"], [op("Cut the mat and the foam strip", "Two plain rectangles.", "cut", "knife")]),
        (["battery_film"], [op("Print and cut the tin's label", "It has the battery's warnings and its voltage on it.")]),
        (["front_board", "back_board", "light_board", "main_board"], [op("Order the four boards, filled", "The board house fits every light, sensor, chip, plug and socket. Black boards."), op("Test each board on its own", "Light every light and read every sensor with a magnet, before anything is built on it.")]),
    )]
    f, b = "front_plate", "back_plate"
    steps = [
        # the front tray
        step(f"Press {n['front'] + n['eight']} switches into the front plate", "They click in from the top. All of them sit the same way round, with the clear window towards you.", [m(SWITCHES[:3] + rng("stems", 0, 12) + rng("stems", 32, 40), f, "+z", "snap")]),
        step("Press in the wheel's bearing", "Its flange lies on top. Then drop the wave washer round it.", [m("bearing", f, "+z", "press"), m("wave_spring", "bearing", "+z")]),
        step("Fit the wheel's hub", "Glue the magnet into the shaft first. Wipe stiff grease in the bearing, push the hub through, and slide the clip on under the plate.", [m("wheel_magnet", "hub", "-z", glue=True), m("hub", "bearing", "+z"), m("clip", "hub", "+y", "snap")]),
        step("Tape the tapper down", "Beside the wheel, wires towards the back.", [m("tapper", f, "+z", glue=True)]),
        step("Put the front board on", "Offer it up from below, until the switches rest on it.", [m("front_board", "front_switches[0]", "-z", up="-z")]),
        step(f"Snap {NUMBER[len(FRONT_CAPS)]} wires into their rails", "A touch of thin grease in each. The wire goes in from the open side.", [m(rng("wires", 0, 7), "rails[0]", "-x", "snap", up="+z")]),
        step("Push the rails down", "One beside each white key's switch. Their legs go through the plate and the board and hold the two together.", [m(rng("rails", 0, 7), f, "+z", "snap")]),
        step("Snap the wheel's deck on", "Four legs, straight down.", [m(["deck", "deck_art", "wheel_glow", "wheel_dots"], f, "+z", "snap")]),
        step("Press a line of light into each white key", "Flush with the top, and over the front edge.", [m(f"lines[{i}]", c, "+z", "press") for i, c in enumerate(FRONT_CAPS)]),
        step(f"Fit the {NUMBER[len(FRONT_CAPS)]} white keys", "Hold a cap just over its switch. Slip the wire's back end into the pocket and swing its front end over the hook. Then press straight down. Push each end of the key: both ends must sink together.", [m(FRONT_CAPS + ["key_glows[0]"], "front_switches[0]", "+z", "press")]),
        step("Press on the sharps and the eight", "The far row of the eight is the same cap, turned round.", [m(["front_sharps"], "front_sharp_switches[0]", "+z", "press"), m(["tabs", "kind_glows"] + WORDS, "tab_switches[0]", "+z", "press")]),
        step("Glue the wheel to its hub", "Three small drops. Hold it for a minute, and spin it: it should glide and stop.", [m("wheel_art", "wheel", "-z"), m("wheel", "hub", "+z", glue=True)]),
        step("Push the silicone strips on", "One along each long edge, with the longer leg underneath.", [m("gaskets[0]", f, "-y"), m("gaskets[1]", f, "+y")]),
        # the back tray
        step("Build the back tray the same way", f"{n['back']} switches, no wheel. The second processor is on this board.", [m(SWITCHES[3:] + rng("stems", 12, 32), b, "+z", "snap"), m("back_board", "back_switches[0]", "-z")]),
        step(f"Snap in its {NUMBER[len(BACK_CAPS)]} wires and rails", None, [m(rng("wires", 7, 19), "rails[7]", "-x", "snap"), m(rng("rails", 7, 19), b, "+z", "snap")]),
        step("Fit its white keys and sharps", "Lines of light first, as before.", [m(f"lines[{i + 7}]", c, "+z", "press") for i, c in enumerate(BACK_CAPS)] + [m(BACK_CAPS + ["key_glows[1]", "key_glows_soft"], "back_switches[0]", "+z", "press"), m("back_sharps", "back_sharp_switches[0]", "+z", "press")]),
        step("Push its silicone strips on", None, [m("gaskets[2]", b, "-y"), m("gaskets[3]", b, "+y")]),
        # the hood tray
        step("Build the knobs", "Stiff grease in the milky bearing, and the knob goes through from the top. Snap the washer on underneath and glue the magnet to it. Turn each one: they should all feel the same.", [m("knobs", "knob_bearings[0]", ACROSS), m("knob_washers", "knobs[0]", UNDER, "snap"), m("knob_magnets", "knobs[0]", UNDER, glue=True), m("halo_chords", "knob_bearings[2]", ACROSS), m("halo_mic", "knob_bearings[5]", ACROSS)]),
        step("Lay the face on its front", "On a soft cloth. The gold is printed on the side you now see. Lay the black mask on it.", [m("sunburst", "hood_face", UNDER, up=UNDER), m("light_mask", "hood_face", UNDER)]),
        step("Drop the knobs in from behind", "Each through its hole, until the bearing's foot lies in the mask.", [m("knob_bearings", "light_mask", UNDER)]),
        step("Fit the screen to the light board", "A click dome goes over each contact on the board's front. The screen is taped under the board, behind its window. Its ribbon folds back into the plug beside it.", [m(["beat_lights", "beat_now"] + [r for r in RINGS if not r.startswith("halo")], "light_board", ACROSS), m("knob_domes", "light_board", ACROSS, glue=True), m(["picture", "screen"], "light_board", UNDER, glue=True)]),
        step("Lay the light board on", "Lights down, over the mask. The metal's slots will hold the sandwich, so nothing here is screwed or glued.", [m("light_board", "light_mask", UNDER)]),
        step("Turn it over and add two soft strips", "Along the face's long edges. They sit under the metal lips and stop any rattle.", [m("hood_strips", "hood_face", ACROSS, up=ACROSS, glue=True)]),
        # the main board
        step("Dress the main board", "Snap the power key onto its switch. Put one of the washers that come with each large socket over its nose. Peel the heat pad and lay it on the processor.", [m(SOCKETS[:-1], "main_board", "+z", up="+z"), m("power_key", "power_switch", "+y"), m("heat_pad", "main_board", "-z", glue=True)]),
        # together
        step("Join all four in the cradle", "Set the trays, the main board and the hood in the cradle as they will sit in the metal. Four short cables join them at the right-hand end. Each goes straight, with no twist.", [m("cable_front", f, "+x", up="+z")]),
        step("Test it while it is open", "Charger in, press the power key. Every light, key, knob and socket, one at a time. Then unplug the hood's two cables from the key tray and the main board, leave them on the hood, and lift the hood away.", show=["main_board"]),
        step("Tape the quiet mat to the floor", "On the floor of the metal, at the front. The feet of the front row's switches will stand on it. Lay a strip of thin film over it while the metal slides on, so the feet do not catch, then pull the film out.", [m("front_mat", "body", "+x", glue=True), m(["lip_words", "back_words"], "body", "+y")]),
        step("Push the metal over the trays", f"From the left, over the two key trays and the main board together, with each plate in its slots. Hold the main board {s['body']['main_board_forward']} mm forward, so its sockets pass the back wall. The picture shows them one by one.", [m("body", f, "-x"), m(b, "body", "+x")]),
        step("Push the main board back", "Until every socket comes through the wall. The cables lie in the notches at the right-hand end.", [m("main_board", "body", "+x", slide=[0, -s["body"]["main_board_forward"], 0]), m("cable_main", "main_board", "+x")]),
        step("Tighten the sockets from outside", "A nut on each large socket, and two screws for the microphone's. They pull the board tight to the wall.", [m("socket_nuts", "large_sockets[0]", "+y", "screw"), m("socket_screws", "mic_socket", "+y", "screw")]),
        step(f"{copies('board_screws').capitalize()} screws up through the floor", "They press the processor onto its heat pad.", [m("board_screws", "main_board", "-z", "screw")]),
        step("Slide the hood in and plug it in", "From the right, face up, in the crest's slots. Then plug its two cables in through the open end, with tweezers: one into the back key tray, one into the main board. Close both locks.", [m("hood_face", "body", "+x"), m(["cable_lights", "cable_screen"], "body", "+x")]),
        step("Clip a speaker in at each end", "Speaker and foam ring go into the holder, the holder clips onto the main board's end, and its plug goes in.", [m("speakers[0]", "speaker_holders[0]", "+x", glue=True), m("speaker_seals[0]", "speakers[0]", "+x", glue=True), m("speaker_holders[0]", "main_board", "+x", "snap"), m("speakers[1]", "speaker_holders[1]", "-x", glue=True), m("speaker_seals[1]", "speakers[1]", "-x", glue=True), m("speaker_holders[1]", "main_board", "-x", "snap")]),
        step("Close the battery in its tin", "The pack maker does this. Cells in the tray, lid on, label wrapped round, foam on top. Never bend, press or pierce a cell, and never use one that is dented or puffed up.", [m("battery", "battery_tray", "+z", glue=True), m("battery_lid", "battery_tray", "+z"), m("battery_film", "battery_lid", "+z", glue=True), m("battery_strip", "battery_film", "+z", glue=True)]),
        step("Slide the battery in", "Under the back row, from the left. Lay the main board's lead in the notch, and join the plugs last.", [m("battery_tray", "body", "-x")]),
        step("Close the notch over the lead", "The black clip pushes in, so the end cannot pinch the lead.", [m("lead_clip", "body", "-x", "press")]),
        step("Close both ends", f"{copies('end_screws').capitalize()} screws. They cut their own thread, so go slowly, and stop when the head sits.", [m("cheek_right", "body", "+x"), m(rng("end_screws", 0, 4), "cheek_right", "+x", "screw"), m("cheek_left", "body", "-x"), m(rng("end_screws", 4, 8), "cheek_left", "-x", "screw")]),
        step(f"Stick the {copies('feet')} feet on", "The rear one covers the screws in the floor. The middle one goes in the shallow groove.", [m("feet", "body", "-z", up="-z", glue=True)]),
        step("Stand it up, and test it", " ".join(f"{tests[i]['what']}: {tests[i]['how']}." for i in ("T-6", "T-7", "T-8", "T-9")), [{"on": "body", "up": "+z"}]),
    ]
    return {"title": "Build it", "about": f"Three trays, two ends, {copies('end_screws')} screws", "show": "build", "format": VERSION, "buy": buy, "tools": tools, "before": before, "making": making, "steps": steps, "flexible": ["wires", "knob_washers"] + CABLES}


def outputs(s):
    """Each page's path and what it should hold."""
    import model_play
    pages = {"see_controls": controls(s), "read_spec": spec(s), "see_inside": inside(s), "see_cost": cost(s), "build_it": build(s)}
    folder = I.ROOT / "model" / "source"
    out = {folder / f"{name}.tab.txt": json.dumps(page, ensure_ascii=False, indent=1) + "\n" for name, page in pages.items()}
    return out | {folder / "try_it.tab.txt": model_play.page(s)}
