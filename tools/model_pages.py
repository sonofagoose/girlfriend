"""Writes the 3D model's own tabs from the spec: what every control does, the spec, the inside, the cost, how it is built, and
(tools/model_play.py) a page to play. tools/shapes.py puts them beside the shapes.

Which tray a body belongs to is worked out here from the assembly, and a body that no tray takes stops the build, so a new part cannot
be left out. A row's name and value fit in 30 characters together. The 3D tool works out text in {braces} from the model's own sizes."""
import json
import math
import re

import instrument as I
import shapes as H
from model_play import VERSION

UP = [0, -0.35, 1]
ROOM = 300                                             # the page shows no more letters than this under a row, a test or a step
NUMBER = "no one two three four five six seven eight nine ten eleven twelve".split()


class Trays:
    """Every body of the assembly, by the tray it is built into."""

    def __init__(self, s, made):
        self.uses = H.uses(made["main.asm"])
        self.heavy = [n for n, (file, _) in self.uses.items() if "density:" in made.get(file + ".part", "") and not re.search(r"^  mass 0 g", made[file + ".part"], re.M)]
        (whites, sharps, eight), (played, filled, _) = H.keys(s), H.lit(s)
        named = lambda start: [n for n in self.uses if n.startswith(start)]
        self.last_white = [k for k in whites if k["row"] == "front"][-1]                 # nothing stands beside it, so it is the one to look at
        self.eight, self.words = {k["word"]: k for k in eight}, [f"word_{k['key']}" for k in eight]
        self.rings, self.rims = [r["file"] for r in H.rings(s)], [r["file"] for r in H.rims(s)]
        self.wheel = ["deck", "deck_art", "bearing", "hub", "clip", "wave_spring", "wheel_magnet", "wheel", "wheel_art", "wheel_glow", "wheel_dots"]
        self.caps, self.stems, self.lines, self.sharp_lines, self.rails, self.wires, self.switches, self.landings, self.glows, self.magnets = ({} for _ in range(10))
        for r in ("front", "back"):
            w, b = ([k for k in kind if k["row"] == r] for kind in (whites, sharps))
            ours = w + b + (eight if r == "front" else [])
            self.caps[r] = [k["cap"] for k in w]
            self.stems[r], self.magnets[r] = [f"stems[{k['stem']}]" for k in ours], [f"magnets[{k['stem']}]" for k in ours]
            self.lines[r], self.rails[r], self.wires[r] = ([f"{x}[{k['n']}]" for k in w] for x in ("lines", "rails", "wires"))
            self.sharp_lines[r] = [f"sharp_lines[{k['n']}]" for k in b]
            self.switches[r] = [n for n in self.uses if self.uses[n][0] == "switch" and n.startswith("back_") == (r == "back")]
            self.landings[r] = named(f"{r}_landings")
            self.glows[r] = [f"{k['key']}_{x}" for x, lit in (("glow", played + filled), ("dim", H.in_the_key(s))) for k in lit if k["row"] == r]
        side = lambda r, n: [f"{r}_plate", f"gaskets[{n}]", f"gaskets[{n + 1}]", f"{r}_board", f"{r}_sharps"] + [
            x for of_row in (self.switches, self.stems, self.magnets, self.caps, self.lines, self.sharp_lines, self.rails, self.wires, self.landings, self.glows) for x in of_row[r]]
        self.front = side("front", 0) + ["tabs", "tab_lines", "kind_glows", "tapper"] + self.words + self.wheel
        self.back = side("back", 2)
        self.hood = ["hood_face", "sunburst", "light_mask", "light_board", "screen", "picture", "beat_lights", "beat_now", "knob_bearings", "knob_domes", "knob_washers", "knob_magnets", "knobs", "hood_strips"] + self.rings + self.rims
        self.sockets = ["mic_socket", "volts_switch", "large_sockets", "small_sockets", "usb_socket", "power_switch", "power_key"]
        self.main = ["main_board", "mic_board", "heat_pad"] + self.sockets
        self.cables, self.battery = named("cable_"), ["battery", "battery_tray", "battery_lid", "battery_film", "battery_strip"]
        self.metal = ["body", "front_mat", "feet", "board_screws", "socket_nuts", "socket_screws", "lead_clip", "cheek_right", "cheek_left", "end_screws"] + [n for n in named("") if n.endswith("_words")]
        taken = self.each(self.front + self.back + self.hood + self.main + self.cables + self.battery + self.metal)
        there = self.each([n for n in self.uses if n != "sizes"])
        if sorted(taken) != sorted(there):
            raise SystemExit(f"tools/model_pages.py: in no tray: {sorted(set(there) - set(taken))}; not in the model: {sorted(set(taken) - set(there))}; twice: {sorted({x for x in taken if taken.count(x) > 1})}")
        k = self.last_white
        self.one_key = [k["cap"], f"rails[{k['n']}]", f"wires[{k['n']}]", f"stems[{k['stem']}]", f"magnets[{k['stem']}]", f"lines[{k['n']}]", f"front_switches[{k['n']}]"]
        self.one_key_x = s["face"]["front_row"]["naturals_x"][k["at"]]

    def each(self, names):
        """The names with every copy written out."""
        out = []
        for n in names:
            many = 1 if "[" in n else self.uses[n][1]
            out += [n] if many == 1 else [f"{n}[{i}]" for i in range(many)]
        return out

    def copies(self, name):
        """How many of a part the model has, in words."""
        return NUMBER[self.uses[name][1]]

    def made_from(self, files):
        """The bodies that these shapes make."""
        return [n for n, (f, _) in self.uses.items() if f in files]


    def weight(self):
        """Formulas for the weight of everything drawn, in pieces short enough for the page. What is only light or ink weighs nothing."""
        sums = [""]
        for n in self.heavy:
            if len(sums[-1]) > 900:
                sums.append("")
            sums[-1] += (" + " if sums[-1] else "") + n + ".mass"
        out = {f"weight_{i + 1}": x for i, x in enumerate(sums)}
        return out | {"weight": " + ".join(out)}


def rng(name, a, b):
    return [f"{name}[{i}]" for i in range(a, b)]


def of(s, file, which=0):
    """What the parts list says a part is made of."""
    return next(p["made_of"] for p in s["parts"] if file in p.get("shapes", [])).split("; ")[which]


def plain(t):
    """The spec's words without its own references, such as (D-060, owner), and with a proper sign between two sizes."""
    t = re.sub(r"(?<=\d) x (?=\d)", " × ", t)
    t = re.sub(r"\s*\((?:[DRSTQ]|HP)-\d+[^)]*\)", "", t)
    return re.sub(r"\s*\(Claude's (?:sums|starting values|estimate)[^)]*\)", "", t)


