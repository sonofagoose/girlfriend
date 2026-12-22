# Hand-off

For a session that has seen none of the work so far. Written on 2026-12-19 at revision 10 of the spec, after the audit of that day, and brought up to date on 2026-12-22 at revision 13. Wherever this page and the spec differ, the spec is right.

## The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid (305 × 190 × 50 mm), on which one person builds a looping band live, layer by layer, plays over it, and can walk away to play guitar while it loops. Smaller and more elegant than the Orchid is the owner's hard constraint (R-02). As proposed, seven tracks share one clock: Drums, Bass, Chords, Lead and Pad, which the keys play, drums included (R-17), and a microphone and a line input (D-024; Pad is Claude's guess, Q-12). It runs Sonido, the owner's own Rust audio engine. It teaches harmony as it is played: the screen's border is the circle of fifths shaped to a rectangle, lit with the key's chords, and its middle writes each chord on a double staff. As proposed, the body is 266 × 154 mm, 71% of the Orchid's footprint, 14 mm tall at the front edge and 44 at the hood. It has no name yet.

The plan is the owner's (D-026): a free plugin with the same interface first, then a hardware campaign.

## Read in this order

1. This page.
2. `spec/SHEET.md`, or `spec/sheet.pdf` to print: the whole design, every line marked as the owner's, proposed or open.
3. `spec/instrument.toml`: the source of truth. Requirements in the owner's words; the design; every decision with its reasons, cost, elegance and alternatives; open questions; hard problems; sources.
4. `drawings/*.png`: the face, side and a key cut through; the hood's states; the screen and its options; the bar-light options; chords on the staff; the colour audit.
5. `research/2026-12-19-audit/`: the audit, in five parts, and the costed parts list (`parts.md`). Then `research/README.md` and the reports it lists, wherever a decision's evidence matters.
6. `git log`: one commit per revision, each saying what changed and why.
7. `CLAUDE.md`: the rules for working here.

## What is settled

Of the spec's 59 decisions the owner has made 14; 44 are proposed and 1 is superseded. The sheet's decision log marks each one. The owner's 14:

- two stacked rows of keys (D-001), played by one left hand across both rows with the right hand free (D-002), and identical, 50 mm long, in both rows (D-005, D-006);
- a hood like the Orchid's (D-003), with no volume wheel on the side (D-018) and the bar lights on its crest, 64 in groups of four (D-021);
- loops of 16 bars by default (D-014);
- a 2.4-inch rectangular screen (D-030) whose one view has the circle of fifths as its border (D-032), in two rings, majors outside (D-031), equally thick (D-038);
- a free plugin first (D-026), and a canonical spec with no drift (D-027).

The owner's requirements, R-01 to R-22, are theirs too. The newest two, from 2026-12-19: cut production cost as far as it will go while the instrument still feels and looks high-quality and classy (R-21), and give it a character that is classy and a little groovy, a little rock-n-roll and a little psychedelic (R-22). The audit of 2026-12-19 checked the design against both; D-054 and D-055 are what it proposes.

## What is not

Everything else is Claude's proposal, waiting on the owner, or open. The proposals with the most riding on them:

- the key: straight down on a parallelogram (D-004: straight-down travel was the owner's direction, the parallelogram is Claude's, and the owner has since said that straight down need not be a hard constraint, quoted in D-044), 4 mm of travel and lower, narrower black keys (D-007), 21 mm white pitch (D-008), the back row 8 mm higher (D-009), feel from a spring, a click and a soft floor (D-010), weight from a spinning disc under each key (D-044), and a latch that frees the disc wherever the keys play Drums (D-045);
- coil sensing at 8,000 readings a second per key, with a drum mode (D-011);
- the key lights: a line of light on black keys, in the colour of the track the key plays (D-012, D-013);
- the knobs: eight endless ones with light rings (D-015), whose meaning changes only while one is held (D-016, D-017, D-019), with no faders, no touchscreen and no menus on the device (D-020, D-025);
- the open area: capture bar, undo, eight chord-type keys, voicing roller and morph wheel (D-023), with a motor in the wheel (D-035);
- the screen's layout, holds and staff (D-028, D-029, D-033, D-034, D-036, D-037, D-040), rich chords up to the thirteenth (D-039), the track colours (D-024, D-041), corners (D-042) and the wheel's ring (D-043);
- the audit's 14 proposals of 2026-12-19 (D-046 to D-059), listed under "The audit" below. Three of them would replace earlier proposals if the owner takes them: D-050 (D-044 and D-045), D-051 (D-004, D-010, D-011, D-044 and D-045) and D-052 (D-035).

