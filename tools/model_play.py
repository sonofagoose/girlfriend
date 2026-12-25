"""Writes the page of the 3D model that can be played: a chord with one hand, a loop, and the screen in the key of G.

The places, sizes and colours come from the spec, so a key's light sits on the key wherever the spec puts it. What the instrument
does is a small loop of formulas that the page runs many times a second. Notes are counted in half steps from C3 in the first scene,
and in steps of the key of G in the other two (0 is C3, 7 is C4)."""
import json
import math

import model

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


def dim(colour, share):
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * share):02x}" for i in (1, 3, 5))


def piano(hz, level, low=False):
    """A soft electric piano, made of sine waves."""
    out = [{"wave": "sine", "t": [0], "for": 2.8, "hz": r3(hz), "level": [r3(level * x) for x in (1, .6, .42, .3, .21, .14, .08, .04, 0)]},
           {"wave": "sine", "t": [0], "for": 2.2, "hz": r3(hz * 1.0035), "level": [r3(level * x) for x in (.35, .3, .22, .14, .07, 0)]},
           {"wave": "sine", "t": [0], "for": 1.3, "hz": r3(2 * hz), "level": [r3(level * x) for x in (.34, .16, .08, .03, 0)]}]
    if 7 * hz < 6000:
        out.append({"wave": "sine", "t": [0], "for": 0.14, "hz": r3(7 * hz), "level": [r3(level * .12), 0]})
    if low:
        out.append({"wave": "sine", "t": [0], "for": 1.6, "hz": r3(hz / 2), "level": [r3(level * x) for x in (1.1, .8, .5, .25, .1, 0)]})
    return out


def pitch(k):
    return round(130.8128 * 2 ** (k / 12), 2)


def drums(beat, swing=0.35):
    hats = [r3(b * beat + o) for b in range(4) for o in (0, swing)]
    return [{"wave": "sine", "t": [0, r3(1.5 * beat + 0.03), r3(2.5 * beat + 0.03)], "for": 0.2, "hz": [120, 52, 44], "level": [0.36, 0.17, 0]},
            {"wave": "noise", "t": [r3(beat), r3(3 * beat)], "for": 0.17, "hz": 1900, "level": [0.17, 0.05, 0]}, {"wave": "sine", "t": [r3(beat), r3(3 * beat)], "for": 0.09, "hz": [230, 170], "level": [0.12, 0]},
            {"wave": "noise", "t": hats, "for": 0.045, "hz": 8500, "level": [0.05, 0]}]