def letters(t):
    """About how long a text is once the page has worked out what stands in braces."""
    return len(re.sub(r"\{[^{}]*\}", "0" * 7, t))


def say(*sentences):
    """Whole sentences, as many as the page has room for, in the order given: so what matters most goes first. The spec has them all."""
    out = []
    for t in sentences:
        t = plain(t).strip() if t else ""
        for x in re.split(r"(?<=[.!?]) (?=[A-Z\d{])", t) if t else []:
            x = x[0].upper() + x[1:] + ("" if x[-1] in ".:!?" else ".")
            if letters(" ".join(out + [x])) > ROOM:
                assert out, f"longer than the page shows: {x}"
                return " ".join(out)
            out.append(x)
    return " ".join(out)


def way(made):
    """The 3D tool's name for a way of making: the trade's name if there is one, and otherwise the operations without the finishing."""
    trade = re.search(r' as "([^"]+)"$', made)
    return trade[1] if trade else " and ".join(x for x in made.split(" then ") if x not in ("drill", "thread", "grind", "engrave", "coat")).replace("_", " ")


def some(things, rest):
    """As many of a list's things as there is room for, and how many more there are."""
    things = [plain(x) for x in things]
    for n in range(len(things), 0, -1):
        t = ". ".join(x[0].upper() + x[1:] for x in things[:n]) + (f". And {len(things) - n} more {rest}" if n < len(things) else "") + "."
        if letters(t) <= ROOM:
            return t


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


def across(s):
    """Square to the hood's slope: the ways to its front and to its back."""
    a = math.radians(s["hood"]["slope_degrees"])
    out = [0, round(-math.sin(a), 4), round(math.cos(a), 4)]
    return out, [0, -out[1], -out[2]]


# ---------------------------------------------------------------------------------------------- what every control does
def controls(s, at):
    p, t, c, st, sc = s["play"], s["tracks"], s["colours"], s["strip"], s["screen"]
    ch = {x["do"].split(",")[0]: x for x in p["chords"]}
    by = {x["control"].split(",")[0].split(" (")[0]: x for x in p["controls"]}
    tracks = s["moment"]["tracks"]
    hand = next(x for x in tracks if x.get("in_hand"))
    empty = next(i for i in range(len(s["face"]["knobs"]["x"])) if i + 1 not in {x["knob"] for x in tracks})
    keys = lambda r: at.caps[r] + [f"{r}_sharps"]
    tab_of = lambda word: at.eight[word]["cap"]
    large = [x["id"] for x in s["back"]["sockets"] if x["socket"] == "6.35 mm"]

    def does(name):
        x = by[name]
        return say(*(f"{w}: {x[k]}" for k, w in (("turn", "Turn"), ("push_and_turn", "Push and turn"), ("click", "Click"), ("double_click", "Double-click"), ("hold", "Hold")) if x.get(k)))
    clips, sections, keep, plain_keys = t["clips"], t["sections"], t["keeping"], ch["No kind of chord on"]["gives"]
    return tab("See controls", "What every knob, key and wheel does", headline="Two hands, no menus", note="Click a line to see how.", look=[0, -0.62, 1], rows=[
        row("Front row", "the root", say(f"With a kind of chord on: {ch['Front row']['gives']}", f"With none on, {plain_keys}"), keys("front"), label="Root"),
        row("Back row", "the top note", say(ch["Back row"]["gives"]), keys("back"), label="Top note"),
        row("Your own notes", "just as played", say(ch["Play the third"]["do"] + ": " + ch["Play the third"]["gives"]), keys("front") + keys("back")),
        row("Split", "hold a knob, touch a key", say(ch["Hold a knob and touch a key"]["gives"]), ["knobs[1]"] + keys("front")),
        row("The eight", "the kind of chord", say(s["eight"]["what"], s["eight"]["one_finger"]), ["tabs"], label="Kind of chord", zoom=True),
        row("One finger, two kinds", "on a seam", some([f"{x['keys']}: {x['gives']}" for x in s["eight"]["seams"]], "in the spec"), ["tabs"], zoom=True),
        row("Wheel", "morph, volume, stop", does("The wheel"), ["wheel"], label="Morph, volume, stop", zoom=True),
        row("Empty knob", "try, then keep", does("An empty knob"), [f"knobs[{empty}]"], zoom=True, look=UP),
        row("Knob with a loop", "level, mute", does("A knob with a loop"), ["knobs"], label="Eight tracks", look=UP),
        row("Rings", "where each loop is", say(c["a_ring_playing"], f"Muted: {c['a_ring_muted']}", f"Waiting: {c['a_ring_waiting']}", f"The sound in your hands: {c['the_sound_in_your_hands']}"), at.rings + at.rims, zoom=True, look=UP),
        row("Clips", "hold a knob", say(clips["reach"], f"Lit: {clips['lit']}", f"Dark: {clips['dark']}", f"Press the bright one again: {clips['bright_again']}"), [f"knobs[{hand['knob'] - 1}]", "tabs"], zoom=True),
        row("Keep", "click the knob", say(f"A click {keep['click']}", f"First, {keep['shown_first']}", f"On a sounding clip, {keep['on_a_sounding_clip']}", f"On a muted one, {keep['on_a_muted_clip']}"), [f"knobs[{hand['knob'] - 1}]", f"halo_{hand['sound']}", "beat_lights"], zoom=True, look=UP),
        row("Sections", "hold the wheel in", say(sections["reach"], f"Lit: {sections['lit']}", f"Dark: {sections['dark']}", f"A new one is made by {sections['made_by']}", sections["on_a_change"]), ["wheel", "tabs"], zoom=True),
        row("Key", "Maj + Min, one finger", does("Maj and Min together"), [tab_of("Maj"), tab_of("Min"), "wheel"], zoom=True),
        row("Tempo", "Sus + Dim, one finger", does("Sus and Dim together"), [tab_of("Sus"), tab_of("Dim"), "wheel"], zoom=True),
        row("Screen", "key, chord, notes", say(sc["picture"], f"In the middle: {sc['middle']['at_rest']}", f"While something is held, {sc['middle']['while_something_is_held']}"), ["screen", "picture"], label="Key, chord, notes", zoom=True, look=UP),
        row("Strip", "bar and beat", say(st["what"], st["now"], f"In red: {keep['shown_first'].replace('those bars glow red on the strip', 'the bars a click will keep')}"), ["beat_lights", "beat_now"], label="Bar and beat", zoom=True, look=UP),
        row("Pedal", "keep, then next", say(by["The pedal"]["click"]), [f"large_sockets[{large.index('pedal')}]"], look="back", zoom=True),
    ])


