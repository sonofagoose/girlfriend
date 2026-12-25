# Hand-off

For a session that has seen none of the work so far. Rewritten on 2026-12-22 at revision 14 of the spec, when the owner moved the work to a new session, and brought up to date at revision 15 that day, at revisions 16 to 18 on 2026-12-24 and at revisions 19 to 22 on 2026-12-25. Wherever this page and the spec differ, the spec is right.

## Start here

The owner wants the ultimate version of this instrument. They refused two layouts of its face and asked for it to be designed again, as a whole (Q-23). On 2026-12-22 they then asked for the 3D model and the full product spec, once the parts, the design and the way it is played were worked out (R-34). That work is done: D-079 to D-092, all proposed, drawn whole and priced in `research/2026-12-22-model/`.

**Where it stands (2026-12-24).** The owner saw it and answered with their hands, and a push (R-36):

> Dude... I might put a root on the bass via pinky and then on the upper keyboard maybe play the 3rd and 5th of the chord and then maybe solo or melody with my right hand on the right side of the upper keyboard.. Like.. embrace the true possibility space of what this hardware could enable with all it's potential... Be ambitious.

So D-079 and D-080 describe one way of playing, and the owner has several, with all ten fingers on keys. A wider direction went back the same day and **waits for their reaction**: play it like a piano, and it hears a band. It is in `research/2026-12-24-hands/README.md`, with a picture. It is not written as decisions: the owner wants a direction talked through first. Q-25 went with it: when that three-part thing finally sits, what do their hands do in the next ten seconds?

The owner did not answer either. They asked next for the whole possibility space of the experience across five roles: jamming alone or with others, the songwriter's tool, the music teacher, the standalone production tool, and the most fun little magical thing (R-37). The map written in answer is `research/2026-12-24-ux-possibility-space.md`: eight seats, and four things the instrument can do for each (cover, show, keep, share). Q-26 went with it: when they jam with other people, who is there and what are they playing?

**The owner's reply cut that map down (R-38).** No microphone of its own. No part that carries on by itself. No surprises and no AI. Look at how Ableton's Session View does it; ask whether the rings as pie timers and the 64-light strip are the best way, and what happens outside 4/4; research the rivals; stay very profitable. Claude read the manuals itself. The reading, a comparison with nine rivals, the options and the profit sums are in `research/2026-12-24-sessions-and-metres/README.md`, with a picture. Two proposals came of it and **wait for the owner's reaction**: Session View folded onto the eight knobs and the eight (D-093), and a strip of 80 even lights that forms any metre (D-094, which would change the owner's D-021). Q-26 is still open.

**Then (2026-12-25).** Asked what their hands do in Session View between the first loop and the second section, the owner said they did not know, and to see what artists say (R-39, Q-27). Claude read it: `research/2026-12-25-artists-from-loop-to-song.md`. Most make the loop into a long block and take parts away; song people keep a loop for each section and switch; improvisers start from nothing and keep adding. D-093 was amended to match: a track with nothing of its own in a section plays on, a section can be made by mutes alone, and the last layer can be taken off. 

**The owner's first yes to it (R-40, D-095).** Asked whether sections made by copying and muting, and tracks that play on unless changed, sat right, the owner said: "Yeah that sits right, go with it". Those two rules are now the owner's, as D-095, and D-085 is superseded. The yes was taken for exactly what was asked. 

**Then the owner's yes to both (R-41).** Asked whether the session layout on the knobs and the eight, and the 80-light strip, should be theirs as well: "Yeah go with both". D-093 and D-094 are the owner's, and are in the design sections: `[tracks.clips]`, `[tracks.sections]`, `[tracks.keeping]` and `[hood.bar_indicator]`. D-094 amends the owner's own D-021. The drawings draw the even strip, the checker holds its count, and the 3D model and its parts list have it too.

**What still waits for the owner:** the top-note chords (D-079), the place of the wheel and the eight (D-080), the sound on an empty knob (D-082, which loses its kinds of sound on the eight), the key and tempo holds (D-083, and with them the gesture that chooses the metre), the wheel's push for volume and stop (D-084), the hardware (D-086 to D-092), the look's touches, and what the pedal's second switch does (Q-28). Q-26 is open too. Two gaps in D-093 are marked not settled in its note: how the length is set for a new clip on a knob that already holds loops, and how a push of the wheel that picks a section is kept from also stopping the band.

