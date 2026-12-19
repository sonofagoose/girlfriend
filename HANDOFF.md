# Hand-off

For a session that has seen none of the work so far. Written on 2026-12-19 at revision 8 of the spec. Wherever this page and the spec differ, the spec is right.

## The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid (305 × 190 × 50 mm), on which one person builds a looping band live, layer by layer, plays over it, and can walk away to play guitar while it loops. Smaller and more elegant than the Orchid is the owner's hard constraint (R-02). As proposed, seven tracks share one clock: Drums, Bass, Chords, Lead and Pad, which the keys play, drums included (R-17), and a microphone and a line input (D-024; Pad is Claude's guess, Q-12). It runs Sonido, the owner's own Rust audio engine. It teaches harmony as it is played: the screen's border is the circle of fifths shaped to a rectangle, lit with the key's chords, and its middle writes each chord on a double staff. As proposed, the body is 266 × 154 mm, 71% of the Orchid's footprint, 14 mm tall at the front edge and 44 at the hood. It has no name yet.

The plan is the owner's (D-026): a free plugin with the same interface first, then a hardware campaign.

## Read in this order

1. This page.
2. `spec/SHEET.md`, or `spec/sheet.pdf` to print: the whole design, every line marked as the owner's, proposed or open.
3. `spec/instrument.toml`: the source of truth. Requirements in the owner's words; the design; every decision with its reasons, cost, elegance and alternatives; open questions; hard problems; sources.
4. `drawings/*.png`: the face, side and a key cut through; the hood's states; the screen and its options; the bar-light options; chords on the staff; the colour audit.
5. `research/README.md`, and the reports it lists, wherever a decision's evidence matters.
6. `git log`: one commit per revision, each saying what changed and why.
7. `CLAUDE.md`: the rules for working here.

## What is settled

Of the spec's 45 decisions the owner has made 14; 30 are proposed and 1 is superseded. The sheet's decision log marks each one. The owner's 14:

- two stacked rows of keys (D-001), played by one left hand across both rows with the right hand free (D-002), and identical, 50 mm long, in both rows (D-005, D-006);
- a hood like the Orchid's (D-003), with no volume wheel on the side (D-018) and the bar lights on its crest, 64 in groups of four (D-021);
- loops of 16 bars by default (D-014);
- a 2.4-inch rectangular screen (D-030) whose one view has the circle of fifths as its border (D-032), in two rings, majors outside (D-031), equally thick (D-038);
- a free plugin first (D-026), and a canonical spec with no drift (D-027).

The owner's requirements, R-01 to R-22, are theirs too. The newest two, from 2026-12-19: cut production cost as far as it will go while the instrument still feels and looks high-quality and classy (R-21), and give it a character that is classy and a little groovy, a little rock-n-roll and a little psychedelic (R-22). Nothing in the design has been checked against R-22 yet.

## What is not

Everything else is Claude's proposal, waiting on the owner, or open. The proposals with the most riding on them:

- the key: straight down on a parallelogram (D-004: straight-down travel was the owner's direction, the parallelogram is Claude's, and the owner has since said that straight down need not be a hard constraint, quoted in D-044), 4 mm of travel and lower, narrower black keys (D-007), 21 mm white pitch (D-008), the back row 8 mm higher (D-009), feel from a spring, a click and a soft floor (D-010), weight from a spinning disc under each key (D-044), and a latch that frees the disc wherever the keys play Drums (D-045);
- coil sensing at 8,000 readings a second per key, with a drum mode (D-011);
- the key lights: a line of light on black keys, in the colour of the track the key plays (D-012, D-013);
- the knobs: eight endless ones with light rings (D-015), whose meaning changes only while one is held (D-016, D-017, D-019), with no faders, no touchscreen and no menus on the device (D-020, D-025);
- the open area: capture bar, undo, eight chord-type keys, voicing roller and morph wheel (D-023), with a motor in the wheel (D-035);
- the screen's layout, holds and staff (D-028, D-029, D-033, D-034, D-036, D-037, D-040), rich chords up to the thirteenth (D-039), the track colours (D-024, D-041), corners (D-042) and the wheel's ring (D-043).

Of the spec's 17 questions, 2 are answered (Q-04, Q-14) and 15 are open:

- the electronics: the processor that runs Sonido (Q-07), battery and power (Q-06), connectors (Q-09), the screen's technology (Q-08) and built-in speakers (Q-01);
- how the owner plays, asked and not yet answered: whether a fingertip slips off a narrow black key (Q-02), how a sound is chosen mid-set (Q-03), how often a melody runs past one octave (Q-05), how voicings are changed (Q-15), whether a minor key's fifth is major (Q-16), and Q-17, asked on 2026-12-18: does a beat get the keys to itself, or share them with another part? It decides D-045's mechanism;
- the rest: what the laptop editor edits (Q-10), time signatures other than 4/4 (Q-11), whether Pad is the right seventh track (Q-12), and the name (Q-13).

The spec counts 7 hard problems: 3 certain (the key's motion, the key's feel, lights readable under the hands in daylight) and 4 that apply only if an option is taken (built-in speakers, a motor in the wheel, the spinning weights, the latches).

Not started at all: a parts list with costs, CAD, the electronics, firmware on the instrument, test plans, certification and the plugin (`[deliverables]` in the spec).

## What lives outside this repository

- **The owner's original brief.** Before this repository, the owner and Claude worked in another channel from 2026-12-11 to 2026-12-16. A long hand-off document covers that time: who the owner is as a musician and how they write and perform, their rules for working, every proposal made then and what became of it, the possibility space of stacked keyboards, and research on harmony, the market, makers' manuals and keys. It holds personal details, so it is never committed here. Ask the owner to attach it. The requirements in the spec quote it in the owner's words.
- **The owner's other repositories,** Sonido among them. The spec says what the instrument needs from Sonido; Sonido's code is not here.
- **Screenshots of the owner's circle-of-fifths phone app** (S-20), which the screen's colours and staff come from. Described in the spec, not kept.

## Starting an audit

On 2026-12-19 the owner asked for a session to audit, in their words: "the design, possibility space, UX, What problems this system could solve that no other system can, and ridiculously reduce production cost while maintaining a product that feels and looks high-quality and classy and a little groovy, a little rock-n-roll, and a little psychedelic".

What such a session has to work with, and where:

- **The design:** the sheet, the spec's decisions with their alternatives, the drawings, and the reviews in `research/`.
- **The possibility space:** each decision's alternatives in the spec, and the brief's account of what was tried before this repository and why it was set aside.
- **The experience:** the interaction principle in the spec's `[interaction]`, the holds (D-016 to D-019, D-034), the screen's scenes in `drawings/screen.png` and `drawings/hood-states.png`, and the owner's live performance as the brief tells it.
- **What only this could solve:** the requirements, the Orchid research in `research/2026-12-17-wheel-and-screen/orchid.md`, and the brief's market research.
- **Cost:** almost nothing yet. There is no parts list. The spec's `cost` fields are mostly Claude's estimates, not prices. The few real prices are mostly one-off or retail: Fatar's keybeds (S-38), 2.4-inch panels (Q-08; S-30 has one price at 1,000) and a hobby motor for the wheel (S-29). Building a costed parts list from the spec is the first job.

Write findings into the spec as `proposed` decisions, never straight into the design, and save the audit's evidence under `research/`.