# ---------------------------------------------------------------------------------------------- the spec
def spec(s, at):
    n, pw, b, k, el, sp = I.counts(s), I.power(s), s["body"], s["keys"], s["electronics"], s["sound_path"]
    other, sockets = s["rivals"][0], {x["label"]: x for x in s["back"]["sockets"]}
    open_ = [d for d in s["decisions"] if d["status"] == "proposed"]
    undrawn = [d for d in s["decisions"] if d["status"] != "proposed" and "waits_for" in d]
    kinds = {size: [x["label"] for x in s["back"]["sockets"] if x["socket"] == size] for size in ("6.35 mm", "3.5 mm")}
    bodies = {label: f"{name}[{i}]" for name, size in (("large_sockets", "6.35 mm"), ("small_sockets", "3.5 mm")) for i, label in enumerate(kinds[size])}
    bodies |= {"MIC": "mic_socket", "48 V": "volts_switch", "USB-C": "usb_socket", "POWER": "power_key"}
    does = lambda *labels: say(*(f"{x}: {sockets[x]['does']}" if len(labels) > 1 else sockets[x]["does"] for x in labels))
    back = lambda name, value, *labels: row(name, value, does(*labels), [bodies[x] for x in labels], look="back", zoom=True)
    mark = lambda a, b, text: {"from": a, "to": b, "text": text}
    side, floor = "cheek_right.xmax + 14 mm", "feet.zmin"
    size = [mark(["cheek_left.xmin", "cheek_left.ymin - 14 mm", floor], ["cheek_right.xmax", "cheek_left.ymin - 14 mm", floor], "{length / 1 mm:0} mm"),
            mark([side, "cheek_right.ymin", floor], [side, "cheek_right.ymax", floor], "{length / 1 mm:1} mm"),
            mark([side, "cheek_right.ymax", floor], [side, "cheek_right.ymax", "cheek_right.zmax"], "{length / 1 mm:1} mm")]
    let = at.weight() | {"wide": "cheek_right.xmax - cheek_left.xmin", "deep": "cheek_right.ysize", "high": "cheek_right.zmax - feet.zmin",
           "share": f"100 * wide * deep / ({other['size'][0]} mm * {other['size'][1]} mm)"}
    in_mm = "{wide / 1 mm:0} × {deep / 1 mm:1} × {high / 1 mm:0} mm"
    panel = plain(", ".join(s["screen"]["panel"]["make"].split(", ")[:2])).replace(" pixels", "")
    return tab("Read spec", "Sizes, feel, chips, sockets, power and what is still open", let=let, headline=in_mm, note="Every part to size. Click a line for more.", look="home", rows=[
        row("Size", in_mm, say(f"With its feet. The {other['name']} is {' × '.join(I.num(x) for x in other['size'])} mm, so this takes {{share:0}}% of its space on a table"), marks=size),
        row("Weight", "{weight as mass}", say(f"Not drawn: {', '.join(s['model']['not_drawn'])}")),
        row("Keys", f"{n['keys']}, in two alike rows", say(f"{n['front']} in front, {s['face']['front_row']['notes']}, and {n['back']} behind, {s['face']['back_row']['notes']}, {I.num(k['step_between_rows'])} mm higher", f"Each row is {k['row_pitch']} mm deep, its white keys {k['white_pitch']} mm apart, its sharps {k['sharp'][0]} mm wide and {k['sharp_above_naturals']} mm above them"), at.caps["front"] + at.caps["back"] + ["front_sharps", "back_sharps"]),
        row("Key feel", f"{k['travel']} mm, straight down", say(k["force"]), at.one_key, look="right", section={"axis": "x", "position": f"{at.one_key_x} mm"}, zoom=True),
        row("Under a key", "a silent switch", say(k["switch"], k["levelling"]), at.one_key, look="right", section={"axis": "x", "position": f"{at.one_key_x} mm"}, zoom=True),
        row("Your own touch", "it learns it", say(k["answer"])),
        row("The eight", "{(tabs[1].x - tabs[0].x) / 1 mm:2} mm apart", say(s["eight"]["what"], s["eight"]["one_finger"]), ["tabs", "tab_lines"] + at.words, zoom=True),
        row("Wheel", "{wheel.wheel_d / 1 mm:0} mm, turns for ever", say(s["wheel"]["what"], s["wheel"]["read_by"], s["wheel"]["ticks"]), ["wheel", "wheel_art", "hub", "bearing"], zoom=True),
        row("Knobs", f"{n['knobs']}, brass, {I.num(s['face']['knobs']['diameter'])} mm", say(f"{{knobs.mass / {n['knobs']} as mass}} each", s["knobs"]["turned"], s["knobs"]["read_by"]), ["knobs"], zoom=True, look=[0, -0.6, 1]),
        row("Lights", f"{n['lights']}, no flicker", say(s["look"]["keys"], el["lights"]["dimming"], el["lights"]["daylight"]), at.rings + at.rims + ["beat_lights", "beat_now", "wheel_glow", "kind_glows", "lines", "sharp_lines", "tab_lines"] + at.glows["front"] + at.glows["back"], look=UP),
        row("Screen", panel, say(s["screen"]["panel"]["make"], s["screen"]["only_shows"], s["screen"]["panel"]["place"]), ["screen", "picture"], zoom=True, look=UP),
        row("Processor", " ".join(el["main"]["chip"].split(",")[0].split()), say(el["main"]["chip"], f"{el['main']['memory']}. {el['main']['storage']}", el["main"]["runs"], f"First to prove: {el['main']['gate']}"), ["main_board"], hide=at.hood, zoom=True),
        row("Second", el["second"]["chip"].split(",")[0], say(el["second"]["chip"], el["what"].split(". ")[2], f"It reads every key {el['sensing']['passes_a_second']:,} times a second"), ["back_board"], hide=[x for x in at.back if x != "back_board"], zoom=True),
        row("Key to sound", f"{I.firmware(s)['latency_ms']:.1f} ms", say(", ".join(f"{x['step'].replace(', and', ' and').lower()} {x['milliseconds']}" for x in s["firmware"]["latency"]) + ". These are sums, not a test")),
        back("Microphone", "XLR or 6.35, 48 V", "MIC", "48 V"),
        back("Guitar or line", sockets["GUITAR / LINE"]["socket"], "GUITAR / LINE"),
        back("Pedal", sockets["PEDAL"]["socket"], "PEDAL"),
        back("Outputs", "two, 6.35 mm", "OUT L / MONO", "OUT R"),
        back("Headphones", sockets["PHONES"]["socket"], "PHONES"),
        back("MIDI", "in and out, 3.5 mm", "MIDI IN", "MIDI OUT"),
        back("USB-C", "charge, sound, MIDI", "USB-C"),
        back("Power key", "sleep and wake", "POWER"),
        row("Names", "on the back and on top", say(s["back"]["names"]), ["back_words", "top_words"], look=[0, 0.75, 1], zoom=True),
        row("Battery", f"{s['power']['watt_hours']} Wh, {pw['normal_hours']:.1f} hours", say(f"With everything flat out, {pw['flat_out_hours']:.1f} hours. These are sums, not a test", s["power"]["charging"], s["power"]["sleep"]), at.battery[:4], hide=at.back + ["battery_strip"], zoom=True),
        row("Body", "one piece of aluminium", say(b["material"], b["heat"]), ["body"]),
        row("Ends", "glowing orange acrylic", say(s["look"]["ends"], next(x for x in s["safety"]["rules"] if "acrylic ends" in x)), ["cheek_right", "cheek_left"]),
        row("Hood", "smoked, gold behind", say(s["look"]["hood"]), ["hood_face", "sunburst"], look=UP, zoom=True),
        row("Tests", f"{len(s['strength']['tests'])}, in their own tabs", say(". ".join(x["what"] for x in s["strength"]["tests"]), "They are estimates on the model, one part at a time. Drops, wear, heat and years of playing are not in them")),
        row("Waiting for your yes", f"{len(open_)}", some([d["title"].split(": ")[0] for d in sorted(open_, key=lambda d: d["id"], reverse=True)], "in the spec, each with its reasons and its cost")),
        *([row("Decided, not drawn", f"{len(undrawn)}", say(*(d["title"] for d in undrawn)))] if undrawn else []),
        *[row(f"Prove {'first' if i == 0 else 'too'}", x["title"][0].lower() + x["title"][1:], say(x["problem"])) for i, x in enumerate(s["hard_problems"])],
        row("Check first", "someone qualified", say(s["safety"]["checked_by"].split(". ", 1)[1], f"Guessed in the model: {' and '.join(s['model']['guessed'])}")),
    ])