**What was proposed on 2026-12-22.** You play the outside of the chord; it plays the inside. One left hand gives the root on the front row and the top note on the back row, and the instrument fills in the notes between (D-079). The right hand has one home: thumb on the wheel, fingers on the eight (D-080). Red on a knob's ring means a click keeps what was just played (D-081). The sound is found on an empty knob (D-082). The first loop sets the key and the tempo, and one finger across two chord keys changes them (D-083). Push the wheel for volume, stop and start (D-084). A new section is new chords (D-085, since superseded by the owner's D-095). D-086 to D-092 are the hardware.

**If the direction lands,** write it as proposed decisions, say what becomes of D-079 to D-085, and redo the model's playing pages. The hardware of D-086 to D-092 changes only if the back row grows. **If it doesn't,** their words come first, and the lesson below still holds.

**What went wrong before.** Both refused layouts began with a list of functions and gave each one a control. The owner asked for the reverse, in these words:

> Sound, key, tempo, volume... Do those REALLY need to be dedicated buttons? A shift button taking up that much space is ... (R-33)

> Did you forget to explore the possibility space of a shift button and also forget to holistically explore the overall experience-space of using this instrument with two human hands? Also consider the optimal shape and form of the rings around the knobs acting as pie timers... (R-32)

Begin with two hands and a whole session, from finding a sound to walking off with a guitar, and make every function prove it needs a control. `research/2026-12-22-face/README.md` has the two refused layouts, every job and how often it comes up, and leads.

**What stands, and can be built on:** two rows of keys, the hood, the screen, eight knobs that are eight free tracks, a loop whose chords change while it plays, and one rule for every control: hold a thing, pick with the eight, turn the wheel.

## How the owner works

- **Talk before writing.** Propose a direction in a few short paragraphs, let the owner react, argue it once and well, then take their verdict. No full design until they say a direction makes their stomach flip. No idea has had those words yet; the best so far were "I totally agree with you" (D-062) and "Sounds good to me" (D-071).
- **Say two things up front** about any direction: where the production power is (sampling, arrangement, sound), and how many hard problems it has. If the power is only accompaniment, it is the wrong direction. Count hardware only (R-28). The count today is three.
- **The whole, not the part** (R-30). Show the whole face and both hands for every change.
- **When the owner does not know, read what artists do** (R-39), as with harmony. Do not press them for a habit they do not have.
- **No surprises, no AI** (R-38). Nothing guesses what was meant, and nothing plays by itself. Ableton's Session View is the owner's model for managing loops.
- **Design for a player.** All ten fingers on the keys is the owner's normal state (D-002, R-36). A design that parks a hand on the controls is too small.
- **Ambition first.** Never shrink or steer the design because something is slow or hard to build. Keep figures honest and marked as estimates.
- **Ask what their hands do,** one real question at a time. Not either-or questions: three in a row came back as "either". Never ask for a favourite chord, sound or progression to design from; they refused that, rightly.
- **A picture helps.** They wanted to see the face before judging it. They said "Not yet" to a version to play in the browser.
- **Read the manual** before leaning on another product's controls, and say which ones were not read (`research/2026-12-16-makers-manuals.md`).
- Take harmony methods from established players and teachers (`research/2026-12-16-harmony.md`). The instrument teaches as it is played (R-04).

## The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid (305 × 190 × 50 mm), on which one person builds a looping band live, layer by layer, plays over it, and can walk away to play guitar while it loops. Smaller and more elegant than the Orchid is a hard constraint (R-02). It is as much for production and songwriting as for performance (R-29). It runs Sonido, the owner's own Rust audio engine, and patches come from Sonido's web editor (D-068).