Of the spec's 21 questions, 2 are answered (Q-04, Q-14) and 19 are open:

- the electronics: the processor that runs Sonido (Q-07), battery and power (Q-06) and connectors (Q-09), each now with a proposal (D-057, D-058, D-053); the screen's technology (Q-08), built-in speakers (Q-01), and whether the hood holds everything asked of it (Q-21);
- how the owner plays, asked and not yet answered: whether a fingertip slips off a narrow black key (Q-02), how a sound is chosen mid-set (Q-03), how often a melody runs past one octave (Q-05), how voicings are changed (Q-15), whether a minor key's fifth is major (Q-16), and Q-17, asked on 2026-12-18: does a beat get the keys to itself, or share them with another part? It decides D-045's mechanism, and costs nothing if D-050 or D-051 is taken;
- the rest: what the laptop editor edits (Q-10), time signatures other than 4/4 (Q-11), whether Pad is the right seventh track (Q-12), the name (Q-13), which of the audit's further directions is worth more than a paragraph (Q-18), what survives sleep and a flat battery (Q-19), and what a looped voice does when the tempo changes (Q-20).

The spec counts 9 hard problems: 5 certain (the key's motion, the key's feel, lights readable under the hands in daylight, and the two the audit found missing: capture that takes what you meant, and a bass that follows the chords and still grooves) and 4 that apply only if an option is taken (built-in speakers, a motor in the wheel, the spinning weights, the latches).

Started on 2026-12-19: a parts list with costs (`research/2026-12-19-audit/parts.md`). Not started at all: CAD, the electronics, firmware on the instrument, test plans, certification and the plugin (`[deliverables]` in the spec).

## What lives outside this repository

- **The owner's original brief.** Before this repository, the owner and Claude worked in another channel from 2026-12-11 to 2026-12-16. A long hand-off document covers that time: who the owner is as a musician and how they write and perform, their rules for working, every proposal made then and what became of it, the possibility space of stacked keyboards, and research on harmony, the market, makers' manuals and keys. It holds personal details, so it is never committed here. Ask the owner to attach it. The requirements in the spec quote it in the owner's words.
- **The owner's other repositories,** Sonido among them. The spec says what the instrument needs from Sonido; Sonido's code is not here.
- **Screenshots of the owner's circle-of-fifths phone app** (S-20), which the screen's colours and staff come from. Described in the spec, not kept.

## The audit of 2026-12-19

The owner asked for an audit in five parts. It is in `research/2026-12-19-audit/`: one report a part, the costed parts list, and the seven research reports behind them in `agents/`. Nothing in it is canon. Every finding that would change the design is a proposed decision in the spec.

What it found, in short:

- **The design** (`1-design.md`). The mixing row, one knob a part, is the best thing in it. Three things the owner asked for have no control: a ready-made beat (R-13), the automatic bass (R-12), and a loop of the voice or the guitar. Capture is one sentence. The keys carry four untested inventions at once, and the wheel's motor does not fit the body. Five certain hard problems, not three.
- **The possibility space** (`2-possibility-space.md`). The three strongest directions: the band that fills itself (D-046, D-047, D-048), the key from keyboard switches (D-051), and a row that plays the looped voice (Q-18).
- **The experience** (`3-experience.md`). The owner's performance walked through the design: 14 presses, 5 holds, 10 trips off the keys, 4 moves that need two hands, and 4 of the performance's own steps that cannot be done.
- **What only this could solve** (`4-only-this.md`). Nine claims hold against what is on sale, among them the circle of fifths always in view, a live staff, a chord instrument that takes a voice and a guitar, and recording only after the fact. Six do not, among them the automatic bass and size alone.
- **Cost** (`5-cost.md`, `parts.md`). As proposed, about 209 dollars of parts at 1,000 instruments and 140 at 10,000, with 195,000 to 415,000 dollars paid once. The leanest build that still feels right: about 179 and 127, with 81,000 to 184,000 paid once. No price is a quote; most are Claude's estimates.