# ---------------------------------------------------------------------------------------------- the inside
def inside(s, at):
    b, k, el = s["body"], s["keys"], s["electronics"]
    board = {x["id"]: x for x in el["boards"]}
    out = lambda parts, x, y=0, z=0: {"parts": parts, "by": [x, y, z]}
    then = lambda a, b: f"min(max(open - {a}, 0) / {round(b - a, 3)}, 1)"          # a stretch of the slider, as 0 to 1
    loose, hood_out, forward, rest_out = then(0, 0.08), then(0.08, 0.5), then(0.5, 0.56), then(0.56, 1)
    trays_out = f"170 mm * {rest_out}"
    return tab("See inside", "How it opens, and what holds it together", headline=f"Three trays, {at.copies('end_screws')} screws", note="The hood slides out first, once its two cables are unplugged. The key trays and the main board follow together.", look=[0.7, -0.75, 0.8], moves=[
        out(["cheek_right"] + rng("end_screws", 0, 4), f"300 mm * {then(0, 0.5)}"), out(at.hood + ["cable_lights", "cable_screen"], f"170 mm * {hood_out}"),
        out(at.front + at.back + ["cable_front", "cable_main"], trays_out), out(at.main, trays_out, f"-{b['main_board_forward']} mm * {forward}"),
        out(["socket_nuts", "socket_screws"], 0, f"40 mm * {loose}"), out(["board_screws"], 0, 0, f"-25 mm * {loose}"),
        out(["cheek_left"] + rng("end_screws", 4, 8), f"-190 mm * {then(0, 0.5)}"), out(at.battery + ["lead_clip"], f"-130 mm * {then(0.08, 0.6)}")], rows=[
        {"name": "Open", "slider": "open", "range": [0, 1], "start": 0, "step": 0.01, "play": True, "value": "{open * 100:0}%"},
        row("Closing", "the hood goes in last", say(b["closing"]), ["body"]),
        row("Front tray", "keys, wheel, eight", say(f"One plate of {k['plate']}", f"Its board carries {board['front']['carries']}"), at.front, color="green"),
        row("Back tray", f"{I.counts(s)['back']} keys", say(f"The same parts again, {I.num(k['step_between_rows'])} mm higher", f"Its board carries {board['back']['carries']}"), at.back, color="blue"),
        row("Hood tray", "knobs, lights, screen", say(f"Flat sheets in the metal's own slots. The light board carries {board['light']['carries']}"), at.hood, color="yellow"),
        row("Main board", "the sockets on it", say(f"It carries {board['main']['carries']}. The microphone's stands beside them on a little board of its own", board["main"]["place"]), at.main, color="red"),
        row("Cables", f"{NUMBER[len(el['cables'])]}, {el['cable_ways']} ways each", say(f"One kind: {el['cable']}", ", ".join(f"{c['name'][0].lower() + c['name'][1:]} {c['length']} mm" for c in el["cables"])), at.cables, color="orange", hide=["cheek_right"] + rng("end_screws", 0, 4), look=[1, -0.35, 0.5], zoom=True),
        row("Battery", "slides out at the left", say(*s["safety"]["rules"][:2], s["power"]["place"]), at.battery + ["lead_clip"], color="purple"),
        row("Under a key", "switch, wire, strip", say(k["switch"], k["levelling"]), at.one_key + at.landings["front"], look="right", section={"axis": "x", "position": f"{at.one_key_x} mm + {trays_out}"}, zoom=True),
        row("Reading a key", "magnet and sensor", say(k["reading"], el["sensing"]["levels"]), ["magnets"], hide=at.caps["front"] + at.caps["back"] + ["front_sharps", "back_sharps", "tabs"] + at.words, look=[0.2, -0.9, 0.8]),
        row("Its light", "black until it lights", say(s["look"]["keys"]), ["lines", "sharp_lines", "tab_lines"] + at.glows["front"] + at.glows["back"] + ["kind_glows"]),
        row("Quiet", "soft edges, soft feet", say(f"Each plate is {k['plate']}", f"Under the front row, {k['under_the_front_row']}"), ["gaskets", "front_mat"] + at.landings["front"] + at.landings["back"]),
        row("Heat", "goes into the floor", say(b["heat"]), ["heat_pad", "body"]),
    ])