Eight knobs on the hood are eight tracks that hold anything, in any order, each loop its own length, all on one clock (D-060), and any of them can be the sound engine or a sampler (D-061). The screen's border is the circle of fifths shaped to a rectangle, lit with the key's chords, and its middle writes each chord on a double staff. In the spec's design sections the body is 266 × 154 mm, 71% of the Orchid's footprint, 14 mm tall at the front edge and 44 at the hood; as modelled it is 262 × 156.5 × 47.8 mm with its ends and feet (D-087). It has no name yet.

The plan is the owner's (D-026): a free plugin with the same interface first, then a hardware campaign.

**A performance, as the owner described it on 2026-12-16.** Walk on, play around until a chord progression turns up, and loop it. The chords stop and a drum beat comes in on time, played in or ready made. A bass line, played or following the chords. Then sing into a microphone through the effects, one hand on the microphone and the other on the morph. Bring the chords back, or play them by hand. Leave it looping and play a melody, or let go of it altogether and play a guitar solo, perhaps looping the guitar too. `research/2026-12-19-audit/3-experience.md` walks an earlier design through this.

## Read in this order

1. This page, then `research/2026-12-25-artists-from-loop-to-song.md`, `research/2026-12-24-sessions-and-metres/README.md`, `research/2026-12-24-ux-possibility-space.md` and `research/2026-12-24-hands/README.md`, then `research/2026-12-22-model/README.md` and `how-it-plays.png` beside it, then `research/2026-12-22-face/README.md`.
2. `spec/SHEET.md`, or `spec/sheet.pdf` to print: the whole design, every line marked as the owner's, proposed, open or refused.
3. `spec/instrument.toml`: the source of truth. Read the requirements closely: they are in the owner's own words.
4. `drawings/*.png`. The face and the hood's states still show the refused hold keys (D-072), marked as refused. The other drawings still show seven named tracks and Master on knob 8.
5. `research/2026-12-19-audit/`: the audit, in five parts, and the costed parts list (`parts.md`). Then `research/README.md` and the reports it lists, wherever a decision's evidence matters.
6. `git log`: one commit per revision, each saying what changed and why.
7. `CLAUDE.md`: the rules for working here.

## What is settled

Of the spec's 95 decisions the owner has made 22; 66 are proposed, 5 superseded and 2 rejected. The owner's 22:

- two stacked rows of keys (D-001), played by one left hand across both rows with the right hand free (D-002), and identical, 50 mm long, in both rows (D-005, D-006);
- a hood like the Orchid's (D-003), with no volume wheel on the side (D-018) and the bar lights on its crest, 80 in one even row that forms any metre, 16 groups of four in 4/4 (D-021, D-094);
- loops of 16 bars by default (D-014);
- a 2.4-inch rectangular screen (D-030) whose one view has the circle of fifths as its border (D-032), in two rings, majors outside (D-031), equally thick (D-038);
- a free plugin first (D-026), and a canonical spec with no drift (D-027);
- a body of metal and smoked glass (D-054; its six touches still wait);
- eight tracks that hold anything (D-060), any of them the sound engine or a sampler (D-061);
- patches made in Sonido's web editor and loaded onto it (D-068);
- one rule for every control: hold a thing, pick with the eight, turn the wheel (D-071; the grammar only);
- Ableton's Session View folded onto the eight knobs and the eight: eight clips a track, eight sections, and a keep that never guesses (D-093);
- a section is a copy with parts taken away, and a track plays on unless it is changed (D-095).

The requirements, R-01 to R-41, are the owner's too.

## What is not

Everything else is Claude's proposal, waiting on the owner, or open. The newest, D-079 to D-092, are under "Start here"; where one would replace or amend an older proposal it says so. The older proposals with the most riding on them:

- **The key.** The owner wants the most comfortable compact key that is cheap to make and good to play, near familiar mini keys (R-26). Proposed: a mini-key face over the magnetic switches gaming keyboards use (D-051), about 25 dollars of key parts at 1,000 instruments against 51 for the parallelogram (Claude's estimates). It would replace D-004, D-010, D-011, D-044 and D-045. White pitch 21 mm (D-008), low narrow black keys (D-007), the back row 8 mm higher (D-009).
- **The loop whose chords change** (D-062). The owner agreed to the direction; how it works is Claude's and nobody has heard it. Each part remembers its place in the chord, so 16 bars built once can become a verse and a chorus.
- **Keeping a part** is now the owner's (D-093), which amends D-064 and D-046. Still proposed beside it: a muted loop keeps its place (D-067).
- **The knobs at rest** (D-016): turn for level, click to mute, push and turn for the filter. D-078 would give push-and-turn to undo and takes, so one of the two has to move.
- **The rings as pies:** closed, one slice a bar, all meeting at 12 (D-077).
- **The chord types** in two rows of four (D-076), and a dark key keeping what a lit one brings back (D-073).
- **The wheel:** 44 mm, ticks, no motor (D-052). At rest it morphs, and pressing gives more.
- **The room** (D-063), a loop cut across the keys (D-066), one patch for the whole sound (D-070), finishing on it or in Ableton (D-074).
- **The key lights** (D-012, D-013), the screen's layout and holds (D-028, D-029, D-033, D-034, D-036, D-037, D-040), rich chords (D-039), the colours (D-041).
- **The electronics:** an RK3566 that sleeps and never switches off (D-057), two cells in the hood (D-058) or a flat battery under the back row (D-089), the back panel (D-053).

Of the spec's 28 questions, 7 are answered and 21 are open. The ones that change the design most: who is there when the owner jams with others (Q-26), how often a melody runs past one octave (Q-05, asked twice), and whether it plays aloud or into headphones (Q-01). Q-21, Q-22 and Q-23 have proposed answers.

**Three hard problems, all hardware:** the key's motion (HP-1), its feel (HP-2), and lights readable under the hands in daylight (HP-3). HP-4 to HP-7 count only if an option that causes them is taken. HP-8 to HP-12 are software: judged by ear and hand, not counted (R-28).

CAD has started: the 3D model, which is not a production drawing. Not started at all: the electronics, firmware on the instrument, test plans, certification and the plugin (`[deliverables]` in the spec).

## What lives outside this repository

- **The owner's original brief.** A long document covering 2026-12-11 to 2026-12-16: who the owner is as a musician and how they write and perform, every proposal made then and what became of it, the possibility space of stacked keyboards, and research on harmony, the market, makers' manuals and keys. It holds personal details, so it is never committed here. Ask the owner to attach it. The requirements in the spec quote it in the owner's words.
- **The owner's other repositories,** Sonido among them. The spec says what the instrument needs from Sonido; Sonido's code is not here. As read on 2026-12-22: it has a looper, stretch, grain and pitch effects but no sampler instrument, and its patch format describes effect rigs, not synths.
- **The live 3D model,** which can be played, opened and built step by step on screen. It is private to the owner: ask them for the link. Its source files are in `research/2026-12-22-model/source/`.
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

## Working notes

- **Three tests would settle more than any further paper**: a tray of real magnetic key switches (D-051); Sonido's worst case timed on a cheap RK3566 board (D-057); and keeping a part by clicking a knob, tried in the plugin (D-046, D-064, D-026). For the face, a print at real size costs a sheet of paper (`research/2026-12-22-face/real-size-print.pdf`).
- **The parts lists are data.** Change `parts.toml` in `research/2026-12-22-model/` (the instrument as modelled) or `research/2026-12-19-audit/` (the audit's three builds) and run `python3 tools/parts.py`; it works out every sum. `python3 tools/parts.py --check` fails if either `parts.md` is stale.
- **Rendering.** Revisions 15 to 22 were rendered with Playwright and its Chromium, and every label fitted its room. The sessions from 2026-12-19 up to revision 14 had no browser, so their pictures were checked only by eye.
- **No subagents.** On 2026-12-22 the owner asked for no more of them on this work. It holds until they ask for them again, whatever `CLAUDE.md` says about research.
- **The eight slots in the drawings** come from `drawings/slots.js`: what each slot holds, its loop length, and the pie each ring shows at a given bar. The spec's `[tracks]` list still names seven fixed tracks; its `redraw` row says so.
- **What the audit could not do**: get a single quote; read a price for the processor; find a page on Negative's Rotation Station; time Sonido on any chip; feel a key.
