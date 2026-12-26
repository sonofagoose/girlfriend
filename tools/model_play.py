"""Writes the page of the 3D model that can be played: a chord with one hand, a loop, and the screen in the key of G.

The places, sizes and colours come from the spec, so a key's light sits on the key wherever the spec puts it. What the instrument
does is a small loop of formulas that the page runs many times a second. Notes are counted in half steps from C3 in the first scene,
and in steps of the key of G in the other two (0 is C3, 7 is C4).

Plain numbers in this file are millimetres, seconds, degrees and hertz: with_units() writes the unit after each. A formula carries its own."""
import json
import math

import shapes as H

VERSION = "4.159"                                      # the format of the page's tabs, as its own guide names it
NOTES = ["c", "cs", "d", "ds", "e", "f", "fs", "g", "gs", "a", "as", "b"]
G_MAJOR = [0, 2, 4, 6, 7, 9, 11]                       # the notes of G major, counted in half steps from C
G_NAMES = ["c", "d", "e", "fs", "g", "a", "b"]
CHORDS_IN_G = [("Cmaj", "IV"), ("D", "V"), ("Em", "vi"), ("F♯ø", "vii°"), ("Gmaj", "I"), ("Am", "ii"), ("Bm", "iii")]
WIDTH_OF = {"Cmaj": 10, "Gmaj": 10, "D": 3, "Em": 6.2, "Am": 6.7, "Bm": 6.4, "F♯ø": 6.8}
FIRST_EIGHT = 40                                       # the eight are numbered 40 to 47, the knobs 51 to 58
r3 = lambda v: round(v, 3)
joint = lambda k: NOTES[k % 12] + str(3 + k // 12)
joint_in_g = lambda q: G_NAMES[q % 7] + str(3 + q // 7)
half_steps = lambda q: G_MAJOR[q % 7] + 12 * (q // 7)
ghost = lambda *shapes: [dict(x, ghost=True) for x in shapes]


UNIT = {k: u for u, names in {"mm": "box at round prism width lathe cylinder tube d distance reach span shift to rest", "s": "t for hold duration", "deg": "turn from", "Hz": "frequency"}.items() for k in names.split()}


def with_units(x, unit=None):
    """The page wants a unit after every length, time, angle and pitch, and none after a nought."""
    if isinstance(x, dict):                             # what sets a slider sets a bare number
        return {k: v if k in ("force", "toward") or (k == "to" and "set" in x) else with_units(v, UNIT.get(k)) for k, v in x.items()}
    if isinstance(x, list):
        return [with_units(v, unit) for v in x]
    return f"{x:g} {unit}" if unit and isinstance(x, (int, float)) and not isinstance(x, bool) and x else x


def dim(colour, share):
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * share):02x}" for i in (1, 3, 5))


def piano(hz, level, low=False):
    """A soft electric piano, made of sine waves."""
    out = [{"wave": "sine", "t": [0], "for": 2.8, "frequency": r3(hz), "level": [r3(level * x) for x in (1, .6, .42, .3, .21, .14, .08, .04, 0)]},
           {"wave": "sine", "t": [0], "for": 2.2, "frequency": r3(hz * 1.0035), "level": [r3(level * x) for x in (.35, .3, .22, .14, .07, 0)]},
           {"wave": "sine", "t": [0], "for": 1.3, "frequency": r3(2 * hz), "level": [r3(level * x) for x in (.34, .16, .08, .03, 0)]}]
    if 7 * hz < 6000:
        out.append({"wave": "sine", "t": [0], "for": 0.14, "frequency": r3(7 * hz), "level": [r3(level * .12), 0]})
    if low:
        out.append({"wave": "sine", "t": [0], "for": 1.6, "frequency": r3(hz / 2), "level": [r3(level * x) for x in (1.1, .8, .5, .25, .1, 0)]})
    return out


def pitch(k):
    return round(130.8128 * 2 ** (k / 12), 2)


def drums(beat, swing=0.35):
    hats = [r3(b * beat + o) for b in range(4) for o in (0, swing)]
    return [{"wave": "sine", "t": [0, r3(1.5 * beat + 0.03), r3(2.5 * beat + 0.03)], "for": 0.2, "frequency": [120, 52, 44], "level": [0.36, 0.17, 0]},
            {"wave": "noise", "t": [r3(beat), r3(3 * beat)], "for": 0.17, "frequency": 1900, "level": [0.17, 0.05, 0]}, {"wave": "sine", "t": [r3(beat), r3(3 * beat)], "for": 0.09, "frequency": [230, 170], "level": [0.12, 0]},
            {"wave": "noise", "t": hats, "for": 0.045, "frequency": 8500, "level": [0.05, 0]}]


def card(lines, w=250, h=30, size=6.4, lean=60):
    """A card in a wooden foot, behind the instrument, leaning back to face the player."""
    c, s, foot = math.cos(math.radians(lean)), math.sin(math.radians(lean)), [0, 0, 10]
    at = lambda up, out: [0, r3(foot[1] + up * c - out * s), r3(foot[2] - 3 + up * s + out * c)]
    shapes = [{"box": [150, 24, 10], "at": [0, 1, 5], "round": 2, "finish": "wood", "color": "#7a4f2c"}, {"box": [w, h, 0.5], "at": at(h / 2 + 1, 0), "turn": [lean, 0, 0], "color": "#f4efe4", "finish": "matte"}]
    for i, t in enumerate(lines):
        shapes.append({"box": [w - 8, size * 1.55, 0.05], "at": at(h / 2 + 1 + ((len(lines) - 1) / 2 - i) * size * 1.9, 0.3), "turn": [lean, 0, 0], "text": t, "color": "#f4efe4", "ink": "#26272b", "ghost": True})
    return {"at": [0, 190, 0], "mass": "160 g", "material": "wood", "shapes": shapes}


def cells(layout, pw, ph):
    """The four corners of every cell of the two rings on the screen, outer ring first, clockwise from the top left, measured from the
    screen's middle with y upwards. drawings/lib/picture.js draws the same cells."""
    (a, b), r, n = layout["band_top"], layout["side_ratio"], layout["cells_per_side"]
    edges = [(pw, ph), (pw - r * a, ph - a), (pw - r * (a + b), ph - a - b)]
    cut = lambda long, across, full_across, full_long: [-long] + [(2 * c / n - 1) * full_long * across / full_across for c in range(1, n)] + [long]
    sides = [lambda t, w, h: (t, h), lambda t, w, h: (w, -t), lambda t, w, h: (-t, -h), lambda t, w, h: (-w, t)]
    rings = []
    for (ow, oh), (iw, ih) in zip(edges, edges[1:]):
        ring = []
        for i, at in enumerate(sides):
            o, u = (cut(ow, oh, ph, pw), cut(iw, ih, ph, pw)) if i % 2 == 0 else (cut(oh, ow, pw, ph), cut(ih, iw, pw, ph))
            ring += [[at(o[c], ow, oh), at(o[c + 1], ow, oh), at(u[c + 1], iw, ih), at(u[c], iw, ih)] for c in range(n)]
        rings.append(ring)
    return rings


def inset(corners, d):
    """A cell with every edge moved inwards."""
    lines = []
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        long = math.hypot(x2 - x1, y2 - y1)
        nx, ny = (y2 - y1) / long * d, -(x2 - x1) / long * d
        lines.append((x1 + nx, y1 + ny, x2 + nx, y2 + ny))
    out = []
    for (a1, b1, a2, b2), (c1, d1, c2, d2) in zip(lines[-1:] + lines[:-1], lines):
        den = (a1 - a2) * (d1 - d2) - (b1 - b2) * (c1 - c2)
        out.append((((a1 * b2 - b1 * a2) * (c1 - c2) - (a1 - a2) * (c1 * d2 - d1 * c2)) / den, ((a1 * b2 - b1 * a2) * (d1 - d2) - (b1 - b2) * (c1 * d2 - d1 * c2)) / den))
    return out


def double_staff(layout, pw, ph):
    """Where things stand in the middle of the screen, from the picture's top left corner: the notes' column, C3 on the bass staff, middle C
    under the treble, the height of the chord's name, and the middle of its numeral. drawings/lib/picture.js draws them there."""
    (a, b), space, size = layout["band_top"], layout["staff_space"], layout["fonts"]
    x, y = layout["side_ratio"] * (a + b) + layout["line"] / 2, a + b + layout["line"] / 2
    start, width = x + 0.7, 2 * (pw - x) - 1.4
    treble = y + 0.4 + 0.73 * size["name"] + 1.5 * space + 0.15 + 2 * space                            # its middle line
    return {"column": start + 0.6 * width, "c3": treble + 7.5 * space, "c4": treble + 3 * space, "name": y + 0.4 + 0.365 * size["name"],
            "numeral": (start + 4.3 * space + 2.4, treble + 2.35 * space + 0.365 * size["numeral"])}


def table(event, values, base=0):
    return " + ".join(f"{v - base} * is({event}, {i})" for i, v in enumerate(values) if v - base) or "0"


def four(now, c):
    """One of a row of four, with one pair that may be on together. Pressing a lit one turns it off."""
    return f"if(is({now}, 5), if(is({c}, 2), 3, if(is({c}, 3), 2, {c})), if(is({now}, {c}), 0, if(is({now} * {c}, 6), 5, {c})))"


def fill(below, octave, used, fifth, late):
    """The nearest note of the chord that is not in it yet, a third or more below the last. The third goes in before a ninth or an eleventh
    that would crowd it out. When all are in, or the next would crowd the root, the fifth fills the gap."""
    gap, first = (3, 48) if octave == 12 else (2, 32)
    has = lambda i: "max(" + ", ".join(f"is(mod({u} - root - {i}, {octave}), 0)" for u in used) + ", 0)"

    def far(i):
        d = f"mod({below} - root - {i}, {octave})"
        return f"17 * {d} + 1600 * max({has(i)}, {below} - {d} < root + {gap})" + (f" + {first} * {late[i]} * not({has('i3')})" if i in late else "")
    return (f"{below} - mod(min(" + ", ".join(far(i) for i in ("i3", "i5", "i7", "i9")) + f", 800 + mod({below} - root - {fifth}, {octave})), 16)").replace(" ", "")


def named(steps, label):
    steps = [dict(x) for x in steps]
    steps[0]["button"] = label
    return steps


def page(s):
    face, keys, colours, layout, h = s["face"], s["keys"], s["colours"], s["screen"]["layout"], s["hood"]
    chords, white = colours["chords"], colours["now"]
    # ---------------------------------------------------------------- the places, from the spec
    left = -s["body"]["metal_width"] / 2
    whites, sharps, eight = face["front_row"]["naturals_x"], face["front_row"]["sharps_x"], face["eight"]
    x0, wide, near, row = whites[0], keys["white_pitch"], face["front_row"]["switch_y"], keys["row_pitch"]
    far = near + row
    tops, cap, foot, above = face["heights"], keys["cap_top"], keys["cap_foot"], keys["sharp_above_naturals"]
    plate = r3(tops["front_naturals"] - cap)            # the lights of a key are drawn from here up, so they stretch to a sharp's height
    line_w, line_long = keys["light_line"]
    front = -face["switch_in_cap"]
    # A sharp's line is shorter and stands higher: the same lamp, stretched from the switch outwards, then moved.
    long, tall = keys["sharp_line"] / line_long, above / (cap - foot)
    back, up = r3(face["sharps_switch_further_back"] + keys["sharp_middle"] - keys["sharp"][1] / 2 - front * long), r3(cap + above - cap * tall)
    in_two, in_three = r3((x0 + wide / 2) - sharps[0]), r3((whites[3] + wide / 2 - sharps[2]) / 2)     # how far the sharps lean from the middle
    col, step8 = eight["columns_x"][0], r3(eight["columns_x"][1] - eight["columns_x"][0])
    knob_x, slope = face["knobs"]["x"], face["knobs"]["up_the_slope"]
    knob_step, strip, press_knob = face["knobs"]["pitch"], face["strip"], -s["knobs"]["press"]
    light = strip["pitch"]
    hood = lambda x, up_the_slope, off: {"on": "hood_face", "at": [x, up_the_slope, r3(off)]}
    pw, ph = (v / 2 for v in s["screen"]["panel"]["picture_size"])
    shown = h["board_under"]                            # the screen's picture lies here, under the hood's face

    # ---------------------------------------------------------------- lights that move
    def lamp(colour):
        return {"on": "design", "at": [0, 0, 0], "shapes": ghost({"box": [line_w, line_long, 0.05], "at": [0, front + line_long / 2, r3(cap + 0.075)], "finish": "glow", "color": colour},
                                                                 {"box": [line_w, 0.05, r3(cap - foot - 0.1)], "at": [0, r3(front - 0.075), r3((cap + foot) / 2 + 0.05)], "finish": "glow", "color": colour})}

    # One lamp for each row of the eight, since a scene has room for few. It is two lines side by side, for one finger on a seam, and
    # between them a strip that lies just under the caps. Drawn narrower and flat, the three close up into one key's line.
    one_line = r3(eight["line"][0] / (eight["line"][0] + step8))

    def kind_lamp(y, side):
        (w, d), half = eight["line"], step8 / 2
        lines = [{"box": [w, d, 0.04], "at": [x, 0, 0], "finish": "glow", "color": chords} for x in (r3(-half), r3(half))] + [{"box": [r3(step8 - w + 0.4), d, 0.04], "at": [0, 0, -0.5], "finish": "glow", "color": chords}]
        return {"on": "design", "at": [r3(sum(eight["columns_x"][1:3]) / 2), r3(y + side * s["key_switch"]["light_at"]), r3(tops["front_naturals"] + 0.08)], "shapes": ghost(*lines)}

    outer, inner = cells(layout, pw, ph)
    mark = r3((layout["band_top"][0] - layout["line"]) / 2 - 0.15)
    staff = double_staff(layout, pw, ph)
    props = {
        "root_light": lamp(white), "top_light": lamp(white), "in_one": lamp(chords), "in_two": lamp(chords), "in_three": lamp(chords), "kind_near": kind_lamp(eight["rows_y"][0], 1), "kind_far": kind_lamp(eight["rows_y"][1], -1),
        "here": dict(hood(0, slope, shown + 0.17), shapes=ghost(*[{"box": b, "at": a, "finish": "glow", "color": white} for b, a in (([5.1, 0.3, 0.05], [0, mark, 0]), ([5.1, 0.3, 0.05], [0, -mark, 0]), ([0.3, r3(2 * mark - 0.3), 0.05], [2.4, 0, 0]), ([0.3, r3(2 * mark - 0.3), 0.05], [-2.4, 0, 0]))])),
        # The cell that the picture shows white, as it looks when another chord sounds.
        "am_cell": dict(hood(0, slope, shown + 0.1), shapes=ghost({"prism": [[r3(x), r3(y)] for x, y in inset(inner[1], layout["line"] / 2)], "width": 0.015, "turn": [-90, 0, 0], "finish": "glow", "color": layout["function_colours"]["ii"]})),
        "headphones": {"model": "headphones", "at": [s["body"]["width"] / 2 + 119, 60, 0], "turn": [0, 0, -25]},
    }
    # ---------------------------------------------------------------- where a pressed key is
    # Lines just above the keys: where the pointer crosses one says which key a click is on.
    over = lambda y, top: {"distance": ["design", left, y, r3(top + 1.4)], "toward": [1, 0, 0], "reach": -2 * left, "pointer": True}
    sensors = {"tap": {"touch": "design"}, "fs": {"touch": "front_sharps"}, "bs": {"touch": "back_sharps"},
               "fa": over(near - 11, tops["front_naturals"]), "fb": over(near + 3, tops["front_naturals"]), "fc": over(eight["rows_y"][1] - 2, tops["front_sharps"]),
               "ba": over(far - 9, tops["back_naturals"]), "bb": over(far + 4, tops["back_naturals"]), "bc": over(far + face["sharps_switch_further_back"] - 0.5, tops["back_sharps"])}
    miss = f"{-2 * left - 1:g} mm"
    find = {"new": "(held(tap > 0) > 0.015 s) * not(done)", "back": f"(min(ba, bb, bc) < {miss}) * not(fs > 0)", "px": "if(back, min(ba, bb, bc), min(fa, fb, fc))", "front": f"not(back) * (px < {miss})",
            "sharp": "max(fs, bs) > 0", "w": f"clamp(floor(px / {wide} mm), 0, 11)", "b": f"round(px / {wide} mm)"}
    first8 = f"{r3(col - left - step8 / 2)} mm"
    which8 = f"if(px > {first8}, {FIRST_EIGHT} + clamp(floor((px - {first8}) / {step8} mm), 0, 3) + 4 * (fc < {miss}), -1)"
    front_end = f"{r3(whites[-1] - left + wide / 2 + 0.5)} mm"
    glows = [f"{k['key']}_glow" for group in H.lit(s)[:2] for k in group]
    hidden = [{"t": 0, "for": 0.01, "change": n, "opacity": 0, "shift": [0, 0, -8]} for n in [*glows, "kind_glows", "picture.sounding", "picture.staff", "picture.numeral", "beat_now", *(r["file"] for r in H.rings(s)), "halo_mic"]]
    # Which of the eight are lit: 1 to 4 is one of the row, 5 its second and third together.
    row4 = lambda which, c: {"change": f"kind_{which}", "opacity": f"{c} > 0", "shift": [f"if(is({c}, 5), 0, ({c} - 2.5) * {step8} mm)", 0, 0], "scale": [f"if(is({c}, 5), 1, {one_line})", 1, f"if(is({c}, 5), 1, 0.05)"]}
    # The two rings round the screen: the middle of each cell, counted from C at the top, clockwise. "turned" says how far round.
    middles = [[[r3(sum(p[i] for p in ring[(k + 1) % 12]) / 4) for k in range(12)] for i in (0, 1)] for ring in (outer, inner)]
    ring_at = lambda i: "if(low3, " + ", ".join(" + ".join(f"{v} mm * is(turned, {k})" for k, v in enumerate(middles[r][i]) if v) for r in (1, 0)) + ")"
    here = {"change": "here", "shift": [ring_at(0), ring_at(1), 0]}
    up_again = lambda name: f"joint of {name} over {-keys['travel'] / 10:g} mm"
    # A line just above the knobs, square to the hood: where a click crosses it says which knob is meant.
    c, z = math.cos(math.radians(h["slope_degrees"])), math.sin(math.radians(h["slope_degrees"]))
    above_the_knobs = [r3(h["origin"][0] + slope * c - 14 * z), r3(h["origin"][1] + slope * z + 14 * c)]
    scale = lambda black: [1, f"1 + {r3(long - 1)} * {black}", f"1 + {r3(tall - 1)} * {black}"]
    press_to = -keys["travel"]
    finger = lambda t, name, hold: {"t": r3(t), "for": 0.07, "drive": name, "to": press_to, "hand": False, "hold": r3(hold)}

    def place(x, black, back_row, down):
        return {"shift": [x, f"{near} mm + {back} mm * {black} + {row} mm * {back_row}", f"{plate} mm + {up} mm * {black} + {keys['step_between_rows']} mm * {back_row} - {down}"], "scale": scale(black)}

    def at_half_step(v, down="0 mm"):
        w = "w" + v
        black, n = f"(2 * {w} - 2 * floor({w}))", f"mod({v}, 12)"
        return place(f"{x0} mm + {wide} mm * {w} + {7 * wide} mm * ({v} > 23) + {black} * if({n} < 5, ({n} - 2) * {in_two} mm, ({n} - 8) * {in_three} mm)", black, f"({v} > 11)", down)

    def at_step_of_g(v, down="0 mm"):
        q, black = f"({v} - 7 * ({v} > 6))", f"is(mod({v}, 7), 3)"
        return place(f"{x0} mm + {wide} mm * {q} + {r3(sharps[2] - whites[3])} mm * {black}", black, f"({v} > 6)", down)

    def lights(place, on, inside):
        gone = lambda c: f"30 mm * not({c})"
        out = [dict({"change": "root_light", "opacity": on}, **place("root", gone(on))), dict({"change": "top_light", "opacity": on}, **place("top", gone(on)))]
        return out + [dict({"change": n, "opacity": inside.format(v=v)}, **place(v, gone(inside.format(v=v)))) for n, v in (("in_one", "xa"), ("in_two", "xb"), ("in_three", "xc"))]

    # ================================================================ scene 1: play a chord
    # beat, root, top, near row (1 Maj, 2 Min, 3 Sus, 4 Dim, 5 Min and Sus), far row (1 M7, 2 7, 3 9, 4 6, 5 7 and 9)
    song = [(0, 9, 26, 5, 5), (2, 9, 28, 5, 5), (3, 9, 24, 5, 5), (4, 2, 28, 1, 5), (6, 2, 30, 1, 5), (7, 2, 26, 1, 5), (8, 7, 26, 1, 1), (10, 7, 23, 1, 1), (11, 7, 21, 1, 1), (12, 0, 23, 1, 1),
            (14, 0, 28, 1, 1), (15, 0, 26, 1, 1), (16, 4, 30, 2, 5), (18, 4, 31, 2, 5), (19, 4, 26, 2, 5), (20, 9, 26, 5, 5)]
    beat1 = 0.55
    end1 = 24 * beat1
    count = " + ".join(f"(held(song > 0) > {r3(b * beat1)} s)" for b, *_ in song[1:])
    fifth, late = "(7 - is(nk, 4))", {"i5": "is(nk, 5)", "i9": "(fk > 2)"}
    one = find | {
        "k": "if(sharp, 2 * b - 1 - (b > 3) - (b > 7) - (b > 10), 2 * w - (w > 2) - (w > 6) - (w > 9))",
        "key": f"if(new, if(back, 12 + k, if(front, if(px < {front_end}, k, {which8}), -1)), -1)", "hit": "key >= 0", "done": "(tap > 0) * max(done, hit)",
        "ev": f"if(song > 0, {count}, -1)", "cue": "(ev >= 0) * not(is(ev, pev))", "pev": "ev", "go": "max(go, hit, cue)",
        "hr": "hit * (key < 12)", "ht": "hit * (key > 11) * (key < 32)", "hn": "hit * (key > 39) * (key < 44)", "hf": "hit * (key > 43)",
        "root": f"if(time < 0.05 s, 9, if(cue, {table('ev', [x[1] for x in song])}, if(hr, key, root)))",
        "top": f"if(time < 0.05 s, 26, if(cue, 20 + {table('ev', [x[2] for x in song], 20)}, if(ht, key, top)))",
        "nk": f"if(time < 0.05 s, 5, if(cue, {table('ev', [x[3] for x in song])}, if(hn, {four('nk', '(key - 39)')}, nk)))",
        "fk": f"if(time < 0.05 s, 5, if(cue, {table('ev', [x[4] for x in song])}, if(hf, {four('fk', '(key - 43)')}, fk)))",
        "kind": "max(nk, fk) > 0", "low3": "max(is(nk, 2), is(nk, 4), is(nk, 5))",
        "i3": "if(is(nk, 3), 5, if(low3, 3, 4))", "i5": "if(is(nk, 5), 5, if(is(fk, 5), i3, if(is(nk, 4), 6, 7)))",
        "i7": "if(is(fk, 1), 11, if(max(is(fk, 2), is(fk, 5)), 10, if(is(fk, 4), 9, i3)))", "i9": "if(max(is(fk, 3), is(fk, 5)), 2, i3)",
        "xa": fill("(top - 3)", 12, ["top"], fifth, late), "xb": fill("(xa - 3)", 12, ["top", "xa"], fifth, late), "xc": fill("(xb - 3)", 12, ["top", "xa", "xb"], fifth, late),
        "strike": "kind * max(hr, hn, hf, not(is(root, pr)) * cue, (age > 1.3 s) * max(ht, cue))", "age": "since(strike)", "pr": "root", "again": "if(hr + ht > 0, key, if(cue, top, -9))",
        "turned": "mod(7 * root - 3 * low3, 12)"}
    for v in ("root", "top", "xa", "xb", "xc"):
        one["w" + v] = f"(mod({v}, 12) + (mod({v}, 12) > 4)) / 2"                     # whole on a white key, half on a sharp
    down = f"{r3(keys['travel'] - 0.1)} mm * (ev >= 0)"
    out1 = [dict({"change": "root_light"}, **at_half_step("root", down)), dict({"change": "top_light"}, **at_half_step("top", down))]
    out1 += [dict({"change": n, "opacity": f"kind * ({v} > root + 2)"}, **at_half_step(v, f"30 mm * not(kind * ({v} > root + 2))")) for n, v in (("in_one", "xa"), ("in_two", "xb"), ("in_three", "xc"))]
    out1 += [row4("near", "nk"), row4("far", "fk"), here]
    out1 += [{"sound": f"n{k}", "when": f"go * not(strike) * not(is(again, {k})) * max(is(root, {k}), is(top, {k}), kind * ({k} > root + 2) * max(is(xa, {k}), is(xb, {k}), is(xc, {k})))"} for k in range(32)]
    steps1 = hidden + [{"t": 0.3, "for": 0.01, "set": "song", "to": 0, "button": "Play it for me"}, {"t": 0.4, "for": 0.01, "set": "song", "to": 1}]
    for i, (b, root, top, *_) in enumerate(song):
        after = song[i + 1:]
        if i == 0 or song[i - 1][1] != root:
            steps1.append(finger(0.4 + b * beat1, joint(root), (next((x[0] for x in after if x[1] != root), 24) - b) * beat1 - 0.2))
        steps1.append(finger(0.4 + b * beat1, joint(top), ((after[0][0] if after else 24) - b) * beat1 - 0.2))
    steps1.append({"t": r3(0.4 + end1), "for": 0.01, "set": "song", "to": 0})
    scene1 = {"title": "Play a chord", "duration": r3(end1 + 2), "expect": [up_again("a3")], "steps": steps1, "electronics": {"loop": one, "outputs": out1},
              "props": {"card": card(["Click a key in the front row: the root.   Then one in the back row: the top note.", "It plays the notes between.   The eight on the right pick the kind of chord."])}}

    # ================================================================ scene 2: build a loop, in G
    beat = 0.6                                                                          # 100 a minute
    kx = lambda i: r3(knob_x[i] - left)
    late2 = {"i9": "(fk > 2)"}
    digit = lambda m, i: f"mod(floor({m} / 1024 ^ {i}), 1024)"
    two = find | {
        "q": "if(sharp, b - is(mod(b, 7), 4), w)",
        "nob": f"if(kn > 0, if(kx < {-left:g} mm, round((kx - {kx(0)} mm) / {knob_step} mm) + 1, round((kx - {kx(4)} mm) / {knob_step} mm) + 5), 0)",
        "ev": "", "code": "", "pev": "",                                                # the demonstration's events, filled in below
        "key": f"if(code > 0, code - 1, if(new, if(nob > 0, 50 + nob, if(back, 7 + q, if(front, if(px < {front_end}, min(q, 6), {which8}), -1))), -1))",
        "hit": "key >= 0", "done": "(tap > 0) * max(done, hit * (code < 1))", "run": "max(run, hit) * not(is(key, 98))", "beat": f"held(run) / {beat} s", "tick": "rose(run * (mod(beat, 1) < 0.5))",
        "drums": "if(hit * is(key, 51), not(drums), drums) * not(is(key, 98))", "bass": "if(hit * is(key, 52), not(bass), bass) * not(is(key, 98))", "arp": "if(hit * is(key, 55), not(arp), arp) * not(is(key, 98))",
        "fresh": "max(ma, mb, mc, md) > 0", "kept": "if(hit * is(key, 53), if(is(kept, 1), 2, if(is(kept, 2), 1, fresh)), kept) * not(is(key, 98))",
        # The loop's memory: 16 beats, four to a line, each holding one chord as a number.
        "cell": "floor(mod(beat, 16))", "four": "if(is(floor(cell / 4), 0), ma, if(is(floor(cell / 4), 1), mb, if(is(floor(cell / 4), 2), mc, md)))", "mine": f"max(tick, hit * is(key, 53)) * is(kept, 1) * {digit('four', 'mod(cell, 4)')}",
        "hr": "hit * (key < 7)", "ht": "hit * (key > 6) * (key < 19)", "hf": "hit * (key > 43) * (key < 48)",
        "root": "if(time < 0.05 s, 5, if(mine > 0, mod(mine - 1, 7), if(hr, key, root)))", "top": "if(time < 0.05 s, 14, if(mine > 0, 7 + mod(floor((mine - 1) / 7), 12), if(ht, key, top)))",
        "fk": f"if(time < 0.05 s, 2, if(mine > 0, mod(floor((mine - 1) / 84), 6), if(hf, {four('fk', '(key - 43)')}, fk)))", "sus": "if(mine > 0, mine > 504, if(hit * (key > 39) * (key < 44), is(key, 42) * not(sus), sus))",
        "low3": "max(is(root, 2), is(root, 3), is(root, 5), is(root, 6))", "nk": "if(sus, 3, if(is(root, 3), 4, 1 + low3))",
        "i3": "if(sus, 3, 2)", "i5": "if(is(fk, 5), i3, 4)", "i7": "if(is(fk, 4), 5, if(max(is(fk, 0), is(fk, 3)), i3, 6))", "i9": "if(max(is(fk, 3), is(fk, 5)), 1, i3)",
        "xa": fill("(top - 2)", 7, ["top"], 4, late2), "xb": fill("(xa - 2)", 7, ["top", "xa"], 4, late2), "xc": fill("(xb - 2)", 7, ["top", "xa", "xb"], 4, late2),
        "play": "max(hr, ht, hf, hit * (key > 39) * (key < 44))", "go": "max(go, play, mine > 0)",
        "strike": "max(play - ht, not(is(root, pr)) * (mine > 0), (age > 1.2 s) * max(ht, mine > 0))", "age": "since(strike)", "pr": "root",
        # A press goes to the nearest beat. A beat that was not played this time round is wiped a beat and a half later, so whoever keeps the pass can be a little late.
        "near": "mod(round(beat), 16)", "turn": "rose(run * (mod(beat + 0.5, 1) < 0.5))", "was2": "if(turn, was1, was2)", "was1": "if(turn, was0, was1)", "was0": "max(play, was0 * not(turn))",
        "slot": "if(play, near, mod(near - 2, 16))", "put": "run * is(kept, 0) * max(play, not(was2))", "what": "play * (1 + root + 7 * (top - 7) + 84 * fk + 504 * sus)"}
    for i, m in enumerate(("ma", "mb", "mc", "md")):
        two[m] = f"not(is(key, 98)) * ({m} + put * is(floor(slot / 4), {i}) * (what - {digit(m, 'mod(slot, 4)')}) * 1024 ^ mod(slot, 4))"
    two |= {"low": "bass * tick * max(is(mod(cell, 4), 0), is(mod(cell, 4), 3)) + bass * rose(mod(beat, 4) > 1.55)", "next": "arp * rose(run * (mod(2 * beat, 1) < 0.5)) * (1 + mod(floor(2 * beat), 4))",
            "again": "if(ht, key, if(mine > 0, top, if(next > 0, if(is(next, 1), xc, if(is(next, 2), xb, if(is(next, 3), xa, top))), -9)))"}
    two["turned"] = in_g_turned = "mod(7 * (2 * root - (root > 3)) - 3 * low3, 12)"
    out2 = lights(at_step_of_g, "go", "go * ({v} > root + 1)") + [row4("near", "nk"), row4("far", "fk"), here]

    # The rings: windows in groups of four, a thin wall between two windows and a thicker one between two groups.
    windows, (ring_in, ring_out), (thin, thick), (rim_in, rim_out) = (s["knobs"][k] for k in ("windows", "ring_from_centre", "walls", "rim"))
    one_window, middle = 360 / windows, (ring_in + ring_out) / 2
    arc = 2 * math.pi * middle / windows

    def ring(x, colour):
        shapes = []
        for i in range(windows):
            a = one_window * (i + 0.5)
            shapes.append({"box": [r3(arc - (thin if i % 4 in (1, 2) else (thin + thick) / 2) - 0.3), r3(ring_out - ring_in - 0.2), 0.2], "at": [r3(middle * math.sin(math.radians(a))), r3(middle * math.cos(math.radians(a))), 0], "turn": [0, 0, -a], "finish": "glow", "color": colour})
        return dict(hood(x, slope, h["mask_top"] - 0.1), opacity=0, shapes=ghost(*shapes))
    props2 = {}
    for n, kind in ((1, "drums"), (2, "bass"), (3, "chords"), (5, "lead")):
        props2[f"ring_{n}"] = ring(knob_x[n - 1], dim(colours[kind], s["knobs"]["dim"]["to_come"] / 100))
        props2[f"dot_{n}"] = dict(hood(knob_x[n - 1], slope, h["mask_top"] + 0.03), opacity=0, shapes=ghost({"box": [2.6, 2.6, 0.12], "round": 0.05, "finish": "glow", "color": colours[kind]}))
    rim = [r3(rim_in + 0.05), r3(rim_out + 0.15)]
    props2["halo"] = dict(hood(knob_x[2], slope, h["face_top"] + 0.1), shapes=ghost({"lathe": [[rim[0], 0], [rim[1], 0], [rim[1], 0.12], [rim[0], 0.12], [rim[0], 0]], "finish": "glow", "color": chords}))
    props2["now"] = dict(hood(strip["first_x"], strip["up_the_slope"], h["mask_top"]), opacity=0, shapes=ghost({"cylinder": [2.3, 0.2], "finish": "glow", "color": white}))
    a = f"{one_window:g} deg * (cell + 0.5)"
    round_the_ring = [f"{r3(middle)} mm * sin({a})", f"{r3(middle)} mm * cos({a})", 0]
    for n, on in ((1, "drums"), (2, "bass"), (5, "arp")):
        out2 += [{"change": f"ring_{n}", "opacity": on}, {"change": f"dot_{n}", "opacity": f"{on} * run", "shift": round_the_ring}]
    out2 += [{"change": "ring_3", "opacity": "kept > 0"}, {"change": "dot_3", "opacity": "is(kept, 1)", "shift": round_the_ring},
             {"change": "halo", "shift": [f"if(kept > 0, {knob_step} mm, 0)", 0, 0], "color": chords}, {"change": "halo", "when": "is(kept, 0) * fresh * run", "shift": [0, 0, 0], "color": colours["keep"]},
             {"change": "now", "opacity": "run", "shift": [f"{light:.4f} mm * mod(floor(beat), 4) + {5 * light:.4f} mm * mod(floor(beat / 4), 16)", 0, 0]},      # four beats, then a dark light for the bar line
             {"sound": "beat", "when": "drums * tick * is(mod(floor(beat), 4), 0)"}]
    for q in range(19):
        held = f"go * max(is(root, {q}), is(top, {q}), ({q} > root + 1) * max(is(xa, {q}), is(xb, {q}), is(xc, {q})))"
        out2.append({"sound": f"g{q}", "when": f"not(strike) * not(is(again, {q})) * " + (f"not(low * is(root, {q})) * max({held}, bass * is(root, {q}))" if q < 7 else held)})
    events, moves = [(0.02, 99)], []                                                    # 99: a fresh start
    when = lambda n: 0.1 + n * beat

    def click(t, n):
        events.append((t, 51 + n))
        moves.append({"t": r3(t), "for": 0.06, "drive": f"knob_{n}.z", "to": press_knob, "hand": False, "hold": 0.12})

    def play(t, q, up):
        events.append((t, q + 1))
        moves.append(finger(t, joint_in_g(q), up - t - 0.1))
    click(when(0), 1)                                                                   # drums, and the clock starts here
    click(when(4) - 0.16, 2)                                                            # the bass joins with the first chord
    tune = [(4, 5, 14), (6, None, 15), (7, None, 16), (8, 1, 15), (10, None, 13), (12, 4, 13), (14, None, 12), (15, None, 13), (16, 0, 16), (18, None, 15)]       # Am7, D7, Gmaj7, Cmaj7, a tune on top
    for i, (b, root, top) in enumerate(tune):
        if root is not None:
            play(when(b) - 0.1, root, when(next((x[0] for x in tune[i + 1:] if x[1] is not None), 19.6)) - 0.2)
        play(when(b) + 0.02, top, when(tune[i + 1][0] if i + 1 < len(tune) else 19.6) - 0.1)
    click(when(19.8), 3)                                                                # keep it
    click(when(24) - 0.05, 5)                                                           # the arpeggio
    for b, top, long_ in [(30, 18, 1.6), (32, 17, 1.6), (34, 16, .8), (35, 17, 1.6), (38, 15, 1.6), (40, 16, 3)]:
        play(when(b) + 0.02, top, when(b + long_) - 0.1)
    events.sort()
    two["ev"] = "if(song > 0, " + " + ".join(f"(held(song > 0) > {r3(t)} s)" for t, _ in events) + ", 0)"
    two["code"] = "max(if(is(ev, pev), 0, " + " + ".join(f"{c} * is(ev, {i + 1})" for i, (_, c) in enumerate(events)) + "), " + ", ".join(f"{51 + n} * (p{n} > 0.5)" for n in (1, 2, 3, 5)) + ")"
    two["pev"] = "ev"
    t0 = 0.4
    demo = [{"t": t0 - 0.1, "for": 0.01, "set": "song", "to": 0}, {"t": t0, "for": 0.01, "set": "song", "to": 1}] + [dict(m, t=r3(m["t"] + t0)) for m in sorted(moves, key=lambda m: m["t"])]
    push = lambda t, n: [{"t": r3(t), "for": 0.06, "drive": f"knob_{n}.z", "to": press_knob, "hand": False, "hold": 0.12}, {"t": r3(t), "for": 0.01, "set": f"p{n}", "to": 1}, {"t": r3(t + 0.1), "for": 0.01, "set": f"p{n}", "to": 0}]
    steps2 = hidden + [{"t": 0, "for": 0.01, "change": "halo_chords", "opacity": 0, "shift": [0, 0, -12]}] + named(demo, "Play it for me")
    for t, n, label in ((27.4, 1, "Drums"), (27.9, 2, "Bass"), (28.4, 3, "Keep what I played"), (28.9, 5, "Arpeggio")):
        steps2 += named(push(t, n), label)
    in_g = {f"g{q}": piano(pitch(half_steps(q)), 0.086 - 0.0016 * q, low=q < 7) for q in range(19)} | {"beat": drums(beat)}
    scene2 = {"title": "Build a loop", "duration": 30, "expect": [up_again("a3"), f"joint of knob_3.z over {press_knob / 3:g} mm"], "steps": steps2, "sounds": in_g,
              "electronics": {"sensors": {"kn": {"touch": "knobs"}, "kx": {"distance": ["design", left, *above_the_knobs], "toward": [1, 0, 0], "reach": -2 * left, "pointer": True}}, "loop": two, "outputs": out2},
              "props": props2 | {"card": card(["Click the first knob: drums.   The second: a bass that follows you.", "Play chords, then click the third knob: it keeps your last four bars."])}}

    # ================================================================ scene 3: read the screen, in G
    three = find | {
        "q": two["q"], "ev": "", "code": "", "pev": "",
        "key": f"if(code > 0, code - 1, if(new, if(back, 7 + q, if(front, if(px < {front_end}, min(q, 6), {which8}), -1)), -1))", "hit": "key >= 0", "done": "(tap > 0) * max(done, hit * (code < 1))",
        "hr": "hit * (key < 7)", "ht": "hit * (key > 6) * (key < 19)", "hn": "hit * (key > 39) * (key < 44)", "hf": "hit * (key > 43) * (key < 48)",
        "root": "if(time < 0.05 s, 5, if(hr, key, root))", "top": "if(time < 0.05 s, 15, if(ht, key, top))", "fk": f"if(time < 0.05 s, 2, if(hf, {four('fk', '(key - 43)')}, fk))", "go": "max(go, hr, ht, hn, hf)", "low3": two["low3"], "turned": in_g_turned,
        "i3": "2", "i5": "if(is(fk, 5), 2, 4)", "i7": "if(is(fk, 4), 5, if(max(is(fk, 0), is(fk, 3)), 2, 6))", "i9": "if(max(is(fk, 3), is(fk, 5)), 1, 2)", "xa": two["xa"], "xb": two["xb"], "xc": two["xc"],
        "strike": "max(hr, hn, hf, (age > 1.3 s) * ht)", "age": "since(strike)", "again": "if(hr + ht > 0, key, -9)", "n": "if(max(is(fk, 3), is(fk, 5)), 9, if(is(fk, 4), 6, 7))"}
    # Places on the screen's picture, in millimetres from its top left corner.
    sx, sy = (lambda x: r3(x - pw)), (lambda y: r3(slope + ph - y))
    space = layout["staff_space"]
    oval = []
    for i in range(15):
        t = 2 * math.pi * i / 14
        a_, b_, c_, d_ = 0.66 * space * math.cos(t), 0.46 * space * math.sin(t), math.cos(math.radians(18)), math.sin(math.radians(18))
        oval.append([r3(a_ * c_ - b_ * d_), r3(a_ * d_ + b_ * c_), 0])
    heads = {"head_root": "root", "head_top": "top", "head_one": "xa", "head_two": "xb", "head_three": "xc"}
    props3 = {n: dict(hood(sx(staff["column"]), sy(staff["c3"]), shown + 0.2), opacity=0, shapes=ghost({"tube": oval, "d": r3(0.21 * space), "finish": "glow", "color": white})) for n in heads}
    props3["ledger"] = dict(hood(sx(staff["column"]), sy(staff["c4"]), shown + 0.14), opacity=0, shapes=ghost({"box": [r3(2 * space), 0.13, 0.04], "finish": "glow", "color": layout["colours"]["staff"]}))
    ground = layout["colours"]["middle"]
    word = lambda t, x, y, w, h, ink=white: {"box": [w, h, 0.02], "at": [sx(x), r3(ph - y), 0], "text": t, "color": ground, "ink": ink}
    size = layout["fonts"]["name"]
    for i, (name, numeral) in enumerate(CHORDS_IN_G):   # the name ends a little right of the middle, and the 6, 7 or 9 stands behind it
        props3[f"name_{i}"] = dict(hood(0, slope, shown + 0.15), opacity=0, shapes=ghost(word(name, pw + 2 - WIDTH_OF[name] / 2, staff["name"], WIDTH_OF[name], size), word(numeral, *staff["numeral"], 5, 2.9, layout["colours"]["numeral"])))
    props3["number"] = dict(hood(sx(pw + 3.5), sy(staff["name"]), shown + 0.15), shapes=ghost({"box": [2.6, size, 0.02], "color": ground, "ink": white}))
    out3 = lights(at_step_of_g, "go", "go * ({v} > root + 1)") + [row4("far", "fk"), here]
    for n, v in heads.items():
        on = "go" if v in ("root", "top") else f"go * ({v} > root + 1)"
        out3.append({"change": n, "opacity": on, "shift": [0, f"{space / 2:g} mm * {v} + {space:g} mm * ({v} > 6)", f"-6 mm * not({on})"]})
    middle_c = "go * max(is(top, 7), is(xa, 7), is(xb, 7), is(xc, 7))"
    out3.append({"change": "ledger", "opacity": middle_c, "shift": [0, 0, f"-6 mm * not({middle_c})"]})
    out3 += [{"change": f"name_{i}", "opacity": f"go * is(root, {i})", "shift": [0, 0, f"-6 mm * not(go * is(root, {i}))"]} for i in range(7)] + [{"screen": "number", "when": "go * fk", "text": "{n}"}]
    out3 += [{"sound": f"g{q}", "when": f"go * not(strike) * not(is(again, {q})) * max(is(root, {q}), is(top, {q}), ({q} > root + 1) * max(is(xa, {q}), is(xb, {q}), is(xc, {q})))"} for q in range(19)]
    events, moves, each = [], [], 0.58                                                  # once round the circle of fifths, each root with two top notes
    for i, (root, first, second) in enumerate([(5, 14, 13), (1, 12, 14), (4, 13, 15), (0, 16, 15), (3, 14, 16), (6, 15, 12), (2, 13, 11), (5, 12, 14), (1, 13, 12), (4, 11, None)]):
        t = 4 * i * each
        events += [(t + 0.02, root + 1), (t + 0.05, first + 1)]
        moves += [finger(t, joint_in_g(root), 4 * each - 0.25), finger(t + 0.03, joint_in_g(first), 2 * each - 0.2)]
        if second:
            events.append((t + 2 * each, second + 1))
            moves.append(finger(t + 2 * each, joint_in_g(second), 2 * each - 0.2))
    three["ev"] = "if(song > 0, " + " + ".join(f"(held(song > 0) > {r3(t)} s)" for t, _ in events) + ", 0)"
    three["code"] = "if(is(ev, pev), 0, " + " + ".join(f"{c} * is(ev, {i + 1})" for i, (_, c) in enumerate(events)) + ")"
    three["pev"] = "ev"
    steps3 = [x for x in hidden if x["change"] != "picture.staff"] + named([{"t": 0.3, "for": 0.01, "set": "song", "to": 0}, {"t": 0.4, "for": 0.01, "set": "song", "to": 1}] + [dict(m, t=r3(m["t"] + 0.4)) for m in sorted(moves, key=lambda m: m["t"])], "Walk round the circle")
    scene3 = {"title": "Read the screen", "duration": r3(0.4 + 40 * each + 1.5), "expect": [up_again("a3")], "steps": steps3, "sounds": in_g, "camera": {"from": [0, 54], "at": ["design", 0, 92, 18], "span": 300}, "electronics": {"loop": three, "outputs": out3},
              "props": props3 | {"kind_near": None} | {"card": card(["In the key of G, every root brings its own chord.", "White on the border: where it sits on the circle of fifths.   The middle writes it down."])}}

    longest = max(len(str(v)) for loop in (one, two, three) for v in loop.values())
    if longest >= 1000:
        raise SystemExit(f"a formula of the playing page is {longest} characters long: the page takes 1,000")
    # ================================================================ the instrument as it stands here
    newtons = [g * 0.00980665 for g in keys["press"]]                                   # at the top of the travel and at the bottom
    rate = (newtons[1] - newtons[0]) / keys["travel"]
    whites_, sharps_, eight_ = H.keys(s)
    moving = [k["key"] for k in whites_ + sharps_ + eight_]
    joints = {j: {"spring": f"{rate:.4f} N/mm", "rest": r3(newtons[0] / rate), "damping": "0.0012 N·s/mm"} for j in moving}
    joints |= {"turn.z": {"spring": "3 N/mm", "rest": 1, "damping": "0.02 N·s/mm"}, "turn": {"damping": "0.0004 N·m·s/deg"}}
    for i in range(1, len(knob_x) + 1):
        joints |= {f"knob_{i}.z": {"spring": "6 N/mm", "rest": 0.4, "damping": "0.02 N·s/mm"}, f"knob_{i}": {"damping": "0.0004 N·m·s/deg"}}
    # What moves, or takes a moving part in: the hand's push goes through the first, and these may pass one another.
    passes = sorted({k["cap"].split("[")[0] for k in whites_ + sharps_}) + ["stems", "magnets", "tabs", "lines", "sharp_lines", "tab_lines", "wires", "knobs", "wheel", "hub", "knob_magnets", "knob_washers", "clip", "wheel_art",
                                                                          *(f"word_{k['key']}" for k in eight_)]
    tab = {"title": "Try it", "about": "Play chords with one hand, build a loop, read the screen", "show": "world", "format": VERSION, "physics": 8, "result": "simulated", "place": "desk",
           "design": {"fixed": True, "finish": {"hood_face": "glass"}, "flexible": passes}, "joints": joints, "props": props, "sounds": {f"n{k}": piano(pitch(k), 0.13 - 0.0018 * k) for k in range(len(whites_ + sharps_))},
           "camera": {"from": [0, 50], "at": ["design", 0, 86, 16], "span": 326}, "electronics": {"sensors": sensors},
           "scenes": [dict(x, inputs=[f"abs(c_keys[0].zmax - {tops['front_naturals']} mm) <= 0.3 mm", f"abs(body.xsize - {-2 * left:g} mm) <= 1 mm"]) for x in (scene1, scene2, scene3)]}
    return json.dumps(with_units(tab), ensure_ascii=False, separators=(",", ":")) + "\n"