# ---------------------------------------------------------------------------------------------- the cost
def cost(s, at):
    c, k = I.costs(s), s["cost"]
    colour = {"Processor, memory and storage": "red", "Keys and the eight": "green", "Boards and cables": "blue", "Power": "purple", "Body": "orange", "Knobs": "yellow"}
    smooth = lambda a, b: f"{a:.4f} * ({b / a:.6f}) ^ step"
    let, rows, groups = {"many": "max(1000, min(10000, run))", "step": "log10(many / 1000)"}, [], {}
    for g, (a, b) in c["groups"].items():
        if g not in I.MAKING:
            groups[g] = "cost_" + str(len(groups) + 1)               # g3, g4 and g5 are keys
            let[groups[g]] = smooth(a, b)
    let |= {"parts_": " + ".join(groups.values()), "making": smooth(*c["making"]), "sea": smooth(*c["freight"]), "built": f"parts_ * {1 + k['scrap_share']} + making",
            "duty": f"built * {k['duty_share']}", "landed": "built + duty + sea", "price": str(k["price"]["dollars"]), "least": f"price - landed - {c['once'][1]} / many", "most": f"price - landed - {c['once'][0]} / many"}
    top = max(c["groups"], key=lambda g: c["groups"][g][0] if g in groups else 0)
    rows.append({"name": "Made in one run", "slider": "run", "range": [1000, 10000], "start": 1000, "step": 100, "value": "{many:0}"})
    for g in sorted(groups, key=lambda g: -c["groups"][g][0]):
        mine = sorted((p for p in s["parts"] if p["group"] == g), key=lambda p: -p["number"] * p["each"][0])
        dear = [f"{p['part'].split(':')[0]}{' × ' + str(p['number']) if p['number'] > 1 else ''} at ${p['number'] * p['each'][0]:.2f}" for p in mine[:3]]
        r = row({"Processor, memory and storage": "Processor and memory", "Boards and cables": "Boards, cables"}.get(g, g), "${" + groups[g] + ":2}",
                say("The most of it, at 1,000: " + ", ".join(dear), k["memory_warning"] if g.startswith("Processor") else ""), at.made_from([f for p in mine for f in p.get("shapes", [])]) or (["main_board"] if g.startswith("Processor") else ["back_board"] if g == "Reading the hands" else None), bar=f"{groups[g]} / {groups[top]}")
        rows.append(r | ({"color": colour[g]} if g in colour else {}))
    rows += [row("Building, box, freight", "${making + sea:2}", say(". ".join(p["part"] for p in s["parts"] if p["group"] in I.MAKING))),
             row("United States duty", "${duty:2}", say(f"{k['duty_share']:.1%} of what it costs to build. It changes often")),
             row("Each one, landed", "${landed:2}", say(f"Parts, {k['scrap_share']:.0%} lost in building, work, box, freight and duty")),
             row("Price", "${price:0}", say(f"{'Proposed' if k['price']['status'] == 'proposed' else 'Settled'}, sold {k['price']['sold']}", f"The makers' rule of thumb, {k['retail_multiple']} times the landed cost, gives ${{landed * {k['retail_multiple']}:0}}")),
             row("Kept from each", "${least:0} to ${most:0}", say(f"After what is paid once: {c['once'][0]:,} to {c['once'][1]:,} dollars for tools, tests and the board's layout, shared over the run", f"Not in it: {k['not_costed']}"))]
    read = [c["read"][i] / c["parts"][i] for i in (0, 1)]
    return tab("See cost", "Where the money goes, at 1,000 to 10,000 made", let=let, headline="${landed:0} each, landed", note=f"US dollars, read on {k['read_on']}. {read[0]:.0%} of the parts' cost is a shop's price. The rest waits for quotes.", look="home", faint=["hood_face"], rows=rows,
               charts=[{"name": "Cost of each, by how many are made", "x": "run", "label": "Made", "lines": [{"name": "Landed", "y": "landed"}, {"name": "Parts", "y": "parts_"}]}])


# ---------------------------------------------------------------------------------------------- how it is built
def m(add, on, frm, by=None, up=None, slide=None, glue=False):
    return {k: v for k, v in {"add": add, "on": on, "from": frm, "by": by, "up": up, "slide": slide, "glue": glue or None}.items() if v is not None}


def step(title, note=None, moves=None, show=None):
    return {k: v for k, v in {"title": title, "note": note, "moves": moves, "show": show}.items() if v}


def op(title, note=None, by=None, tool=None, frm=None):
    return {k: v for k, v in {"title": title, "note": note, "by": by, "with": tool, "from": frm}.items() if v}


