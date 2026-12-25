"""Checks spec/instrument.toml.

Recomputes every value in [derived] from the design values and fails on a mismatch,
an unknown status, a duplicate id, a reference to a decision, question or source
that does not exist, or a spec sheet (spec/SHEET.md, spec/sheet.html) that no longer
matches the spec.

Usage: python3 tools/check.py
"""
import re
import sys
import tomllib
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent / "spec" / "instrument.toml"
STATUSES = {"owner", "proposed", "open", "rejected", "superseded"}


def main() -> int:
    spec = tomllib.loads(SPEC.read_text())
    errors: list[str] = []
    notes: list[str] = []                               # what a pass rests on that is only proposed

    # ids
    ids: dict[str, set[str]] = {}
    for table, prefix in [("requirements", "R-"), ("decisions", "D-"), ("open_questions", "Q-"),
                          ("hard_problems", "HP-"), ("sources", "S-")]:
        seen: set[str] = set()
        for item in spec.get(table, []):
            i = item["id"]
            if not i.startswith(prefix):
                errors.append(f"{table}: id {i} should start with {prefix}")
            if i in seen:
                errors.append(f"{table}: duplicate id {i}")
            seen.add(i)
        ids[prefix] = seen

    # statuses, anywhere in the file
    def walk(node, where):
        if isinstance(node, dict):
            st = node.get("status")
            if st is not None and st not in STATUSES:
                errors.append(f"{where}: unknown status {st!r}")
            for k, v in node.items():
                walk(v, f"{where}.{k}")
        elif isinstance(node, list):
            for n, v in enumerate(node):
                walk(v, f"{where}[{n}]")
    walk(spec, "spec")

    # every id mentioned anywhere must exist
    text = SPEC.read_text()
    for m in sorted(set(re.findall(r"\b((?:R|D|Q|HP|S)-\d{2,3})\b", text))):
        prefix = m.split("-")[0] + "-"
        if m not in ids.get(prefix, set()):
            errors.append(f"reference to {m}, which does not exist")

    # derived values
    k, body, hood = spec["keys"], spec["body"], spec["hood"]
    octave = 7 * k["white_pitch"]
    slot = octave / 12
    tail_cde = k["white_pitch"] - 2 * slot / 3
    tail_fgab = k["white_pitch"] - 3 * slot / 4
    expect = {
        "octave": octave,
        "black_slot": slot,
        "tail_c_d_e": tail_cde,
        "tail_f_g_a_b": tail_fgab,
        "gap_cs_ds": tail_cde + slot - k["black_width"],
        "gap_fs_gs": tail_fgab + slot - k["black_width"],
        "finger_sink_between_blacks": k["black_height"] + k["travel"],
        "black_key_clearance": k["black_height"] - k["travel"],
        "body_width": 2 * body["cheek"] + 12 * k["white_pitch"],
        "body_depth": body["front_lip"] + 2 * k["key_length"] + hood["depth"] + body["back_wall"],
        "footprint_vs_orchid": (2 * body["cheek"] + 12 * k["white_pitch"])
        * (body["front_lip"] + 2 * k["key_length"] + hood["depth"] + body["back_wall"])
        / (body["reference_orchid"]["width"] * body["reference_orchid"]["depth"]),
    }
    for name, value in expect.items():
        stated = spec["derived"].get(name)
        if stated is None or abs(stated - value) > 0.006:
            errors.append(f"derived.{name}: file says {stated}, computed {value:.3f}")
    if body["width"] != round(expect["body_width"]):
        errors.append(f"body.width {body['width']} does not match {expect['body_width']}")
    if body["depth"] != round(expect["body_depth"]):
        errors.append(f"body.depth {body['depth']} does not match {expect['body_depth']}")
    if k["white_front"] + k["black_length"] != k["key_length"]:
        errors.append("keys: white_front + black_length must equal key_length")
    if k["black_height"] - k["travel"] < 2:
        errors.append("keys: a pressed black key must clear the white keys by at least 2 mm")

    # the hood
    knobs = hood["knobs"]
    track_ids = [t["id"] for t in spec["tracks"]["list"]]
    if knobs["count"] != len(knobs["order"]):
        errors.append("hood.knobs: count does not match order")
    if sorted(knobs["order"]) != sorted(track_ids + ["master"]):
        errors.append("hood.knobs.order must hold every track and master once")
    for hold in ("hold_track", "hold_master"):
        if len(knobs[hold]["other_knobs"]) != knobs["count"] - 1:
            errors.append(f"hood.knobs.{hold}: needs {knobs['count'] - 1} names")
    # the screen's options (D-030): each option's knob spacing follows from the room it takes
    d030 = next((d for d in spec["decisions"] if d["id"] == "D-030"), None)
    for o in (d030 or {}).get("options", []):
        room = (body["width"] / 2 - o["opening"] / 2 - d030["knob_clearance"] - body["cheek"]) / 4
        pitch = min(d030["baseline_knob_pitch"], room)
        if abs(o["knob_pitch"] - pitch) > 0.05:
            errors.append(f"D-030 option {o['id']}: knob_pitch {o['knob_pitch']}, computed {pitch:.2f}")
        if pitch < knobs["pitch_minimum"]:
            errors.append(f"D-030 option {o['id']}: knobs {pitch:.2f} mm apart, under the {knobs['pitch_minimum']} mm minimum")
    if d030 and d030.get("status") == "owner":
        chosen = next(o for o in d030["options"] if o["id"] == d030["decided"])
        if abs(knobs["pitch"] - chosen["knob_pitch"]) > 0.05:
            errors.append(f"hood.knobs.pitch {knobs['pitch']} does not match the chosen screen's {chosen['knob_pitch']} (D-030)")
        if abs(hood["depth"] - (d030["baseline_hood_depth"] + chosen["hood_extra"])) > 0.05:
            errors.append(f"hood.depth {hood['depth']} is not {d030['baseline_hood_depth']} + the chosen screen's {chosen['hood_extra']} (D-030)")
    # the screen between knobs 4 and 5: the picture must clear the knobs' ring lights, and a glass
    # wider than the gap between the rings needs a way under them (D-037)
    compass = hood["compass"]
    ring_outer = knobs["ring_radius"] + knobs["ring_light"]
    knob4 = body["cheek"] + knobs["pitch"] / 2 + 3 * knobs["pitch"]
    ring_edge = knob4 + ring_outer                      # the right edge of knob 4's ring lights
    centre = body["width"] / 2
    clearance = centre - compass["picture_size"][0] / 2 - ring_edge
    if clearance < 1.0:
        errors.append(f"hood.compass: the picture clears the ring lights of knobs 4 and 5 by {clearance:.2f} mm, under 1 mm")
    proposed = compass.get("proposed", {})
    margin = compass.get("window_margin") or proposed.get("window_margin")
    if margin:                                          # the window in the light board, wider than the picture
        window_clear = clearance - margin[0]
        if window_clear < 1.0:
            errors.append(f"hood.compass: the window in the light board clears the ring lights by {window_clear:.2f} mm, under 1 mm")
        if "window_margin" not in compass:
            notes.append(f"the window clears the ring lights by {window_clear:.2f} mm with the margin D-037 proposes")
    glass_overlap = ring_edge - (centre - compass["panel_glass"][0] / 2)
    if glass_overlap > 0:
        mount = compass.get("glass_mount") or proposed.get("glass_mount")
        if mount != "under the light board":
            errors.append(f"hood.compass: the panel's glass reaches {glass_overlap:.2f} mm under each knob ring, "
                          "so it needs glass_mount = 'under the light board' (D-037)")
        elif "glass_mount" not in compass:
            notes.append(f"the glass, {compass['panel_glass'][0]} mm wide, fits between knobs 4 and 5 only under the light board, "
                         "which D-037 proposes and the owner has not approved; the owner's knob spacing (D-030) depends on it")

    bars = hood["bar_indicator"]
    d021 = next(d for d in spec["decisions"] if d["id"] == bars["decision"])
    if bars["current"] not in {o["id"] for o in d021.get("options", [])}:
        errors.append("hood.bar_indicator.current is not one of its decision's options")
    if bars.get("row") == "even":      # D-094: one light a beat and one left dark for each bar line, drawn in 4/4
        want = spec["tracks"]["loop_length_bars"] * (4 + 1)
        if bars["lights"] != want:
            errors.append(f"hood.bar_indicator.lights is {bars['lights']}: {spec['tracks']['loop_length_bars']} bars of four beats, "
                          f"each with a light left dark, need {want} (D-094)")

    # the count of hard problems
    unconditional = [h for h in spec["hard_problems"] if "conditional" not in h]
    if spec["power_and_problems"]["hard_problem_count"] != len(unconditional):
        errors.append("power_and_problems.hard_problem_count does not match [[hard_problems]]")

    # the colours D-041 measures
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import colours
    errors += colours.check(spec)

    # the spec sheet is rendered from this file and must still match it
    import sheet
    for path, text in sheet.render(spec, SPEC.read_text()).items():
        if not path.exists() or path.read_text() != text:
            errors.append(f"{path.relative_to(SPEC.parent.parent)} is out of date: run python3 tools/sheet.py "
                          "and node tools/sheet-pdf.js")

    if errors:
        print("spec check FAILED")
        for e in errors:
            print("  -", e)
        return 1
    tally: dict[str, int] = {}
    for d in spec["decisions"]:
        tally[d["status"]] = tally.get(d["status"], 0) + 1
    print(f"spec check passed: revision {spec['revision']}, {len(spec['decisions'])} decisions "
          + ", ".join(f"{n} {s}" for s, n in sorted(tally.items())))
    for n in notes:                                     # passes that rest on something only proposed
        print("  note:", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
