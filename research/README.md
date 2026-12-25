# Research

The reports the design rests on, as research agents handed them back, the audit of 2026-12-19, which Claude wrote from seven of them, and the 3D model of 2026-12-22. Only local file paths were removed. They are evidence, not design: what the instrument is lives in `spec/instrument.toml`, and its `[[sources]]` are the citations of record. Check a figure at its source before relying on it.

| File | What it covers | Where it went |
|---|---|---|
| `2026-12-16-harmony.md` | Voicing methods, moves between chords, and modern theory, from about seventy-five pages; written before this repository, added on 2026-12-22 | Context; no decision cites it |
| `2026-12-16-makers-manuals.md` | What the manuals of the Orchid, HiChord, Chordcat, Omnichord, M8 and Push 3 say their controls do; added on 2026-12-22 | Context; no decision cites it |
| `2026-12-17-key-length.md` | Key lengths on pianos, organs, harpsichords, accordions, mini keyboards and the Orchid, and what players say about short keys | D-005, D-006, the `[keys]` dimensions |
| `2026-12-17-key-mechanisms-and-stacked-rows.md` | How stacked manuals nest; synth keybeds, pivot against visible key; short keys on long levers; double-keyboard pianos and terraced layouts | D-001, D-004, D-009 |
| `2026-12-17-keys-and-controls/` | Six reports run together, and a seventh agent's check of them: straight-down mechanisms, weighted feel in short travel, sensing, key lights, grooveboxes and menu diving, ring-lit encoders and other controls | D-004, D-010 to D-013, D-015 to D-022, D-025 |
| `2026-12-17-wheel-and-screen/` | Five reports run together: the Orchid's key and voicing controls, named holds on other instruments, motor-made feel for the wheel, human factors of modes and reading, small screens and glass | D-033 to D-035, D-037, HP-5 |
| `2026-12-17-review-of-revision-4.md` | 21 findings against revision 4, each tested by a second agent (19 confirmed, 2 in part) | Revision 5 |
| `2026-12-17-second-review-of-revision-4.md` | An independent review of the same revision | Revision 5 |
| `2026-12-18-key-widths-and-mechanisms.md` | Key widths against standards and finger sizes, pivots against level keys, felt mass, hinges, prices, reviews | D-007, D-008, D-010, D-044, HP-6, S-32 to S-41 |
| `2026-12-18-key-widths-and-mechanisms-notes.md` | Every claim behind the report above, with its URL and exact quote | The report above |
| `2026-12-19-audit/` | The audit the owner asked for on 2026-12-19, written by Claude from the reports beside it: `1-design.md`, `2-possibility-space.md`, `3-experience.md`, `4-only-this.md`, `5-cost.md`; the costed parts list `parts.md`, rendered from `parts.toml` by `tools/parts.py`; and in `agents/` seven research reports as handed back (the key's feasibility, the keybed and making it, lights and sensors, processor and power, body and finish, and two on what is on sale) | D-046 to D-059, HP-8, HP-9, Q-18 to Q-21, S-42 to S-51 |
| `2026-12-22-face/` | The two layouts of the right-hand section the owner refused, the pictures, a real-size print, every job without a home, and leads | R-32, R-33, D-072, D-075 to D-078, Q-23 |
| `2026-12-25-artists-from-loop-to-song.md` | What producers, loop-station performers and Session View players say they do between the first loop and the second section, in their words, and what it settles in D-093. Read by Claude itself; pages, not videos | R-39, Q-27, D-093, S-68 to S-72 |
| `2026-12-24-sessions-and-metres/` | How Ableton's Live, Push and Move and eight other instruments make, show and switch loops and handle time signatures; a comparison with this design; the options for the rings, the strip and sections; profit sums; a picture. Read by Claude itself, with no agents | R-38, Q-11, Q-25, D-093, D-094, S-61 to S-67 |
| `2026-12-24-ux-possibility-space.md` | A map of what the experience could be across the five roles the owner named: eight seats, and four things the instrument can do for each. Written by Claude from the spec and the audit, with no new reading; nothing in it is tried or decided | R-37, Q-26 |
| `2026-12-24-hands/` | What the owner's hands do (R-36), what that changes in D-079 and D-080, and the wider direction proposed in reply, with a picture. Written by Claude; a direction under discussion | R-36, Q-24, Q-25 |
| `2026-12-22-model/` | The answer proposed to Q-23, drawn whole: how it plays, the 3D model as source files and STEP, its parts list, four strength estimates, and what a safety check found. Written by Claude, with no agents | R-34, R-35, D-079 to D-092, Q-24, S-52 to S-60 |

## Reading the tags

The agents marked how they knew each thing:

- **[page]**, or confidence **read**: wording returned for a page the agent fetched. Pages were read through a summarising page reader, so wording can drift; where a report says a quote was matched against a direct copy, it was checked character by character.
- **[WF]**: a quote seen only through that page reader, because a direct fetch was refused.
- **[search]**: seen only in a search result, often the search engine's paraphrase.
- Confidence **inferred**: not read straight off a page: from a search excerpt, a secondary source, or the agent's reading of what a page implies.
- **[mine]** or **[MINE]**: the agent's own arithmetic or reading. No source states it.
- **[memory]**: the agent's own unverified recall, not read anywhere in the session.

Each report lists the pages it could not read. Sites that refused automated reading were left alone.

## Not here

- The hand-geometry agent of 2026-12-17 stopped at a usage limit before reporting. Its ground was covered again by the key-widths report of 2026-12-18.
- The research and audit for the rich chords and the colours, 2026-12-18 (seven agents), returned nothing for the same reason. That work was done directly instead: `drawings/chords.js` measures every chord on the staff (D-040), and `tools/colours.py` measures the colours (D-041).
- The owner's original brief. The requirements in the spec quote it in the owner's words.