def build(s, at):
    n, tests, el, h = I.counts(s), {t["id"]: t for t in s["tests"]}, s["electronics"], s["hood"]
    ACROSS, UNDER = across(s)
    whites, sharps, eight = H.keys(s)
    in_row = lambda kind, r: [k for k in kind if k["row"] == r]
    wire = s["leveller"]["wire"]
    test = lambda i: {"title": f"{i}: {tests[i]['what'].split(': ')[0].split(', ')[0]}", "note": say(tests[i]["how"], f"To pass: {tests[i]['pass']}")}
    before = [{"title": "Get every maker's own drawing", "note": "The key switch, the sockets and the battery cells first. Check each one's height: the space under the keys is counted in tenths of a millimetre."}] + [test(i) for i in ("T-11", "T-3", "T-4", "T-5", "T-10", "T-1", "T-2")]
    buy = [
        {"name": "Aluminium for the body", "note": say(of(s, "body"), "One bar pushed through a die cut to the body's section, {body.width as length} a piece. Ask for the slots to be held to 0.1 mm")},
        {"name": "Stainless sheet for the plates", "note": say(of(s, "front_plate"), "{front_plate.xsize as length} × {front_plate.ysize as length} and {back_plate.xsize as length} × {back_plate.ysize as length}")},
        {"name": "Orange acrylic for the ends", "note": say(of(s, "cheek"), "Two pieces of {cheek_right.ysize as length} × {cheek_right.zsize as length}. It is sold for indoor use and may fade in strong sun")},
        {"name": "Dark acrylic for the hood", "note": say(of(s, "hood_face"), f"{{hood_face.xsize as length}} × {{{h['sheets']} mm as length}}")},
        {"name": f"Brass bar, {I.num(s['face']['knobs']['diameter'])} mm", "note": say(of(s, "wheel_hub"), "Without lead, since fingers are on it for hours. About 150 mm for the knobs, and a short end for the wheel's hub")},
        {"name": "Wire for the white keys", "note": say(of(s, "leveller"), f"About {{1.15 * wires.volume / wires.count / (pi / 4 * ({wire} mm)^2) as length}} for each of the {n['whites']} white keys")},
        {"name": "Thin sheet for the battery's tin", "note": say(of(s, "battery_tray"), "The thicker for the tray, the thinner for its lid. About {battery_tray.xsize + 2 * battery_tray.zsize as length} × {battery_tray.ysize + 2 * battery_tray.zsize as length} of each")},
        {"name": "Silicone for the quiet mat", "note": say(of(s, "front_mat"), "{front_mat.xsize as length} × {front_mat.ysize as length}")},
        {"name": "Film for the tin's label", "note": say(of(s, "battery_film", 1), "0.1 mm, {battery_film.xsize as length} × {battery_film.ysize + 2 * battery_film.zsize as length}, sticky on one side. Print the battery's warnings on it")},
        {"name": "Soft foam, 5 mm", "note": "One strip, {battery_strip.length as length} × {battery_strip.width as length}, for the top of the battery's tin."},
        {"name": "Stiff damping grease", "note": "For the knobs and the wheel. Its stiffness is the feel, so try two or three."},
        {"name": "Thin plastic-safe grease", "note": "For the wires and their rails."},
        {"name": "Clear glue for acrylic and metal", "note": "For the wheel, and for its magnet and the knobs'. Try it on a scrap: some glues crack or cloud acrylic."},
        {"name": "Double-sided tape, 0.1 mm", "note": "Behind the screen's edge, and under the tapper, the quiet mat and each battery cell."},
    ]
    tools = ["T10 driver", "Spanner for the sockets' nuts", "Small arbor press, or a vice with soft jaws", "Soldering iron with a blunt tip, to melt the plastic shut over the magnets", "Fine tweezers", "Soft cloth and a flat bench", "A cradle that holds the three trays and the main board as they sit in the metal", "USB-C charger, for the first power-on"]
    mold = lambda title, note=None: op(title, note, "mold", "inject", "+z")
    board = {b["id"]: f"{NUMBER[b['layers']].capitalize()}-layer" for b in el["boards"]} | {"mic": "Two-layer"}
    # Each entry's steps are written for one way of making, named beside them. If the spec makes the shape another way, the build stops here.
    def entry(parts, how, steps):
        ways = how if isinstance(how, dict) else {x: how for x in parts}
        for x, y in ways.items():
            if way(s["shapes"][x]["made"]).lower() != y.lower():
                raise SystemExit(f"tools/model_pages.py: the steps for {x} are written for \"{y}\", but the spec makes it by \"{way(s['shapes'][x]['made'])}\"")
        return {"parts": [x + ".part" for x in parts], "mark": False, "inputs": [f"{x}.method = {y}" for x, y in ways.items()] if isinstance(how, dict) else [f"method = {how}"], "steps": steps}
    making = [entry(*x) for x in (
        (["body"], "Aluminium extrusion", [op("Push the bar through the die", "In the section drawn. Four thin slits let the die shape the screw holes."), op("Saw it to {body.width as length}", "Square to 0.1 mm, since the ends close against it.", "saw", "circular"),
                    op("Mill two cable notches", "At the right-hand end, for the flat cables.", "mill", "machine", "+x"), op("Mill one at the left-hand end", "For the battery's lead. Take the burrs off all three.", "mill", "machine", "-x"),
                    op("Mill the sockets' holes", "In the back wall.", "mill", "machine", "+y"), op(f"Drill {at.copies('board_screws')} holes in the floor", f"Sink them {I.num(s['body']['screw_heads'])} mm, so the screws' heads hide under the rear foot.", "drill", "machine", "-z"),
                    op("Anodise it black", "A shop does this, since the bath is acid. Mask nothing. Then burn the words in with a laser, through the black: on the back wall, along the top edge and on the front lip.", "coat", "dip")]),
        (["front_plate", "back_plate"], "laser", [op("Cut both plates", "The square holes 0.04 mm over, for the coat. The small holes let each key's magnet reach its sensor.", "cut", "laser"), op("Take off the burrs", "Flat to 0.3 mm. A bent plate makes one key feel different from the next."), op("Coat them black", "A thin dip coat, about 0.02 mm a side.", "coat", "dip")]),
        (["cheek"], "laser", [op("Cut the two ends", "A left and a right. Leave the laser's bright edge alone: it is what glows.", "cut", "laser"), op("Sink the screw heads", "Four in each, from the outside, just deep enough that the heads lie under the face.", "drill", "machine", "+x"), op("Round the edges a hand can reach", "At least 0.3 mm, then polish them clear again.")]),
        (["hood_face"], "laser", [op("Cut the face", f"{NUMBER[n['knobs']].capitalize()} round holes and four straight edges.", "cut", "laser"), op("Print the gold on its back", "Gold rays first, then black, but for a clear place over every light and the screen.")]),
        (["knob"], "Turn", [op("Turn the knob in one piece", "Cap and shaft together, so nothing can work loose. Bore under the cap first.", "turn", frm="+z"), op(f"Cut {s['knobs']['grooves']} straight grooves", "All round the side.", "mill", "machine", "+z"), op("Lacquer it", "A clear coat keeps the brass bright.", "coat", "spray")]),
        (["wheel_hub"], "Turn", [op("Turn the wheel's hub", "From the same brass. The hole in the shaft's end takes the magnet.", "turn", frm="-z")]),
        (["leveller"], "Bend", [op("Bend the wires on one jig", "All alike. A wire that lies flat on glass is right.", "bend", "machine"), op("Black them", "A shop does this, since a black oxide bath is boiling lye. Then oil them and wipe them dry.", "coat", "dip")]),
        (["battery_tray", "battery_lid"], "Laser and bend", [op("Cut the tin's two halves", "The tray and the lid, flat, with a laser."), op("Take off every burr", "They lie against the cells. Run a cloth along each edge: it must not catch."), op("Fold them", "Two long walls and an end on the tray, two short ends on the lid.")]),
        (["white_key", "light_mask"], "Injection mold", [mold("Mould the dark parts", "ABS. One mould holds all eight shapes of white key.")]),
        (["black_key", "tab_key"], "Injection mold", [mold("Mould the cream keys", "Satin ABS: the sharps in one mould, the eight in another."), op("Print the words on the eight", "One dark word on each, beside its line.")]),
        (["light_line", "sharp_line", "tab_line"], "Injection mold", [mold("Mould the lines of light", "Clear plastic: a touch of smoke for the white keys, a dark one for the sharps and the eight, so each is black until it lights.")]),
        (["knob_post", "power_key"], "Injection mold", [mold("Mould the milky parts", "Milky polycarbonate. For the first instrument, print them in milky resin.")]),
        (["wire_rail", "lead_clip"], "Injection mold", [mold("Mould the black clips", "Black acetal: the rails, and the clip over the battery's lead. For the first instrument, print them in tough resin.")]),
        (["wheel_bush", "knob_washer"], "Injection mold", [mold("Mould the slippery parts", "Acetal, with oil in it for the wheel's bearing.")]),
        (["deck"], "Injection mold", [mold("Mould the wheel's deck", "Smoked acrylic, then its gold curls and small words.")]),
        (["wheel"], "Injection mold", [mold("Mould the wheel", "Clear acrylic, cooled slowly so it does not cloud."), op("Print its underside, then coat it", "Gold curls the other way from the deck's, and a hard clear coat over all of it.", "coat", "spray")]),
        (["gasket"], "Extruded silicone", [op("Push out the silicone strip", "They are all the same."), op(f"Cut {at.copies('gaskets')}, {{gaskets[0].xsize as length}} each")]),
        (["front_mat", "battery_strip"], {"front_mat": "Die-cut silicone sheet", "battery_strip": "Knife-cut from foam sheet"}, [op("Cut the mat and the foam strip", "Two plain rectangles.", "cut", "knife")]),
        (["battery_film"], "Cut", [op("Print and cut the tin's label", "It has the battery's warnings and its voltage on it.")]),
        ([f"{x}_board" for x in board], {f"{x}_board": f"{how} circuit board, assembled" for x, how in board.items()}, [op(f"Order the {NUMBER[len(el['boards'])]} boards, filled", "The board house fits every light, sensor, chip, plug and socket. Black boards. The microphone's little one is cut from the main board's panel."), op("Test each board on its own", "Light every light and read every sensor with a magnet, before anything is built on it.")]),
    )]
    f, b = "front_plate", "back_plate"
    caps = {r: {k["cap"]: k for k in in_row(whites + sharps, r) + (eight if r == "front" else [])} for r in ("front", "back")}
    line_of = lambda k: f"{'tab_lines' if 'word' in k else 'sharp_lines' if k['is_sharp'] else 'lines'}[{k['in_row'] + 4 * k['far'] if 'word' in k else k['n']}]"
    lines = lambda r: [m(line_of(k), c, "+z", "press") for c, k in caps[r].items()]
    magnets = lambda r: [m(f"magnets[{k['stem']}]", c, "-z", "press") for c, k in caps[r].items()]
    switches = lambda r: at.switches[r] + at.stems[r]
    count = lambda r: NUMBER[len(at.caps[r])]
    knob_of = {r["file"]: r["knob"] - 1 for r in H.rims(s)}
    first = {r: next(x for x in at.switches[r]) + "[0]" for r in ("front", "back")}
    first_sharp = {r: next(x for x in at.switches[r] if "sharp" in x) + "[0]" for r in ("front", "back")}
    black = {k["key"] for k in H.keys(s)[1]}
    glows = {(r, on): [g for g in at.glows[r] if (g.partition("_")[0] in black) == (on == "sharps")] for r in ("front", "back") for on in ("whites", "sharps")}
    left_screws, right_screws = rng("end_screws", 4, 8), rng("end_screws", 0, 4)
    forward = s["body"]["main_board_forward"]
    steps = [
        # the front tray
        step(f"Press {n['front'] + n['eight']} switches into the front plate", "They click in from the top, each with its clear window towards you. Only the far four of the eight are turned round.", [m(switches("front"), f, "+z", "snap")]),
        step("Stick the soft strips on", "One where the white keys' front ends come down, one where their back ends do. Wipe the steel first, and press them flat.", [m(at.landings["front"], f, "+z", glue=True)]),
        step("Press in the wheel's bearing", "Its flange lies on top. Then drop the wave washer round it.", [m("bearing", f, "+z", "press"), m("wave_spring", "bearing", "+z")]),
        step("Fit the wheel's hub", "Glue the magnet into the shaft first. Wipe stiff grease in the bearing, push the hub through, and slide the clip on under the plate.", [m("wheel_magnet", "hub", "-z", glue=True), m("hub", "bearing", "+z"), m("clip", "hub", "+y", "snap")]),
        step("Tape the tapper down", "Beside the wheel, wires towards the back.", [m("tapper", f, "+z", glue=True)]),
        step("Put the front board on", "Offer it up from below, each light into its switch's window, until the switches rest on it.", [m("front_board", first["front"], "-z", up="-z")]),
        step(f"Snap {count('front')} wires into their rails", "A touch of thin grease in each. The wire goes in from the open side.", [m(at.wires["front"], at.rails["front"][0], "-x", "snap", up="+z")]),
        step("Push the rails down", "One beside each white key's switch. Their legs go through the plate and the board and hold the two together.", [m(at.rails["front"], f, "+z", "snap")]),
        step("Snap the wheel's deck on", "Four legs, straight down.", [m(["deck", "deck_art", "wheel_glow", "wheel_dots"], f, "+z", "snap")]),
        step("Press a line of light into every key", "The white keys', the sharps' and the eight's. Flush with the top, and over the front edge.", lines("front")),
        step("Press a magnet into every key", "Into the round cup underneath, all with the same face down: let each one jump to a marked magnet to tell. Then melt the cup's edge shut over it, in fresh air. Count them: a swallowed magnet is an emergency.", magnets("front")),
        step(f"Fit the {count('front')} white keys", "Hold a cap just over its switch. Slip the wire's back end into the pocket and swing its front end over the hook. Then press straight down. Push each end of the key: both ends must sink together.", [m(at.caps["front"] + glows["front", "whites"], first["front"], "+z", "press")]),
        step("Press on the sharps and the eight", "The far row of the eight is the same cap, turned round.", [m(["front_sharps"] + glows["front", "sharps"], first_sharp["front"], "+z", "press"), m(["tabs", "kind_glows"] + at.words, "tab_switches[0]", "+z", "press")]),
        step("Glue the wheel to its hub", "Three small drops. Hold it for a minute, and spin it: it should glide and stop.", [m("wheel_art", "wheel", "-z"), m("wheel", "hub", "+z", glue=True)]),
        step("Push the silicone strips on", "One along each long edge, with the longer leg underneath.", [m("gaskets[0]", f, "-y"), m("gaskets[1]", f, "+y")]),
        # the back tray
        step("Build the back tray the same way", f"{n['back']} switches and two soft strips, no wheel. The second processor is on this board.", [m(switches("back"), b, "+z", "snap"), m(at.landings["back"], b, "+z", glue=True), m("back_board", first["back"], "-z")]),
        step(f"Snap in its {count('back')} wires and rails", None, [m(at.wires["back"], at.rails["back"][0], "-x", "snap"), m(at.rails["back"], b, "+z", "snap")]),
        step("Fill its keys as before", "A line of light from above and a magnet from below, melted shut.", lines("back") + magnets("back")),
        step("Fit its white keys and sharps", None, [m(at.caps["back"] + glows["back", "whites"], first["back"], "+z", "press"), m(["back_sharps"] + glows["back", "sharps"], first_sharp["back"], "+z", "press")]),
        step("Push its silicone strips on", None, [m("gaskets[2]", b, "-y"), m("gaskets[3]", b, "+y")]),
        # the hood tray
        step("Build the knobs", "Stiff grease in the milky bearing, and the knob goes through from the top. Snap the washer on underneath and glue the magnet to it. Turn each one: they should all feel the same.", [m("knobs", "knob_bearings[0]", ACROSS), m("knob_washers", "knobs[0]", UNDER, "snap"), m("knob_magnets", "knobs[0]", UNDER, glue=True)] + [m(r, f"knob_bearings[{i}]", ACROSS) for r, i in knob_of.items()]),
        step("Lay the face on its front", "On a soft cloth. The gold is printed on the side you now see. Lay the black mask on it.", [m("sunburst", "hood_face", UNDER, up=UNDER), m("light_mask", "hood_face", UNDER)]),
        step("Drop the knobs in from behind", "Each through its hole, until the bearing's foot lies in the mask.", [m("knob_bearings", "light_mask", UNDER)]),
        step("Fit the screen to the light board", "A click dome goes over each contact on the board's front. The screen is taped under the board, behind its window. Its ribbon folds back into the plug beside it.", [m(["beat_lights", "beat_now"] + at.rings, "light_board", ACROSS), m("knob_domes", "light_board", ACROSS, glue=True), m(["picture", "screen"], "light_board", UNDER, glue=True)]),
        step("Lay the light board on", "Lights down, over the mask. The metal's slots will hold the sandwich, so nothing here is screwed or glued.", [m("light_board", "light_mask", UNDER)]),
        step("Turn it over and add two soft strips", "Along the face's long edges. They sit under the metal lips and stop any rattle.", [m("hood_strips", "hood_face", ACROSS, up=ACROSS, glue=True)]),
        # the main board
        step("Stand the microphone's socket up", "Its little board goes on the row of pins at the back of the main board, and is soldered there. The socket presses into it, facing the wall.", [m("mic_board", "main_board", "+z", up="+z"), m("mic_socket", "mic_board", "+y", "press")]),
        step("Dress the main board", "Snap the power key onto its switch. Put one of the washers that come with each large socket over its nose. Peel the heat pad and lay it on the processor.", [m([x for x in at.sockets if x not in ("mic_socket", "power_key")], "main_board", "+z"), m("power_key", "power_switch", "+y"), m("heat_pad", "main_board", "-z", glue=True)]),
        # together
        step("Join all four in the cradle", "Set the trays, the main board and the hood in the cradle as they will sit in the metal. Four short cables join them at the right-hand end. Each goes straight, with no twist.", [m("cable_front", f, "+x", up="+z")]),
        step("Test it while it is open", "Charger in, press the power key. Every light, key, knob and socket, one at a time. Then unplug the hood's two cables from the key tray and the main board, leave them on the hood, and lift the hood away.", show=["main_board"]),
        step("Tape the quiet mat to the floor", "On the floor of the metal, at the front. The feet of the front row's switches will stand on it. Lay a strip of thin film over it while the metal slides on, so the feet do not catch, then pull the film out.", [m("front_mat", "body", "+x", glue=True), m([x for x in at.metal if x.endswith("_words")], "body", "+y")]),
        step("Push the metal over the trays", f"From the left, over the two key trays and the main board together, with each plate in its slots. Hold the main board {forward} mm forward, so its sockets pass the back wall. The picture shows them one by one.", [m("body", f, "-x"), m(b, "body", "+x")]),
        step("Push the main board back", "Until every socket comes through the wall. The cables lie in the notches at the right-hand end.", [m("main_board", "body", "+x", slide=[0, f"-{forward} mm", 0]), m("cable_main", "main_board", "+x")]),
        step("Tighten the sockets from outside", "A nut on each large socket, and two screws for the microphone's. They pull the board tight to the wall.", [m("socket_nuts", "large_sockets[0]", "+y", "screw"), m("socket_screws", "mic_socket", "+y", "screw")]),
        step(f"{at.copies('board_screws').capitalize()} screws up through the floor", "They press the processor onto its heat pad.", [m("board_screws", "main_board", "-z", "screw")]),
        step("Slide the hood in and plug it in", "From the right, face up, in the crest's slots. Then plug its two cables in through the open end, with tweezers: one into the back key tray, one into the main board. Close both locks.", [m("hood_face", "body", "+x"), m(["cable_lights", "cable_screen"], "body", "+x")]),
        step("Close the battery in its tin", "The pack maker does this. Wrap the cells' edges and their safety board in film, since the tin is bare steel. Cells in the tray, lid on, label round, foam on top. Never bend, press or pierce a cell, and never use one that is dented or puffed up.", [m("battery", "battery_tray", "+z", glue=True), m("battery_lid", "battery_tray", "+z"), m("battery_film", "battery_lid", "+z", glue=True), m("battery_strip", "battery_film", "+z", glue=True)]),
        step("Slide the battery in", "Take the charger out first. Under the back row, from the left. Lay the main board's lead in the notch, and join the plugs last.", [m("battery_tray", "body", "-x")]),
        step("Close the notch over the lead", "The black clip pushes in, so the end cannot pinch the lead.", [m("lead_clip", "body", "-x", "press")]),
        step("Close both ends", f"{at.copies('end_screws').capitalize()} screws. They cut their own thread, so go slowly, and stop when the head sits.", [m("cheek_right", "body", "+x"), m(right_screws, "cheek_right", "+x", "screw"), m("cheek_left", "body", "-x"), m(left_screws, "cheek_left", "-x", "screw")]),
        step(f"Stick the {at.copies('feet')} feet on", "The rear one covers the screws in the floor. The middle one goes in the shallow groove.", [m("feet", "body", "-z", up="-z", glue=True)]),
        step("Stand it on its feet", "It is done. Four tests are left.", [{"on": "body", "up": "+z"}]),
        *(test(i) | {"show": ["body"]} for i in ("T-6", "T-7", "T-8", "T-9")),
    ]
    return {"title": "Build it", "about": f"Three trays, two ends, {at.copies('end_screws')} screws", "show": "build", "format": VERSION, "inputs": [f"abs(body.width - {s['body']['metal_width']} mm) <= 1 mm"],
            "buy": buy, "tools": tools, "before": before, "making": making, "steps": steps, "flexible": ["wires", "knob_washers"] + at.cables}


def outputs(s, made):
    """Each tab's name and what it holds, for the shapes in made."""
    import model_play
    at = Trays(s, made)
    pages = {"see_controls": controls(s, at), "read_spec": spec(s, at), "see_inside": inside(s, at), "see_cost": cost(s, at), "build_it": build(s, at)}
    return {name: json.dumps(page, ensure_ascii=False, indent=1) + "\n" for name, page in pages.items()} | {"try_it": model_play.page(s)}