The 14 proposals: what Capture takes (D-046); a click on an empty track fills it (D-047); a footswitch socket (D-048); a hold is never a click (D-049); weight from a magnet's drag in place of the discs and latches (D-050); the key from keyboard switches (D-051); a wheel that ticks (D-052); the back panel (D-053); a body of metal and glass, and its character (D-054); cheaper parts the player never meets (D-055); the screen names the knobs under a hold (D-056); a processor that sleeps and never switches off (D-057); two cells in the hood (D-058); what the keys play when it wakes (D-059).

What the next session should know:

- **The owner's answer since:** asked whether they loop a part in one pass or go round until it sits, they said "Round until it sits" (R-23). D-046 was rewritten round it at revision 10; it is still proposed.
- **Since, at revision 11 (2026-12-22):** the owner made the eight knobs eight free slots, each loop its own length, timed like Ableton's pie timers (R-24, D-060); any slot can be the sound engine or a sampler (R-25, D-061); the metal-and-glass body is theirs (D-054; its six touches still wait); and they asked for the most comfortable compact key that is cheap to make (R-26). They agreed to a direction: a loop whose chords change while it plays (D-062, its working still proposed). Proposed with it: the room (D-063), play then click an empty knob (D-064), Master on the thumb bar (D-065), a loop across the keys (D-066), a muted loop keeps its place (D-067). Eight certain hard problems now (HP-10 to HP-12 added). The drawings still show seven named tracks and Master on knob 8; they need redrawing for D-060 (Q-22).
- **At revision 12 (2026-12-22):** the owner does not count software work as a hard problem (R-28), so the count is three, all hardware; HP-8 to HP-12 stay listed, not counted. Patches and rigs are made in Sonido's web editor and loaded onto the instrument, and a sound is found either way (R-27, D-068). Proposed: a Sound key beside Key and Voicing (D-069) and one patch for the whole sound (D-070).
- **At revision 13 (2026-12-22):** the owner's: as powerful for production and songwriting as for performance (R-29); everything designed as a whole (R-30); a song finished on it or elsewhere (R-31); and one rule for every control, hold a thing, pick with the eight keys, turn the wheel (D-071, the grammar only). Proposed: four hold keys, Sound, Key, Voicing and Song, with Undo in the Capture bar's place (D-072, replacing D-065 and D-069); a dark key keeps and a lit one brings back (D-073); finishing on it or in Ableton (D-074). D-072 lists what is not worked out (volume, start and stop beside tap tempo, takes needing both hands, dark keys in daylight). `drawings/face.png` and `drawings/hood-states.png` are redrawn with eight slots, pie rings and the proposed right hand, marked as proposed; the other drawings are not.
- **Three tests would settle more than any further paper**: three keys on a bench (D-050) and a tray of real key switches (D-051); Sonido's worst case timed on a cheap RK3566 board (D-057); and Capture and the track clicks tried in the plugin (D-046, D-047, D-026).
- **The parts list is data.** Change `research/2026-12-19-audit/parts.toml` and run `python3 tools/parts.py`; it works out every sum. `python3 tools/parts.py --check` fails if `parts.md` is stale.
- **Rendering without a browser.** The session of 2026-12-19 had no Chromium. It printed `spec/sheet.pdf` with WeasyPrint and made the drawings' PNGs with librsvg, at the same sizes; the pictures match the earlier ones to the eye. The drawings' own check that every label fits its room runs in the browser and did not run; only the revision number changed in them. Render again with Playwright when it is there.
- **What the audit could not do**: get a single quote; read a price for the processor; find a page on Negative's Rotation Station; time Sonido on any chip; feel a key.