def card(lines, w=250, h=30, size=6.4, lean=60):
    """A card in a wooden foot, behind the instrument, leaning back to face the player."""
    c, s, foot = math.cos(math.radians(lean)), math.sin(math.radians(lean)), [0, 0, 10]
    at = lambda up, out: [0, r3(foot[1] + up * c - out * s), r3(foot[2] - 3 + up * s + out * c)]
    shapes = [{"box": [150, 24, 10], "at": [0, 1, 5], "round": 2, "finish": "wood", "color": "#7a4f2c"}, {"box": [w, h, 0.5], "at": at(h / 2 + 1, 0), "turn": [lean, 0, 0], "color": "#f4efe4", "finish": "matte"}]
    for i, t in enumerate(lines):
        shapes.append({"box": [w - 8, size * 1.55, 0.05], "at": at(h / 2 + 1 + ((len(lines) - 1) / 2 - i) * size * 1.9, 0.3), "turn": [lean, 0, 0], "text": t, "color": "#f4efe4", "ink": "#26272b", "ghost": True})
    return {"at": [0, 190, 0], "grams": "160 g", "material": "wood", "shapes": shapes}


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
    face, keys, colours, layout = s["face"], s["keys"], s["colours"], s["screen"]["layout"]
    chords, white = colours["chords"], colours["now"]
    # ---------------------------------------------------------------- the places, from the spec
    left = -s["body"]["metal_width"] / 2
    whites, sharps, eight = face["front_row"]["naturals_x"], face["front_row"]["sharps_x"], face["eight"]
    x0, wide, near, row = whites[0], keys["white_pitch"], face["front_row"]["switch_y"], keys["row_pitch"]
    tops = face["heights"]
    cap = model.first("white_key", rf"let top = ({model.NUM})", "the key's top")[0]
    plate = r3(tops["front_naturals"] - cap)            # the lights of a key are drawn from here up, so they stretch to a sharp's height
    line_y, line_long = -4.25, 20.5
    sharp_w, sharp_l = keys["sharp"]
    broad, long, tall = r3((sharp_w - 0.7) / 2 - 1), r3(sharp_l / line_long - 1), r3(keys["sharp_above_naturals"] / cap)
    back = r3(face["sharps_switch_further_back"] - 0.25 - line_y * (1 + long))
    in_two, in_three = r3((x0 + wide / 2) - sharps[0]), r3((whites[3] + wide / 2 - sharps[2]) / 2)     # how far the sharps lean from the middle
    col, step8 = eight["columns_x"][0], r3(eight["columns_x"][1] - eight["columns_x"][0])
    knob_x, slope = face["knobs"]["x"], face["knobs"]["up_the_slope"]
    knob_step, strip = r3(knob_x[1] - knob_x[0]), face["strip"]
    light = (strip["last_x"] - strip["first_x"]) / (strip["lights"] - 1)
    hood = lambda x, up, off: {"on": "hood_face", "at": [x, up, off]}
    pw, ph = (v / 2 for v in s["screen"]["panel"]["picture_size"])

    # ---------------------------------------------------------------- lights that move
    def lamp(colour):
        return {"on": "design", "at": [0, 0, 0], "shapes": ghost({"box": [2, line_long, 0.05], "at": [0, line_y, r3(cap + 0.045)], "finish": "glow", "color": colour}, {"box": [2, 0.05, 4.2], "at": [0, -14.55, r3(cap - 2.05)], "finish": "glow", "color": colour})}

    def kind_lamp(y):
        return {"on": "design", "at": [col, y, r3(tops["front_naturals"] + 0.035)], "shapes": ghost({"box": [r3(eight["cap"][0] - 1.15), r3(eight["cap"][1] - 1.2), 0.04], "round": 0.02, "finish": "glow", "color": chords})}

    # The A minor cell as the screen's picture draws it, for when its white is off.
    a_minor = [(17.945, 3.225), (31.015, 3.225), (29.815, 5.925), (19.145, 5.925)]
    soft = dim(chords, 0.68)
    props = {
        "root_light": lamp(chords), "top_light": lamp(chords), "in_one": lamp(soft), "in_two": lamp(soft), "in_three": lamp(soft),
        "near_light": kind_lamp(eight["rows_y"][0]), "far_light": kind_lamp(eight["rows_y"][1]),
        "here": dict(hood(0, slope, -6.83), shapes=ghost(*[{"box": b, "at": a, "finish": "glow", "color": white} for b, a in (([5.1, 0.3, 0.05], [0, 1.2, 0]), ([5.1, 0.3, 0.05], [0, -1.2, 0]), ([0.3, 2.1, 0.05], [2.4, 0, 0]), ([0.3, 2.1, 0.05], [-2.4, 0, 0]))])),
        "am_cell": dict(hood(0, slope, -6.9), shapes=ghost({"prism": [[r3(x - pw), r3(ph - y)] for x, y in a_minor], "width": 0.015, "turn": [-90, 0, 0], "finish": "glow", "color": layout["function_colours"]["ii"]})),
        "headphones": {"model": "headphones", "at": [250, 60, 0], "turn": [0, 0, -25]},
    }
    # ---------------------------------------------------------------- where a pressed key is
    # Lines just above the keys: where the pointer crosses one says which key a click is on.
    over = lambda y, top: {"distance": ["design", left, y, r3(top + 1.4)], "toward": [1, 0, 0], "reach": -2 * left, "pointer": True}
    sensors = {"tap": {"touch": "design"}, "fs": {"touch": "front_sharps"}, "bs": {"touch": "back_sharps"},
               "fa": over(8, tops["front_naturals"]), "fb": over(22, tops["front_naturals"]), "fc": over(39.5, tops["front_sharps"]),
               "ba": over(60, tops["back_naturals"]), "bb": over(73, tops["back_naturals"]), "bc": over(91, tops["back_sharps"])}
    miss = -2 * left - 1
    find = {"new": "(held(tap > 0) > 0.015) * not(done)", "back": f"(min(ba, bb, bc) < {miss:g}) * not(fs > 0)", "px": "if(back, min(ba, bb, bc), min(fa, fb, fc))", "front": f"not(back) * (px < {miss:g})",
            "sharp": "max(fs, bs) > 0", "w": f"clamp(floor(px / {wide}), 0, 11)", "b": f"round(px / {wide})"}
    first8 = r3(col - left - step8 / 2)
    which8 = f"if(px > {first8}, {FIRST_EIGHT} + clamp(floor((px - {first8}) / {step8}), 0, 3) + 4 * (fc < {miss:g}), -1)"
    front_end = r3(whites[-1] - left + wide / 2 + 0.5)
    hidden = [{"t": 0, "for": 0.01, "change": n, "opacity": 0, "shift": [0, 0, -8]} for n in ["key_glows", "key_glows_soft", "kind_glows", "picture.sounding", "picture.staff", "picture.numeral", "beat_now", "ring_drums_gone", "ring_drums_left", "ring_bass_gone", "ring_bass_left", "ring_lead_gone", "ring_lead_left", "ring_mic", "halo_mic", "ring_line_gone", "ring_line_left"]]
    row4 = lambda c: {"shift": [f"if(is({c}, 5), {r3(1.5 * step8)}, {step8} * ({c} - 1))", 0, 0], "scale": [f"if(is({c}, 5), {r3(1 + step8 / (eight['cap'][0] - 1.15))}, 1)", 1, 1], "opacity": f"{c} > 0"}
    # The two rings round the screen: a cell's middle, from the bands' widths.
    side, band = layout["band_top"][0] * layout["side_ratio"], layout["band_top"][0]
    ox, ix, oy, iy = r3(pw - side / 2), r3(pw - 1.5 * side), r3(ph - band / 2), r3(ph - 1.5 * band)
    circle = lambda f, minor: {"shift": [f"if({minor}, clamp(22.2 * sin(30 * {f}), -{ix}, {ix}), clamp(29 * sin(30 * {f}), -{ox}, {ox}))", f"if({minor}, clamp(17.82 * cos(30 * {f}), -{iy}, {iy}), clamp(22.24 * cos(30 * {f}), -{oy}, {oy}))", 0]}
    scale = lambda black: [f"1 + {broad} * {black}", f"1 + {long} * {black}", f"1 + {tall} * {black}"]
    press_to = -keys["travel"]
    finger = lambda t, name, hold: {"t": r3(t), "for": 0.07, "drive": name, "to": press_to, "hand": False, "hold": r3(hold)}

    def at_half_step(v, down="0"):
        w = "w" + v
        black, n = f"(2 * {w} - 2 * floor({w}))", f"mod({v}, 12)"
        x = f"{x0} + {wide} * {w} + {7 * wide} * ({v} > 23) + {black} * if({n} < 5, ({n} - 2) * {in_two}, ({n} - 8) * {in_three})"
        return {"shift": [x, f"{near} + {back} * {black} + {row} * ({v} > 11)", f"{plate} + {keys['step_between_rows']} * ({v} > 11) - {down}"], "scale": scale(black)}

    def at_step_of_g(v, down="0"):
        q, black = f"({v} - 7 * ({v} > 6))", f"is(mod({v}, 7), 3)"
        return {"shift": [f"{x0} + {wide} * {q} + {r3(sharps[2] - whites[3])} * {black}", f"{near} + {back} * {black} + {row} * ({v} > 6)", f"{plate} + {keys['step_between_rows']} * ({v} > 6) - {down}"], "scale": scale(black)}

    def lights(place, on, inside):
        gone = lambda c: "30" if c == "1" else f"30 * not({c})"
        out = [dict({"change": "root_light", "opacity": on}, **place("root", gone(on))), dict({"change": "top_light", "opacity": on}, **place("top", gone(on)))]
        return out + [dict({"change": n, "opacity": inside.format(v=v)}, **place(v, gone(inside.format(v=v)))) for n, v in (("in_one", "xa"), ("in_two", "xb"), ("in_three", "xc"))]

    # ================================================================ scene 1: play a chord
    # beat, root, top, near row (1 Maj, 2 Min, 3 Sus, 4 Dim, 5 Min and Sus), far row (1 M7, 2 7, 3 9, 4 6, 5 7 and 9)
    song = [(0, 9, 26, 5, 5), (2, 9, 28, 5, 5), (3, 9, 24, 5, 5), (4, 2, 28, 1, 5), (6, 2, 30, 1, 5), (7, 2, 26, 1, 5), (8, 7, 26, 1, 1), (10, 7, 23, 1, 1), (11, 7, 21, 1, 1), (12, 0, 23, 1, 1),
            (14, 0, 28, 1, 1), (15, 0, 26, 1, 1), (16, 4, 30, 2, 5), (18, 4, 31, 2, 5), (19, 4, 26, 2, 5), (20, 9, 26, 5, 5)]
    beat1 = 0.55
    end1 = 24 * beat1
    count = " + ".join(f"(held(song > 0) > {r3(b * beat1)})" for b, *_ in song[1:])
    fifth, late = "(7 - is(nk, 4))", {"i5": "is(nk, 5)", "i9": "(fk > 2)"}
    one = find | {
        "k": "if(sharp, 2 * b - 1 - (b > 3) - (b > 7) - (b > 10), 2 * w - (w > 2) - (w > 6) - (w > 9))",
        "key": f"if(new, if(back, 12 + k, if(front, if(px < {front_end}, k, {which8}), -1)), -1)", "hit": "key >= 0", "done": "(tap > 0) * max(done, hit)",
        "ev": f"if(song > 0, {count}, -1)", "cue": "(ev >= 0) * not(is(ev, pev))", "pev": "ev", "go": "max(go, hit, cue)",
        "hr": "hit * (key < 12)", "ht": "hit * (key > 11) * (key < 32)", "hn": "hit * (key > 39) * (key < 44)", "hf": "hit * (key > 43)",
        "root": f"if(time < 0.05, 9, if(cue, {table('ev', [x[1] for x in song])}, if(hr, key, root)))",
        "top": f"if(time < 0.05, 26, if(cue, 20 + {table('ev', [x[2] for x in song], 20)}, if(ht, key, top)))",
        "nk": f"if(time < 0.05, 5, if(cue, {table('ev', [x[3] for x in song])}, if(hn, {four('nk', '(key - 39)')}, nk)))",
        "fk": f"if(time < 0.05, 5, if(cue, {table('ev', [x[4] for x in song])}, if(hf, {four('fk', '(key - 43)')}, fk)))",
        "kind": "max(nk, fk) > 0", "low3": "max(is(nk, 2), is(nk, 4), is(nk, 5))",
        "i3": "if(is(nk, 3), 5, if(low3, 3, 4))", "i5": "if(is(nk, 5), 5, if(is(fk, 5), i3, if(is(nk, 4), 6, 7)))",
        "i7": "if(is(fk, 1), 11, if(max(is(fk, 2), is(fk, 5)), 10, if(is(fk, 4), 9, i3)))", "i9": "if(max(is(fk, 3), is(fk, 5)), 2, i3)",
        "xa": fill("(top - 3)", 12, ["top"], fifth, late), "xb": fill("(xa - 3)", 12, ["top", "xa"], fifth, late), "xc": fill("(xb - 3)", 12, ["top", "xa", "xb"], fifth, late),
        "strike": "kind * max(hr, hn, hf, not(is(root, pr)) * cue, (age > 1.3) * max(ht, cue))", "age": "since(strike)", "pr": "root", "again": "if(hr + ht > 0, key, if(cue, top, -9))"}
    for v in ("root", "top", "xa", "xb", "xc"):
        one["w" + v] = f"(mod({v}, 12) + (mod({v}, 12) > 4)) / 2"                     # whole on a white key, half on a sharp
    down = f"{r3(keys['travel'] - 0.1)} * (ev >= 0)"
    out1 = [dict({"change": "root_light"}, **at_half_step("root", down)), dict({"change": "top_light"}, **at_half_step("top", down))]
    out1 += [dict({"change": n, "opacity": f"kind * ({v} > root + 2)"}, **at_half_step(v, f"30 * not(kind * ({v} > root + 2))")) for n, v in (("in_one", "xa"), ("in_two", "xb"), ("in_three", "xc"))]
    out1 += [dict({"change": "near_light"}, **row4("nk")), dict({"change": "far_light"}, **row4("fk")), dict({"change": "here"}, **circle("mod(7 * root - 3 * low3, 12)", "low3"))]
    out1 += [{"sound": f"n{k}", "when": f"go * not(strike) * not(is(again, {k})) * max(is(root, {k}), is(top, {k}), kind * ({k} > root + 2) * max(is(xa, {k}), is(xb, {k}), is(xc, {k})))"} for k in range(32)]
    steps1 = hidden + [{"t": 0.3, "for": 0.01, "set": "song", "to": 0, "button": "Play it for me"}, {"t": 0.4, "for": 0.01, "set": "song", "to": 1}]
    for i, (b, root, top, *_) in enumerate(song):
        after = song[i + 1:]
        if i == 0 or song[i - 1][1] != root:
            steps1.append(finger(0.4 + b * beat1, joint(root), (next((x[0] for x in after if x[1] != root), 24) - b) * beat1 - 0.2))
        steps1.append(finger(0.4 + b * beat1, joint(top), ((after[0][0] if after else 24) - b) * beat1 - 0.2))
    steps1.append({"t": r3(0.4 + end1), "for": 0.01, "set": "song", "to": 0})
    scene1 = {"title": "Play a chord", "seconds": r3(end1 + 2), "steps": steps1, "electronics": {"loop": one, "outputs": out1},
              "props": {"card": card(["Click a key in the front row: the root.   Then one in the back row: the top note.", "It plays the notes between.   The eight on the right pick the kind of chord."])}}

    # ================================================================ scene 2: build a loop, in G
    beat = 0.6                                                                          # 100 a minute
    kx = lambda i: r3(knob_x[i] - left)
    late2 = {"i9": "(fk > 2)"}
    digit = lambda m, i: f"mod(floor({m} / 1024 ^ {i}), 1024)"
    two = find | {
        "q": "if(sharp, b - is(mod(b, 7), 4), w)",
        "nob": f"if(kn > 0, if(kx < {-left:g}, round((kx - {kx(0)}) / {knob_step}) + 1, round((kx - {kx(4)}) / {knob_step}) + 5), 0)",
        "ev": "", "code": "", "pev": "",                                                # the demonstration's events, filled in below
        "key": f"if(code > 0, code - 1, if(new, if(nob > 0, 50 + nob, if(back, 7 + q, if(front, if(px < {front_end}, min(q, 6), {which8}), -1))), -1))",
        "hit": "key >= 0", "done": "(tap > 0) * max(done, hit * (code < 1))", "run": "max(run, hit) * not(is(key, 98))", "beat": f"held(run) / {beat}", "pos": "mod(beat, 16)", "tick": "rose(run * (mod(beat, 1) < 0.5))",
        "drums": "if(hit * is(key, 51), not(drums), drums) * not(is(key, 98))", "bass": "if(hit * is(key, 52), not(bass), bass) * not(is(key, 98))", "arp": "if(hit * is(key, 55), not(arp), arp) * not(is(key, 98))",
        "fresh": "max(ma, mb, mc, md) > 0", "kept": "if(hit * is(key, 53), if(is(kept, 1), 2, if(is(kept, 2), 1, fresh)), kept) * not(is(key, 98))",
        # The loop's memory: 16 beats, four to a line, each holding one chord as a number.
        "cell": "floor(pos)", "four": "if(is(floor(cell / 4), 0), ma, if(is(floor(cell / 4), 1), mb, if(is(floor(cell / 4), 2), mc, md)))", "mine": f"max(tick, hit * is(key, 53)) * is(kept, 1) * {digit('four', 'mod(cell, 4)')}",
        "hr": "hit * (key < 7)", "ht": "hit * (key > 6) * (key < 19)", "hf": "hit * (key > 43) * (key < 48)",
        "root": "if(time < 0.05, 5, if(mine > 0, mod(mine - 1, 7), if(hr, key, root)))", "top": "if(time < 0.05, 14, if(mine > 0, 7 + mod(floor((mine - 1) / 7), 12), if(ht, key, top)))",
        "fk": f"if(time < 0.05, 2, if(mine > 0, mod(floor((mine - 1) / 84), 6), if(hf, {four('fk', '(key - 43)')}, fk)))", "sus": "if(mine > 0, mine > 504, if(hit * (key > 39) * (key < 44), is(key, 42) * not(sus), sus))",
        "low3": "max(is(root, 2), is(root, 3), is(root, 5), is(root, 6))", "nk": "if(sus, 3, if(is(root, 3), 4, 1 + low3))",
        "i3": "if(sus, 3, 2)", "i5": "if(is(fk, 5), i3, 4)", "i7": "if(is(fk, 4), 5, if(max(is(fk, 0), is(fk, 3)), i3, 6))", "i9": "if(max(is(fk, 3), is(fk, 5)), 1, i3)",
        "xa": fill("(top - 2)", 7, ["top"], 4, late2), "xb": fill("(xa - 2)", 7, ["top", "xa"], 4, late2), "xc": fill("(xb - 2)", 7, ["top", "xa", "xb"], 4, late2),
        "play": "max(hr, ht, hf, hit * (key > 39) * (key < 44))", "go": "max(go, play, mine > 0)",
        "strike": "max(play - ht, not(is(root, pr)) * (mine > 0), (age > 1.2) * max(ht, mine > 0))", "age": "since(strike)", "pr": "root",
        # A press goes to the nearest beat. A beat that was not played this time round is wiped a beat and a half later, so whoever keeps the pass can be a little late.
        "near": "mod(round(beat), 16)", "turn": "rose(run * (mod(beat + 0.5, 1) < 0.5))", "was2": "if(turn, was1, was2)", "was1": "if(turn, was0, was1)", "was0": "max(play, was0 * not(turn))",
        "slot": "if(play, near, mod(near - 2, 16))", "put": "run * is(kept, 0) * max(play, not(was2))", "what": "play * (1 + root + 7 * (top - 7) + 84 * fk + 504 * sus)"}
    for i, m in enumerate(("ma", "mb", "mc", "md")):
        two[m] = f"not(is(key, 98)) * ({m} + put * is(floor(slot / 4), {i}) * (what - {digit(m, 'mod(slot, 4)')}) * 1024 ^ mod(slot, 4))"
    two |= {"low": "bass * tick * max(is(mod(cell, 4), 0), is(mod(cell, 4), 3)) + bass * rose(mod(pos, 4) > 1.55)", "next": "arp * rose(run * (mod(2 * beat, 1) < 0.5)) * (1 + mod(floor(2 * beat), 4))",
            "again": "if(ht, key, if(mine > 0, top, if(next > 0, if(is(next, 1), xc, if(is(next, 2), xb, if(is(next, 3), xa, top))), -9)))"}
    here_in_g = circle("mod(7 * (2 * root - (root > 3)) - 3 * low3, 12)", "low3")
    out2 = lights(at_step_of_g, "go", "go * ({v} > root + 1)") + [dict({"change": "near_light"}, **row4("nk")), dict({"change": "far_light"}, **row4("fk")), dict({"change": "here"}, **here_in_g)]

    def ring(x, colour):
        shapes = []
        for i in range(16):
            a = 22.5 * (i + 0.5)
            shapes.append({"box": [3.3 if i % 4 in (1, 2) else 2.9, 2.1, 0.2], "at": [r3(11.15 * math.sin(math.radians(a))), r3(11.15 * math.cos(math.radians(a))), 0], "turn": [0, 0, -a], "finish": "glow", "color": colour})
        return dict(hood(x, slope, -4.3), opacity=0, shapes=ghost(*shapes))
    props2 = {}
    for n, kind in ((1, "drums"), (2, "bass"), (3, "chords"), (5, "lead")):
        props2[f"ring_{n}"] = ring(knob_x[n - 1], dim(colours[kind], 0.35))
        props2[f"dot_{n}"] = dict(hood(knob_x[n - 1], slope, -4.17), opacity=0, shapes=ghost({"box": [2.6, 2.6, 0.12], "round": 0.05, "finish": "glow", "color": colours[kind]}))
    props2["halo"] = dict(hood(knob_x[2], slope, -0.5), shapes=ghost({"lathe": [[7.95, 0], [8.75, 0], [8.75, 0.12], [7.95, 0.12], [7.95, 0]], "finish": "glow", "color": chords}))
    props2["now"] = dict(hood(strip["first_x"], strip["up_the_slope"], -4.2), opacity=0, shapes=ghost({"cylinder": [2.3, 0.2], "finish": "glow", "color": white}))
    a = "22.5 * (cell + 0.5)"
    round_the_ring = [f"11.15 * sin({a})", f"11.15 * cos({a})", 0]
    for n, on in ((1, "drums"), (2, "bass"), (5, "arp")):
        out2 += [{"change": f"ring_{n}", "opacity": on}, {"change": f"dot_{n}", "opacity": f"{on} * run", "shift": round_the_ring}]
    out2 += [{"change": "ring_3", "opacity": "kept > 0"}, {"change": "dot_3", "opacity": "is(kept, 1)", "shift": round_the_ring},
             {"change": "halo", "shift": [f"if(kept > 0, {knob_step}, 0)", 0, 0], "color": chords}, {"change": "halo", "when": "is(kept, 0) * fresh * run", "shift": [0, 0, 0], "color": colours["keep"]},
             {"change": "now", "opacity": "run", "shift": [f"{light:.4f} * mod(floor(beat), 4) + {5 * light:.4f} * mod(floor(beat / 4), 16)", 0, 0]},      # four beats, then a dark light for the bar line
             {"sound": "beat", "when": "drums * tick * is(mod(floor(beat), 4), 0)"}]
    for q in range(19):
        held = f"go * max(is(root, {q}), is(top, {q}), ({q} > root + 1) * max(is(xa, {q}), is(xb, {q}), is(xc, {q})))"
        out2.append({"sound": f"g{q}", "when": f"not(strike) * not(is(again, {q})) * " + (f"not(low * is(root, {q})) * max({held}, bass * is(root, {q}))" if q < 7 else held)})
    events, moves = [(0.02, 99)], []                                                    # 99: a fresh start
    when = lambda n: 0.1 + n * beat

    def click(t, n):
        events.append((t, 51 + n))
        moves.append({"t": r3(t), "for": 0.06, "drive": f"knob_{n}.z", "to": -0.3, "hand": False, "hold": 0.12})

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
    two["ev"] = "if(song > 0, " + " + ".join(f"(held(song > 0) > {r3(t)})" for t, _ in events) + ", 0)"
    two["code"] = "max(if(is(ev, pev), 0, " + " + ".join(f"{c} * is(ev, {i + 1})" for i, (_, c) in enumerate(events)) + "), " + ", ".join(f"{51 + n} * (p{n} > 0.5)" for n in (1, 2, 3, 5)) + ")"
    two["pev"] = "ev"
    t0 = 0.4
    demo = [{"t": t0 - 0.1, "for": 0.01, "set": "song", "to": 0}, {"t": t0, "for": 0.01, "set": "song", "to": 1}] + [dict(m, t=r3(m["t"] + t0)) for m in sorted(moves, key=lambda m: m["t"])]
    push = lambda t, n: [{"t": r3(t), "for": 0.06, "drive": f"knob_{n}.z", "to": -0.3, "hand": False, "hold": 0.12}, {"t": r3(t), "for": 0.01, "set": f"p{n}", "to": 1}, {"t": r3(t + 0.1), "for": 0.01, "set": f"p{n}", "to": 0}]
    steps2 = hidden + [{"t": 0, "for": 0.01, "change": "halo_chords", "opacity": 0, "shift": [0, 0, -12]}] + named(demo, "Play it for me")
    for t, n, label in ((27.4, 1, "Drums"), (27.9, 2, "Bass"), (28.4, 3, "Keep what I played"), (28.9, 5, "Arpeggio")):
        steps2 += named(push(t, n), label)
    in_g = {f"g{q}": piano(pitch(half_steps(q)), 0.086 - 0.0016 * q, low=q < 7) for q in range(19)} | {"beat": drums(beat)}
    scene2 = {"title": "Build a loop", "seconds": 30, "steps": steps2, "sounds": in_g,
              "electronics": {"sensors": {"kn": {"touch": "knobs"}, "kx": {"distance": ["design", left, 120, 48], "toward": [1, 0, 0], "reach": -2 * left, "pointer": True}}, "loop": two, "outputs": out2},
              "props": props2 | {"card": card(["Click the first knob: drums.   The second: a bass that follows you.", "Play chords, then click the third knob: it keeps your last four bars."])}}

    # ================================================================ scene 3: read the screen, in G
    three = find | {
        "q": two["q"], "ev": "", "code": "", "pev": "",
        "key": f"if(code > 0, code - 1, if(new, if(back, 7 + q, if(front, if(px < {front_end}, min(q, 6), {which8}), -1)), -1))", "hit": "key >= 0", "done": "(tap > 0) * max(done, hit * (code < 1))",
        "hr": "hit * (key < 7)", "ht": "hit * (key > 6) * (key < 19)", "hn": "hit * (key > 39) * (key < 44)", "hf": "hit * (key > 43) * (key < 48)",
        "root": "if(time < 0.05, 5, if(hr, key, root))", "top": "if(time < 0.05, 15, if(ht, key, top))", "fk": f"if(time < 0.05, 2, if(hf, {four('fk', '(key - 43)')}, fk))", "go": "max(go, hr, ht, hn, hf)", "low3": two["low3"],
        "i3": "2", "i5": "if(is(fk, 5), 2, 4)", "i7": "if(is(fk, 4), 5, if(max(is(fk, 0), is(fk, 3)), 2, 6))", "i9": "if(max(is(fk, 3), is(fk, 5)), 1, 2)", "xa": two["xa"], "xb": two["xb"], "xc": two["xc"],
        "strike": "max(hr, hn, hf, (age > 1.3) * ht)", "age": "since(strike)", "again": "if(hr + ht > 0, key, -9)", "n": "if(max(is(fk, 3), is(fk, 5)), 9, if(is(fk, 4), 6, 7))"}
    # Places on the screen's picture, in millimetres from its top left corner.
    sx, sy = (lambda x: r3(x - pw)), (lambda y: r3(slope + ph - y))
    space = layout["staff_space"]
    oval = []
    for i in range(15):
        t = 2 * math.pi * i / 14
        a_, b_, c_, d_ = 1.01 * math.cos(t), 0.704 * math.sin(t), math.cos(math.radians(18)), math.sin(math.radians(18))
        oval.append([r3(a_ * c_ - b_ * d_), r3(a_ * d_ + b_ * c_), 0])
    heads = {"head_root": "root", "head_top": "top", "head_one": "xa", "head_two": "xb", "head_three": "xc"}
    props3 = {n: dict(hood(sx(27.005), sy(26.721), -6.8), opacity=0, shapes=ghost({"tube": oval, "d": 0.32, "finish": "glow", "color": white})) for n in heads}
    props3["ledger"] = dict(hood(sx(27.005), sy(19.836), -6.86), opacity=0, shapes=ghost({"box": [3.06, 0.13, 0.04], "finish": "glow", "color": "#cfcfd6"}))
    ground = layout["colours"]["middle"]
    word = lambda t, x, y, w, h, ink=white: {"box": [w, h, 0.02], "at": [sx(x), r3(ph - y), 0], "text": t, "color": ground, "ink": ink}
    for i, (name, numeral) in enumerate(CHORDS_IN_G):
        props3[f"name_{i}"] = dict(hood(0, slope, -6.85), opacity=0, shapes=ghost(word(name, 26.5 - WIDTH_OF[name] / 2, 8.3, WIDTH_OF[name], 4.2), word(numeral, 20.8, 20.1, 5, 2.9, "#e6e6ee")))
    props3["number"] = dict(hood(sx(28.0), sy(8.3), -6.85), shapes=ghost({"box": [2.6, 4.2, 0.02], "color": ground, "ink": white}))
    out3 = lights(at_step_of_g, "go", "go * ({v} > root + 1)") + [dict({"change": "far_light"}, **row4("fk")), dict({"change": "here"}, **here_in_g)]
    for n, v in heads.items():
        on = "go" if v in ("root", "top") else f"go * ({v} > root + 1)"
        out3.append({"change": n, "opacity": on, "shift": [0, f"{space / 2:g} * {v} + {space:g} * ({v} > 6)", f"-6 * not({on})"]})
    middle_c = "go * max(is(top, 7), is(xa, 7), is(xb, 7), is(xc, 7))"
    out3.append({"change": "ledger", "opacity": middle_c, "shift": [0, 0, f"-6 * not({middle_c})"]})
    out3 += [{"change": f"name_{i}", "opacity": f"go * is(root, {i})", "shift": [0, 0, f"-6 * not(go * is(root, {i}))"]} for i in range(7)] + [{"screen": "number", "when": "go * fk", "text": "{n}"}]
    out3 += [{"sound": f"g{q}", "when": f"go * not(strike) * not(is(again, {q})) * max(is(root, {q}), is(top, {q}), ({q} > root + 1) * max(is(xa, {q}), is(xb, {q}), is(xc, {q})))"} for q in range(19)]
    events, moves, each = [], [], 0.58                                                  # once round the circle of fifths, each root with two top notes
    for i, (root, first, second) in enumerate([(5, 14, 13), (1, 12, 14), (4, 13, 15), (0, 16, 15), (3, 14, 16), (6, 15, 12), (2, 13, 11), (5, 12, 14), (1, 13, 12), (4, 11, None)]):
        t = 4 * i * each
        events += [(t + 0.02, root + 1), (t + 0.05, first + 1)]
        moves += [finger(t, joint_in_g(root), 4 * each - 0.25), finger(t + 0.03, joint_in_g(first), 2 * each - 0.2)]
        if second:
            events.append((t + 2 * each, second + 1))
            moves.append(finger(t + 2 * each, joint_in_g(second), 2 * each - 0.2))
    three["ev"] = "if(song > 0, " + " + ".join(f"(held(song > 0) > {r3(t)})" for t, _ in events) + ", 0)"
    three["code"] = "if(is(ev, pev), 0, " + " + ".join(f"{c} * is(ev, {i + 1})" for i, (_, c) in enumerate(events)) + ")"
    three["pev"] = "ev"
    steps3 = [x for x in hidden if x["change"] != "picture.staff"] + named([{"t": 0.3, "for": 0.01, "set": "song", "to": 0}, {"t": 0.4, "for": 0.01, "set": "song", "to": 1}] + [dict(m, t=r3(m["t"] + 0.4)) for m in sorted(moves, key=lambda m: m["t"])], "Walk round the circle")
    scene3 = {"title": "Read the screen", "seconds": r3(0.4 + 40 * each + 1.5), "steps": steps3, "sounds": in_g, "camera": {"from": [0, 54], "at": ["design", 0, 92, 18], "span": 300}, "electronics": {"loop": three, "outputs": out3},
              "props": props3 | {"near_light": None, "card": card(["In the key of G, every root brings its own chord.", "White on the border: where it sits on the circle of fifths.   The middle writes it down."])}}

    longest = max(len(str(v)) for loop in (one, two, three) for v in loop.values())
    if longest >= 1000:
        raise SystemExit(f"a formula of the playing page is {longest} characters long: the page takes 1,000")
    # ================================================================ the instrument as it stands here
    grams = model.numbers(keys["force"], "gf")                                          # at the top of the travel and at the bottom
    newtons = [g * 0.00980665 for g in grams[:2]]
    rate = (newtons[1] - newtons[0]) / keys["travel"]
    joints = {j: {"spring": f"{rate:.4f} N/mm", "rest": r3(newtons[0] / rate), "damping": "0.0012 N·s/mm"} for j in [joint(k) for k in range(32)] + ["maj", "minor", "sus", "dim", "maj7", "dom7", "nine", "six"]}
    joints |= {"turn.z": {"spring": "3 N/mm", "rest": 1, "damping": "0.02 N·s/mm"}, "turn": {"damping": "0.0004 N·m·s/deg"}}
    for i in range(1, 9):
        joints |= {f"knob_{i}.z": {"spring": "6 N/mm", "rest": 0.4, "damping": "0.02 N·s/mm"}, f"knob_{i}": {"damping": "0.0004 N·m·s/deg"}}
    passes = ["stems", "c_keys", "d_keys", "e_keys", "f_keys", "g_keys", "a_keys", "b_keys", "g_end_keys", "front_sharps", "back_sharps", "tabs", "wires", "knobs", "wheel", "hub", "lines", "knob_magnets", "knob_washers", "clip", "wheel_art",
              "word_maj", "word_minor", "word_sus", "word_dim", "word_maj7", "word_dom7", "word_nine", "word_six"]
    tab = {"title": "Try it", "about": "Play chords with one hand, build a loop, read the screen", "show": "world", "format": "2.118", "physics": 6, "result": "simulated", "place": "desk",
           "design": {"fixed": True, "finish": {"hood_face": "glass"}, "flexible": passes}, "joints": joints, "props": props, "sounds": {f"n{k}": piano(pitch(k), 0.13 - 0.0018 * k) for k in range(32)},
           "camera": {"from": [0, 50], "at": ["design", 0, 86, 16], "span": 326}, "electronics": {"sensors": sensors}, "scenes": [scene1, scene2, scene3]}
    return json.dumps(tab, ensure_ascii=False, separators=(",", ":")) + "\n"
