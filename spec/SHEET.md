# Spec sheet

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live, layer by layer, plays over it, and can walk away to play guitar while it loops. It runs Sonido, the owner's Rust audio engine, and teaches harmony as it is played.

Revision 22, 2026-12-25. Name: untitled. Rendered from spec/instrument.toml by tools/sheet.py; never edited by hand. Where this sheet and the spec differ, the spec is right.

95 decisions: 22 owner, 66 proposed, 2 rejected, 5 superseded. 41 requirements in the owner's words. 28 questions, 21 open and 7 answered. 12 hard problems, 3 of them certain, 4 only if an option that causes them is taken, and 5 in software, listed and not counted.

| Status | Means |
|---|---|
| **owner** | the owner decided it |
| proposed | Claude proposed it; the owner has not said yes yet |
| open | undecided |
| superseded | replaced by a later decision |
| rejected | the owner said no |
| reference | a fact about another instrument, for comparison; not design |

*Sizes are in millimetres and weights in grams unless a name says otherwise. A line carries its part's status, unless it names the decision or the open question it rests on: then it carries that one's.*

## At a glance

| Item | Value | Status | Rests on |
|---|---|---|---|
| Size | 266 × 154 mm; 14 mm tall at the front edge, 44 mm at the hood | proposed | D-005 (owner), D-006 (owner), D-008 (proposed), D-018 (owner), D-030 (owner) |
| Against the Orchid | 71% of its footprint (305 × 190 × 50 mm) | proposed | R-02 |
| Keys | 32 keys in two identical rows: front C3 to B3, back C4 to G5, the back row 8 mm higher | proposed | D-001 (owner), D-005 (owner), D-009 (proposed) |
| Key size | 21 mm white pitch (147 mm octave), 50 mm long; black keys 8.5 mm wide and 6.5 mm high; 4 mm travel | proposed | D-006 (owner), D-007 (proposed), D-008 (proposed) |
| Mechanism | Two short steel arms with spring-steel hinges form a parallelogram, so the key sinks level with no pivot. Nothing slides, so nothing rattles. | proposed | D-004 (proposed) |
| Feel | 50 g from the top, nearly even to the bottom; two small magnets pass each other about two thirds down: a soft click, about where a piano's hammer lets go | proposed | D-010 (proposed); pending: D-044 (proposed), D-045 (proposed), D-050 (proposed), D-051 (proposed) |
| Sensing | a flat coil in the circuit board reads the height of each key's steel carrier (inductive sensing); 8000 readings a second per key; velocity, release velocity, pressure (into the soft floor) | proposed | D-011 (proposed) |
| Key lights | one LED lights a line along the key and down its front face, so a hand does not hide it | proposed | D-012 (proposed), D-013 (proposed) |
| Tracks | Drums, Bass, Chords, Lead, Pad, Mic, Line, and Master; loops are 16 bars by default | proposed | D-024 (superseded), D-014 (owner) |
| Knobs | 8 endless knobs, 16 mm across and 25.1 mm apart, each in a ring of 15 lights; contactless (magnetic angle sensor), so they outlast mechanical encoders | proposed | D-015 (proposed) |
| Bar lights | 80 lights in one even row: one light a beat, and a light left dark is the bar line; in 4/4, 16 groups of four | **owner** | D-021 (owner), D-094 (owner) |
| Screen | a 2.4-inch rectangular screen, 320 x 240 pixels, 48.96 x 36.72 mm of picture, between knobs 4 and 5, with no ring (D-030, owner) | **owner** | D-030 (owner), D-031 (owner), D-032 (owner), D-038 (owner) |
| Open area | 105 × 50 mm: a capture bar, an undo key, 8 chord-type keys (Maj, Min, Sus, Dim, 6, 7, M7, 9), a voicing roller and a 44 mm morph wheel | proposed | D-023 (proposed) |
| Sound | Sonido (Rust): synth engines, 36 effects, rigs that morph between two settings, a theory crate (wheel of fifths, keys, chords, smallest-move chord changes) | proposed |  |
| Inputs and outputs | required: microphone in, with a preamp (R-09); line in (R-10); stereo out, left alone works as mono (R-09); MIDI clock in (R-08). Undecided: MIDI out; USB audio and MIDI; headphones; built-in speakers (Q-01); connectors | open |  |
| Power | Battery and power budget not yet discussed. A hammock means a battery. | open | Q-06 |

## Production power and hard problems

Arrangement and sampling, played live: eight tracks that hold anything, each looping at its own length on one clock (D-060), any of them the sound engine or a sampler (D-061), and, as the direction the owner agreed to, a loop whose chords can change while it plays (D-062). Sound is Sonido's engines and effects.

Hard problems: 3 certain. Three, all in the hardware: the key's motion, the key's feel, and lights read in daylight (HP-1 to HP-3). The owner does not count software work as a hard problem (R-28), so capture (HP-8), the bass (HP-9), the sampler (HP-10) and the two that come with chords changing under a loop (HP-11, HP-12) stay listed as things to judge by ear and hand, not counted. Four if the instrument has built-in speakers (see HP-4 and Q-01); one more if the wheel gets a motor (HP-5, D-035); one more if the keys get spinning weights (HP-6, D-044); one more if each key gets a latch that frees its weight (HP-7, D-045). D-051, if taken, puts one new problem in place of HP-1.

| Id | Problem | Applies | What makes it hard |
|---|---|---|---|
| HP-1 | The key's motion | always | Level, quiet and lasting through years of drumming on spring-steel hinges. Hinge fatigue is untested, and bare steel rings, so the stops must be damped. |
| HP-2 | The key's feel | always | Weight made from force (a preloaded spring, a click, a soft floor) rather than mass has to read as 'weighted' to a keyboard player and still drum well. Unproven. |
| HP-3 | Lights you can read under your hands, in daylight | always | Lines of light on black keys and lit key fronts are the answer on paper. Nobody has measured them. |
| HP-4 | A speaker beside a live microphone | only if the instrument has built-in speakers (Q-01) | Feedback in the hammock case. |
| HP-5 | A wheel smooth enough to morph and crisp enough to click | only if the wheel gets a motor (D-035) | Small motors cog: SmartKnob's 12-slot, 14-pole motor ripples every 4.3 degrees, and people feel torque ripple as small as 0.13 mN·m (S-29). Morphing needs almost none; clicks need crisp torque. It takes a motor with very little cogging, a skewed rotor or cogging compensation, and careful tuning, and such motors are scarce: SmartKnob's 'motor out of stock' issue has hundreds of comments. And proven motors this size stand 12.75 to 16 mm tall; with the sensor and the wheel the stack is about 17 to 21 mm, where the body is 14 mm tall. |
| HP-6 | A spinning weight under each key | only if the keys get D-044's discs | No keybed is known to do it. The steep cam must turn the disc smoothly and quietly through millions of presses, a steel cam on a plastic hub or the reverse; at a friction coefficient of 0.2 a 40-degree helix loses about a third of the push (Claude's sums). The disc must fit beside each key's guide and coil without upsetting the coil's reading (D-011). And felt mass slows the key's return: 150 g under the 50 g spring takes about 50 ms to come fully back, before friction (Claude's sums). |
| HP-7 | A latch under every key | only if the keys get D-044's discs and D-045's latches | 32 latches that never miss a pulse, never rattle while the keys are played, and sit beside each key's disc and coil without upsetting the coil's reading (D-011): a solenoid's magnet or a moving steel part beside the coil changes what it reads. A latch that sticks leaves a key feeling wrong for its track. No keybed is known to do it. |
| HP-8 | Capture that takes what you meant | not counted: software, which the owner does not count as a hard problem (R-28); judged by ear and hand | Nothing is recorded on purpose: after the fact, the instrument must decide which bars the player meant and where the loop starts, for notes and for sound. No hardware read makes this the only way to record (S-49). A wrong guess loses the take at the moment it matters. D-046 is a first rule; only playing will show whether it is the right one. |
| HP-9 | A bass that follows the chords and still grooves | not counted: software, which the owner does not count as a hard problem (R-28); judged by ear and hand | Following the chord's root is solved: the Orchid's bass does it, and arranger keyboards have for decades (S-50). A bass line with feel that follows chords played freely, bar by bar, with no library of styles, is not (R-12, D-047). |
| HP-10 | A sampler that plays recorded sound well | not counted: software, which the owner does not count as a hard problem (R-28); judged by ear and hand | Cutting a recorded loop of voice or guitar into pieces and playing them up and down the keys so they sound like an instrument, on the processor's budget beside every other track. Sonido has a looper, time-stretch, pitch-shift and grain effects but no sampler instrument (its code read on 2026-12-22, commit 544dc9e). |
| HP-11 | A melody that bends to new chords and still sounds like yours | not counted: software, which the owner does not count as a hard problem (R-28); judged by ear and hand | When the chords under a loop change, a looped melody or bass line has to move to fit them. Moved by rule, it can stop sounding like what was played. Moving sequenced tracks to a held chord exists (the OP-XY, S-50); keeping a played line's character is not solved. |
| HP-12 | A recorded loop whose chords clash with the new ones | not counted: software, which the owner does not count as a hard problem (R-28); judged by ear and hand | A loop of guitar or voice carries the chords it was played over. Change the chords under it and it clashes. Notes can be moved; recorded sound can only be shifted, filtered or faded, and each of those changes how it sounds. |

## The design, part by part

### Body

Status: proposed. Rests on D-005 (owner), D-006 (owner), D-008 (proposed), D-018 (owner), D-030 (owner). Proposals pending: D-087 (proposed), D-088 (proposed), D-092 (proposed).

| Item | Value | Status |
|---|---|---|
| Material | one aluminium extrusion, anodised, closed by two end cheeks; the circuit board is the face, under 4 mm of smoked cast acrylic (D-054) | **owner** |
| Width | 266 (derived: 2 x cheek + 12 naturals x pitch) | proposed |
| Depth | 154 (derived: front lip + 2 x key length + hood + back wall (150 until revision 3)) | proposed |
| Height at hood | 44 | proposed |
| Height at front edge | 14 | proposed |
| Cheek | 7 (side wall) | proposed |
| Front lip | 4 | proposed |
| Back wall | 2 | proposed |
| Side controls | none (the side volume wheel was cut, D-018) | **owner** |

#### The Orchid, for reference

Status: reference.

| Item | Value | Status |
|---|---|---|
| Width | 305 | reference |
| Depth | 190 | reference |
| Height | 50 | reference |
| Source | S-02 | reference |

### Keys

Status: proposed. Rests on D-001 (owner), D-002 (owner), D-004 (proposed), D-005 (owner), D-006 (owner), D-007 (proposed), D-008 (proposed), D-009 (proposed), D-010 (proposed), D-011 (proposed).

| Item | Value | Status |
|---|---|---|
| Layout | two rows of piano-pattern keys, the back row raised, lined up note for note an octave higher | proposed |
| Rows identical | yes (D-005, owner) | **owner** |
| White pitch | 21 (white key centre to centre; a piano is 23.6 (D-008)) | proposed |
| Key length | 50 (every key, both rows (D-006, owner)) | **owner** |
| White front | 25 (white key front, before the black keys start) | proposed |
| Black length | 25 | proposed |
| Black width | 8.5 (straight-sided, rounded top edges (D-007)) | proposed |
| Black height | 6.5 (above the white keys (D-007)) | proposed |
| Travel | 4 (straight down, the same wherever pressed (D-004, D-007)) | proposed |
| Soft floor | 0.5 (extra give at the bottom, read as pressure) | proposed |
| Step between rows | 8 (back row white surface above front row white surface (D-009)) | proposed |
| Black layout | B/12: C, D, E tails = pitch - 2/3 of a black slot; F, G, A, B tails = pitch - 3/4 of a black slot | proposed |

#### Front row

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Notes | C3 to B3 | proposed |
| Naturals | 7 | proposed |
| Keys | 12 | proposed |

#### Back row

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Notes | C4 to G5 | proposed |
| Naturals | 12 | proposed |
| Keys | 20 | proposed |
| Note | Runs on over the open area, where the right hand plays. | proposed |

#### Mechanism

Status: proposed. Rests on D-004 (proposed). Proposals pending: D-051 (proposed), D-086 (proposed).

| Item | Value | Status |
|---|---|---|
| Guide | Two short steel arms with spring-steel hinges form a parallelogram, so the key sinks level with no pivot. Nothing slides, so nothing rattles. | proposed |
| Arms prebent | by half the travel, so the hinges are flat at mid-travel | proposed |
| Same part under every key | yes | proposed |
| Stops | damped at top and bottom, so the hinges do not ring or clack | proposed |

#### Feel

Status: proposed. Rests on D-010 (proposed). Proposals pending: D-044 (proposed), D-045 (proposed), D-050 (proposed), D-051 (proposed).

| Item | Value | Status |
|---|---|---|
| Force from top | 50 (grams, a preloaded spring; about a grand piano's down-weight) | proposed |
| Force rise | nearly even to the bottom | proposed |
| Click | two small magnets pass each other about two thirds down: a soft click, about where a piano's hammer lets go | proposed |
| Moving mass | the steel carrier under the cap, about 10 g (solidity on hard hits, not piano weight) | proposed |
| No click at the top | a click at the very top would make light drum taps go unheard | proposed |

#### Sensing

Status: proposed. Rests on D-011 (proposed). Proposals pending: D-051 (proposed).

| Item | Value | Status |
|---|---|---|
| Method | a flat coil in the circuit board reads the height of each key's steel carrier (inductive sensing) | proposed |
| Rate per key (Hz) | 8000 | proposed |
| Velocity | from timed thresholds, interpolated between samples | proposed |
| Outputs | velocity; release velocity; pressure (into the soft floor) | proposed |
| Drum mode | a key fires within its first millimetre, like a pad, and fires again before it is fully up, for rolls | proposed |
| Second touch | pushing past the click can give a second sound, such as an open hi-hat | proposed |
| Why not magnets | a coil is not thrown off by magnets in speakers or pedals nearby | proposed |

### Key lights

Status: proposed. Rests on D-012 (proposed), D-013 (proposed). Proposals pending: D-054 (owner), D-055 (proposed), D-091 (proposed), D-092 (proposed).

| Item | Value | Status |
|---|---|---|
| Caps | black, smoked; white keys a satin charcoal, black keys gloss black | proposed |
| Per key | one LED lights a line along the key and down its front face, so a hand does not hide it | proposed |
| Brightness | an ambient light sensor sets it for sun, stage or a dark room | proposed |
| Flicker | driven fast enough not to flicker on phone video | proposed |
| Off state | outside the current key: dark | proposed |

#### Key lights: states

| Name | Look | Meaning | Status |
|---|---|---|---|
| in the key | dim, in the colour of the track that key plays |  | proposed |
| where to land | bright, in the track's colour | the key's root note when nothing plays; once chords loop, the notes of the chord playing now | proposed |
| pressed | white, fading |  | proposed |

#### Circle of fifths

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Where | the compass screen | proposed |
| Learning mode | an optional mode puts the fifths colours on the keys | proposed |
| Why not on keys by default | about one man in twelve cannot tell twelve colours apart, and no maker read uses a colour per note by default | proposed |

### Tracks

Status: proposed. Rests on D-024 (superseded). Proposals pending: D-041 (proposed), D-062 (proposed), D-063 (proposed), D-064 (proposed), D-066 (proposed), D-067 (proposed), D-081 (proposed), D-082 (proposed).

| Item | Value | Status |
|---|---|---|
| Slots | eight, one under each hood knob, none of them a fixed part: whatever is played or sampled goes into any slot, in any order, each loop its own length, all on one clock (D-060) | **owner** |
| Engine or sampler | any slot plays from the sound engine or is a sampler (D-061) | **owner** |
| Patches | synth, sound and effect patches and rigs come from Sonido's web editor, loaded onto the instrument (D-068) | **owner** |
| Redraw | the list below and the drawings still show D-024's seven named tracks and Master on knob 8; they wait to be redrawn for D-060 (Q-22) | proposed |
| Drums | `#ff8c42` | proposed |
| Bass | `#ffd23f` | proposed |
| Chords | `#7bd88f` | proposed |
| Lead | `#4cc9f0` | proposed |
| Pad | `#b388ff` | proposed |
| Mic | `#ff7ac6` | proposed |
| Line | `#e9d8a6` | proposed |
| Capturing colour | `#ff3b30` | proposed |
| Muted colour | `#8a8a94` | proposed |
| Loop length bars | 16 (default (D-014, owner); changeable under Master (Bars)) | **owner** |

#### Master

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Name | Master | proposed |
| Colour | #ffffff | proposed |

#### Clips

Status: owner. Rests on D-093 (owner).

| Item | Value | Status |
|---|---|---|
| Each track | 8 | **owner** |
| Reached by | hold the track's knob: the eight are its eight clips, read like a page, far row first | **owner** |
| Lit key | holds a loop; the bright one is playing | **owner** |
| Press a lit key | that loop takes over on the next bar | **owner** |
| Press a dark key | the next loop kept on that knob goes there | **owner** |
| Press the bright key again | the last layer comes off; once more and it is back | **owner** |
| On the screen | the same two rows of four, with each loop's length in bars | **owner** |

#### Sections

Status: owner. Rests on D-095 (owner), D-093 (owner).

| Item | Value | Status |
|---|---|---|
| Count | 8 | **owner** |
| Reached by | push the wheel in and hold: the eight are eight sections | **owner** |
| Press a lit key | every track goes there on the next bar | **owner** |
| Press a dark key | everything playing is copied there, with its mutes, with no change to the ear | **owner** |
| Made by | copying everything that is playing, then muting parts or playing one part again | **owner** |
| On a change | a track with nothing of its own in the new section plays on | **owner** |
| Remembers | its mutes | **owner** |
| On the screen | the same two rows of four, with the tracks each section holds | **owner** |

#### Keeping

Status: owner. Rests on D-093 (owner).

| Item | Value | Status |
|---|---|---|
| Sound | turn an empty knob (D-082) | proposed |
| Length | push and turn an empty knob: 1, 2, 4, 8 or 16 bars; it starts at 16 (D-014) and stays where it was last put | **owner** |
| Click | keeps the last whole phrase of that length, counted from the top of the clock; it may come at any time in the round after the good one | **owner** |
| Shown | those bars glow red on the strip before the click (D-094) | **owner** |
| Onto a sounding clip | the pass goes on top | **owner** |
| Onto a muted clip | the pass takes its place | **owner** |
| Timing | what is asked lands on the next bar line, and the ring blinks until it does | **owner** |
| No guessing | the length is the one chosen; the tempo is tapped, rolled or clocked (R-08); the key is set by hand | **owner** |

### Hood

Status: proposed. Rests on D-003 (owner), D-015 (proposed), D-016 (proposed), D-017 (proposed), D-019 (proposed), D-020 (proposed), D-021 (owner), D-030 (owner).

| Item | Value | Status |
|---|---|---|
| Shape | a raised strip across the back, its face sloped toward the player, like the Orchid's; controls sit below its crest so nothing snags (D-003, owner) | **owner** |
| Depth | 48 (44 until revision 3; 4 mm more for the 2.4-inch screen's glass (D-030, owner)) | **owner** |
| No faders | yes | proposed |
| No touchscreen | yes | proposed |

#### Knobs

Status: proposed. Rests on D-015 (proposed). Proposals pending: D-049 (proposed), D-055 (proposed), D-056 (proposed), D-081 (proposed), D-082 (proposed), D-091 (proposed).

| Item | Value | Status |
|---|---|---|
| Count | 8 | proposed |
| Diameter | 16 | proposed |
| Pitch | 25.1 (centre to centre; 26 until revision 3; closed up for the 2.4-inch screen (D-030, owner)) | **owner** |
| Pitch minimum | 25 (US military guidance (S-10); tools/check.py holds every option to it) | proposed |
| Ring LEDs | 15 | proposed |
| Ring arc degrees | 270 | proposed |
| Ring radius | 11 (from the knob's centre to the centre of each light) | proposed |
| Ring light | 0.95 (radius of each light as it shows through the top; the drawings and tools/check.py use both) | proposed |
| Sensing | contactless (magnetic angle sensor), so they outlast mechanical encoders | proposed |
| Touch | touch-sensitive caps: touching a knob names it on the screen | proposed |
| Click rule | a press counts as a click only if the knob was not turned | proposed |
| Order | drums; bass; chords; lead; pad; mic; line; master | proposed |
| Compass between | lead; pad | proposed |

#### Knobs at rest

Status: proposed. Rests on D-016 (proposed). Proposals pending: D-047 (proposed), D-049 (proposed), D-081 (proposed), D-082 (proposed).

| Item | Value | Status |
|---|---|---|
| Pie | each knob's ring times its own loop as it goes round, as Ableton's pie timers do (D-060) | **owner** |
| Track turn | level | proposed |
| Track click | mute or unmute on the next bar | proposed |
| Track push and turn | filter | proposed |
| Ring shows | level, in the track's colour; grey when muted; red while capturing; dark when empty | proposed |
| Master turn | volume | proposed |
| Master click | start or stop on the bar | proposed |
| Master four taps | set the tempo (it counts in) | proposed |

#### Holding a track's knob

Status: proposed. Rests on D-017 (proposed).

| Item | Value | Status |
|---|---|---|
| Other knobs | Tone; Shape; Attack; Release; Space; Echo; Drive | proposed |
| Same names for every sound | yes | proposed |
| Wheel | picks a different sound; the screen names it | proposed |
| Touch a key | that row plays this track from that key rightwards (making a split) | proposed |
| Let go | back to the mix; the last track held keeps the morph wheel | proposed |

#### Holding Master

Status: proposed. Rests on D-019 (proposed). Proposals pending: Q-23, D-083 (proposed), D-084 (proposed).

| Item | Value | Status |
|---|---|---|
| Other knobs | Tempo; Swing; Bars; Mic in; Line in; Click; Lights | proposed |
| Let go | back to the mix | proposed |

#### Bar lights

Status: owner. Rests on D-021 (owner).

| Item | Value | Status |
|---|---|---|
| Current | B (the owner's choice among D-021's options (2026-12-17)) | **owner** |
| Amended by | D-094 (the owner's, 2026-12-25: one even row, so the strip forms any metre) | **owner** |
| Row | even (the groups are made by light, not by the mask) | **owner** |
| Lights | 80 (16 bars x (4 beats + 1 left dark); tools/check.py holds it to that) | **owner** |
| Grouping | one light a beat, and a light left dark is the bar line; in 4/4, 16 groups of four | **owner** |
| Bar mark | a light left dark between bars | **owner** |
| Colours | white, and red for the bars a click will keep (D-093) | **owner** |
| Spacing | 3 (mm from one light to the next in the 3D model, about) | **owner** |
| Other metres | 3/4: 16 groups of three. 5/4: 8 bars at a time. In metres counted in eighths the first of each beat is brighter: 6/8 is two threes, 7/8 is two, two and three | **owner** |
| Metre chosen by | one finger across Sus and Dim, then push the wheel in and roll; the strip re-forms and the screen names the metre (the hold is D-083's) | proposed |
| Loops | a loop keeps its length in beats if the metre changes under it | **owner** |
| Playhead | the beat now, brightest, with a short fading trail | **owner** |

#### Screen

Status: owner. Rests on D-030 (owner), D-031 (owner), D-032 (owner), D-038 (owner). Proposals pending: D-028 (proposed), D-029 (proposed), D-033 (proposed), D-034 (proposed), D-035 (proposed), D-036 (proposed), D-037 (proposed), D-040 (proposed).

| Item | Value | Status |
|---|---|---|
| Screen | a 2.4-inch rectangular screen, 320 x 240 pixels, 48.96 x 36.72 mm of picture, between knobs 4 and 5, with no ring (D-030, owner) | **owner** |
| Picture size | 48.96 × 36.72 (mm of picture: 320 x 240 pixels at 0.153 mm each (S-21)) | **owner** |
| Pixel | 0.153 (mm from one pixel to the next) | **owner** |
| Panel glass | 60.3 × 42.7 (the largest glass among the panels found, driver's ledge included (S-21)) | **owner** |
| Picture | one view, never two: the circle of fifths shaped to the screen fills its border, each key split up evenly into a coloured cell that takes up as much room as it can, with straight lines between the cells pointing toward the centre and a white or black line between them; majors outside, their relative minors inside; no bubbles (D-032, owner) | **owner** |
| Middle | the double staff with the chord's name above it (D-030's option D); while something is being changed, that thing instead (D-032, owner) | **owner** |
| Circle of fifths | two rings: the 12 major keys outside, their relative minors inside (D-031, owner), equally thick (D-038, owner) | **owner** |

#### Screen, proposed additions

Status: proposed. Rests on D-015 (proposed), D-025 (proposed), D-034 (proposed), D-037 (proposed).

| Item | Value | Status |
|---|---|---|
| Touched knob | touching a knob names it in the middle while it is touched (D-015) | proposed |
| No menus | yes (D-025) | proposed |
| Touch | nothing presses or holds the screen; D-034 gives those jobs to a Key key and the wheel | proposed |
| Glass mount | under the light board (D-037: the glass sits under the board that carries the knobs' lights) | proposed |
| Window margin | 0.5, 2 (D-037: the window in that board is larger than the picture by this much at the sides and the back, and at the front edge) | proposed |
| Daylight | open (Q-08): standard IPS panels of this size give about 350 nits; bright versions reach 850 to 1200, about where a screen starts to hold up outdoors (S-30); nothing should depend on the screen in full sun | open |

### Open area

Status: proposed. Rests on D-023 (proposed). Proposals pending: Q-23, D-073 (proposed), D-074 (proposed), D-076 (proposed), D-079 (proposed), D-080 (proposed), D-083 (proposed), D-084 (proposed).

| Item | Value | Status |
|---|---|---|
| Grammar | every control the same way: hold a thing, pick with the eight keys, turn the wheel (D-071) | **owner** |
| Where | front right, beside the front row, under the back row's right end | proposed |
| Width | 105 | proposed |
| Depth | 50 | proposed |

#### Capture bar

Status: proposed. Proposals pending: D-046 (proposed), D-064 (proposed).

| Item | Value | Status |
|---|---|---|
| What | a long bar under either thumb | proposed |
| Does | loops what both rows just played into their tracks, starting on the bar | proposed |
| Size | 12.5 × 33.5 | proposed |

#### Undo key

Status: proposed.

| Item | Value | Status |
|---|---|---|
| What | a small key above the capture bar | proposed |
| Does | takes back the last capture | proposed |

#### Chord-type keys

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Keys | Maj; Min; Sus; Dim; 6; 7; M7; 9 | proposed |
| Layout | two columns of four: types left, colours right (the Orchid's eight) | proposed |
| Tap | set it (stays on) | proposed |
| Hold | use it only while held | proposed |
| Key size | 11 | proposed |
| Key pitch | 12 | proposed |

#### Voicing roller

Status: proposed.

| Item | Value | Status |
|---|---|---|
| What | a clicky roller under one finger | proposed |
| Does | moves the voicing up or down; each next chord follows smoothly from where you leave it (Sonido's theory crate already does smallest-move voice leading) | proposed |
| Size | 8 × 46.8 | proposed |

#### Morph wheel

Status: proposed. Proposals pending: D-043 (proposed), D-052 (proposed), D-084 (proposed), D-092 (proposed).

| Item | Value | Status |
|---|---|---|
| What | a flat clear wheel with a ring of 24 lights, no motor | proposed |
| Diameter | 44 | proposed |
| Turn | morphs the effects of the last track held | proposed |
| Press down | more of it: Morph and Energy under one hand, as in Handy, the owner's chord synth prototype on Sonido | proposed |
| Feel | smooth; D-035 (proposed) would give it a motor so that it clicks while a hold gives it steps | proposed |
| Ring colour | `the colour of the track it is working on` | proposed |

### Interaction

Status: proposed. Rests on D-002 (owner), D-017 (proposed), D-023 (proposed), D-025 (proposed). Proposals pending: D-059 (proposed), D-079 (proposed).

| Item | Value | Status |
|---|---|---|
| Principle | At rest the surface always means the same thing. Depth is one hold away, and letting go always brings you back. No shift key, no pages, no menus on the device. | proposed |
| Holds | hold a track: its sound; hold Master: the instrument's settings | proposed |
| Splits | hold a track's knob and touch a key: that row plays the track from that key rightwards | proposed |
| Octave | each track plays in its own register, so either row can play bass, chords or a lead | proposed |
| One hand grip | left thumb and little finger on the front row, the three long fingers on the back row; the right hand free for the open area or the back row's right end | proposed |
| Menus | anything that would need a menu lives in Sonido's browser editor on a laptop | proposed |

### Sound

Status: proposed.

| Item | Value | Status |
|---|---|---|
| Engine | Sonido (Rust): synth engines, 36 effects, rigs that morph between two settings, a theory crate (wheel of fifths, keys, chords, smallest-move chord changes) | proposed |
| Macros | Tone; Shape; Attack; Release; Space; Echo; Drive | proposed |

### Inputs and outputs

Status: open. Proposals pending: D-048 (proposed), D-053 (proposed), D-089 (proposed), D-090 (proposed), Q-28.

| Item | Value | Status |
|---|---|---|
| Required | microphone in, with a preamp (R-09); line in (R-10); stereo out, left alone works as mono (R-09); MIDI clock in (R-08) | open |
| Undecided | MIDI out; USB audio and MIDI; headphones; built-in speakers (Q-01); connectors | open |

### Power

Status: open. Proposals pending: D-057 (proposed), D-058 (proposed), D-089 (proposed).

| Item | Value | Status |
|---|---|---|
| Note | Battery and power budget not yet discussed. A hammock means a battery. | open |

## Derived values

*Computed from the design values; tools/check.py recomputes each one and fails on a mismatch.*

| Value | Is |
|---|---|
| Octave | 147 (7 x white\_pitch) |
| Black slot | 12.25 (octave / 12) |
| Tail c d e | 12.83 (white\_pitch - 2/3 x black\_slot) |
| Tail f g a b | 11.81 (white\_pitch - 3/4 x black\_slot) |
| Gap C♯ D♯ | 16.58 (tail\_c\_d\_e + black\_slot - black\_width) |
| Gap F♯ G♯ | 15.56 (tail\_f\_g\_a\_b + black\_slot - black\_width) |
| Finger sink between blacks | 10.5 (black\_height + travel) |
| Black key clearance | 2.5 (black\_height - travel) |
| Body width | 266 (2 x cheek + 12 x white\_pitch) |
| Body depth | 154 (front\_lip + 2 x key\_length + hood depth + back\_wall) |
| Footprint vs orchid | 0.71 (body width x depth / (305 x 190)) |

### A piano, for comparison

| Value | Is |
|---|---|
| White pitch | 23.6 |
| Black width top | 9.7 |
| Black width base | 11.7 |
| Black height | 12.5 |
| Travel | 10 |
| Gap at white surface | 15.3, 16.5 |
| Finger sink between blacks | 22.5 |

## Open questions

*A question with an answer stays listed, marked answered, so its history is kept.*

| Id | State | Question | Decides | So far |
|---|---|---|---|---|
| Q-01 | open | In the hammock, does it play out loud or into headphones? | built-in speakers, hood space, HP-4 | Found: Never answered. D-090 proposes two small speakers behind the ends, which take no room from anything else, and a live microphone that never plays through them. |
| Q-02 | open | When you play a black key fast on your Yamaha, does your fingertip ever slip off the side? | black\_width 8.5 or wider | Found: No study read measures fingertips slipping off narrow black keys or an ideal width (keys research, 2026-12-18; D-007's checked). The owner's answer or a 1:1 mock-up decides. |
| Q-03 | answered | When you change a sound mid-set, do you know which one you want, or scroll until something grabs you? | the wheel scrolls through sounds, or the knobs hold favourites | Answered: Either (R-27, 2026-12-22). How the instrument offers both is proposed as D-069. |
| Q-04 | answered | Bar indicator: A, B or C (D-021)? | hood.bar\_indicator | Answered: B, 64 lights in groups of four (2026-12-17) |
| Q-05 | open | When you play a melody, how often does it run past one octave? | how much the jump between rows matters |  |
| Q-06 | open | Battery size and life; the power budget. | power | Found: The 2026-12-19 audit proposes D-058: two 21700 cells, about 32 Wh, for about 8 to 9 hours of normal play at about 3.5 W (Claude's sums). |
| Q-07 | open | Which processor runs Sonido in the instrument. | platform, cost, battery life | Found: The 2026-12-19 audit proposes D-057: a Rockchip RK3566 that sleeps and never switches off, with a small second processor for keys, knobs and lights. Two gates: Sonido measured on the chip, and waking from sleep shown. |
| Q-08 | open | Screen technology: a bright emissive screen (beautiful, weak in full sun) or a reflective one (reads in sun, needs a front light at night). | hood.compass.screen | Research: 2.4-inch 240 x 320 IPS panels are common, from at least six vendors at about US$14 to 20 one-off, 80 degrees of view all round, and 850 to 1200-nit versions exist. A screen starts to hold up in bright light at about 800 nits and outdoors above 1000; reflection decides the rest, so an anti-reflective cover bonded to the panel matters as much (S-30). TN panels of the size see only 50 to 55 degrees, too little for a screen read at a slant on a table. |
| Q-09 | open | Connectors and the rest of the inputs and outputs. | io | Found: The 2026-12-19 audit proposes D-053 (the back panel) and D-048 (a footswitch socket). |
| Q-10 | open | What the laptop editor edits besides preset beats (R-13). | interaction.menus | Found: 2026-12-22: synth, sound and effect patches and rigs are made in Sonido's web editor and loaded onto the instrument (R-27, D-068). What else it edits is still open. |
| Q-11 | open | Time signatures other than 4/4 (R-13). | the bar indicator and the clock | Found: 2026-12-24: of the hardware read, none shows bars and beats at a glance in any metre; each sets a number under a button or in a menu, and the loop stations fix it before recording (research/2026-12-24-sessions-and-metres/). D-094 proposes a strip of 80 even lights that forms the metre. |
| Q-12 | answered | The seventh track: is Pad right? | tracks | Answered: No fixed parts: the eight knobs are free slots (R-24, D-060, 2026-12-22) |
| Q-13 | open | The product's name. | name |  |
| Q-14 | answered | Screen: A, B, C or D (D-030)? D is the owner's rectangle whose picture changes. | hood.compass | Answered: D, with the 2.4-inch panel (2026-12-17) |
| Q-15 | open | How does the owner change voicings: on nearly every chord, or once to set where a progression sits and then let it follow? | D-034: a hold on the wheel suits the second; the first wants the roller kept. On the Orchid the voicing dial is flicked or thumbed while a chord is held, and owners and reviewers single it out (S-22). |  |
| Q-16 | open | In a minor key, is the chord on the fifth major (E in A minor), as classical harmony makes it at a cadence, or minor (Em), as in the natural minor, much pop and the owner's app? | D-033's minor keys and D-034's move to the relative minor or major. With a minor fifth the move changes no chord the keys play, only the home chord, the numerals and the name; with a major fifth one chord changes, so the move is heard. |  |
| Q-17 | open | When the owner plays a beat in, do both hands drum, or does one hand keep another part going beside it, such as a bassline? | D-045's mechanism: one switch for the whole keybed if a beat always has the keys to itself; a latch under each key if a beat shares them with another track. | Found: The 2026-12-19 audit: the answer costs something only while D-044's discs stay. With D-050 or D-051 no key needs a latch either way. |
| Q-18 | open | Which of the audit's further directions is worth more than a paragraph: a row that plays the looped voice or guitar as its own instrument, voices on the microphone that follow the chords, two takes a track with Undo flipping between them, or the wheel strumming a held chord? | where more production power comes from: sampling, sound or arrangement (research/2026-12-19-audit/2-possibility-space.md) | Found: 2026-12-22: sampling is the owner's (R-25, D-061), and the row that plays the looped voice is proposed as D-066. The owner agreed to a direction beyond this list, a loop whose chords change while it plays (D-062). |
| Q-19 | open | What should still be there after sleep, after a flat battery, and the next day: nothing, the last set, or several? | storage, and what D-057's sleep must keep | Found: Ableton's Move keeps 32 sets and saves by itself; owners complained when the Orchid kept no loops (S-49, S-50). |
| Q-20 | open | When the tempo changes, what should a looped voice or guitar do: stretch to follow, stay as recorded, or hold the tempo where it is? | whether the instrument stretches recorded sound, and the processor's load (D-057) |  |
| Q-21 | open | Does the hood hold everything asked of it: the sockets (D-053), two cells (D-058), the screen, eight knobs and the main board? | the hood's depth and height (D-003, D-030), and so the body's; a drawing of the hood in section | Found: No drawing shows the hood in section. By Claude's sums the sockets take about 140 mm of the back, two cells side by side 43 x 70 mm, and a full-size microphone socket is about 26 mm across and, as recalled, about 35 mm deep, under a face that slopes down. It may all fit only one way round. Drawn in section on 2026-12-22 for the 3D model: it holds everything but the battery, which goes flat under the back row, where there is room (D-089, proposed). |
| Q-22 | open | With no fixed parts (D-060), what colour does a slot and its keys wear: one colour per slot, or a colour for the kind of sound it holds? | D-013, D-041 and the track list; and the redrawing of every drawing that shows the tracks | Found: D-082 proposes the kind of sound: the colour then says what is in a knob, and a row of keys wears the colour of what it plays. |
| Q-23 | open | Where do these live, with no dedicated buttons and no large Shift: the sound for the next part, the key, the tempo, the output volume, start and stop, voicing, undo and takes, and moving between sections? | the open area, and with it the whole face; D-073, D-076 and D-078 wait on it | Found: Refused so far: four hold keys (D-072) and a Shift bar that relabels the chord types (D-075). The jobs, how often each comes up, and leads not yet shown to the owner are in research/2026-12-22-face/README.md. Proposed on 2026-12-22, and not yet shown to the owner: sound on an empty knob (D-082); key and tempo on two chord keys pressed together, both first set by the first loop (D-083); volume, stop and start on the wheel (D-084); voicing on the back row (D-079); takes under a held knob and no undo at all (D-081); sections by playing new chords (D-085). |
| Q-24 | answered | When the roots are down and you go looking for the top note, what do your hands do? | D-079: whether one hand can hold a root in front and look for the top note behind, or the hands share it some other way | Answered: The little finger takes the root on the front row, the other fingers of the left hand may take the third and fifth on the back row, and the right hand a solo or melody on the right of the back row (R-36, 2026-12-24) Found: So the hands may play the whole chord themselves, with all ten fingers on keys. D-079's filling is one case, not the rule, and D-080's resting place for the right hand does not hold as written. A wider direction was proposed in reply and waits for the owner: research/2026-12-24-hands/README.md. |
| Q-25 | answered | When that three-part thing finally sits, what do your hands do in the next ten seconds? | how a part passes from the hands to the instrument while both hands are on the keys: a click (D-081), a thumb on the wheel, the pedal, or letting go; and what the freed hands need next | Answered: Not by letting go: "The whole "stop playing a part and it carries on" is bullshit." (R-38, 2026-12-24) Found: A part passes to the instrument only by an act of the hand. D-093 proposes which: one click, at any time in the round after the good one. |
| Q-26 | open | When you jam with other people, who is there and what are they playing? | how far the instrument reaches: sockets for friends, a second instrument, a microphone built in, a radio (research/2026-12-24-ux-possibility-space.md) |  |
| Q-27 | answered | When you build a song in Session View, what do your hands do between the first loop and the second section? | D-093: how a section is made, and what a track does when the section changes | Answered: The owner does not know, and sent the question to what artists say (R-39, 2026-12-25) Found: Read on 2026-12-25 (research/2026-12-25-artists-from-loop-to-song.md): most make the loop into a long block and then take parts away; song people keep a loop for each section and switch, with the rhythm carrying on; improvisers start from nothing and keep adding. D-093 was amended to match. |
| Q-28 | open | What does the pedal's second switch do, now that a section is not a set of chords: go to the next section? | D-048: the second switch. D-085 gave it to the next chords, and D-085 is superseded. |  |

## Paperwork

*Which of the papers a hardware product needs exist yet.*

| Paper | State |
|---|---|
| Requirements | started: [[requirements]] in this file, in the owner's words |
| Engineering spec | started: the design sections of this file; most of it proposed, not yet the owner's |
| Decision log | started: [[decisions]] in this file |
| Drawings | started: drawings/, rendered from this file |
| Spec sheet | started: spec/SHEET.md and spec/sheet.pdf, rendered from this file by tools/sheet.py |
| Research records | started: research/, with the audit of 2026-12-19 in research/2026-12-19-audit/ and the 3D model in research/2026-12-22-model/, and the owner's hands and the direction proposed in answer in research/2026-12-24-hands/, with a map of the experience across five roles in research/2026-12-24-ux-possibility-space.md, and the reading of other hardware on sessions and metres in research/2026-12-24-sessions-and-metres/, and what artists say about getting from a loop to a song in research/2026-12-25-artists-from-loop-to-song.md |
| Parts list with costs | started, twice: research/2026-12-19-audit/parts.md, three builds of revision 8; and research/2026-12-22-model/parts.md, the instrument as modelled, 80 lines at 1,000 and at 10,000, with the owner's strip of 80 lights (D-094). Both rendered by tools/parts.py. Most prices are Claude's estimates and none is a quote |
| Cad | started: a 3D model of the whole instrument, 343 bodies, in research/2026-12-22-model/ as source files and STEP. It follows D-079 to D-092, proposed, and since 2026-12-25 carries the owner's strip of 80 lights (D-094), with its pages on the controls following D-093 and D-095. Switches, sockets, cells and speakers are drawn from family drawings or from memory |
| Electronics | not started: a processor (D-057), a battery (D-058 or D-089) and the sockets (D-053) are proposed, with a power budget in Claude's sums; the boards' outlines are modelled (D-089); no schematic |
| Firmware | not started on the instrument; Sonido, the engine it runs, is the owner's own and exists |
| Test plans | not started. The hard problems say what needs testing first: three keys on a bench (D-086). Four strength estimates were run on the 3D model; drops, wear and heat were not |
| Certification | not started: the radio and safety marks each market needs |
| Plugin | not started: the free plugin comes before the hardware campaign (D-026) |

## Requirements, in the owner's words

*Newer words win over older ones. Quotes were dictated by speech to text and are kept exactly.*

| Id | Date | Requirement | The owner's words |
|---|---|---|---|
| R-01 | 2026-12-16 | A better, more powerful and more elegant Orchid. | “Basically want a more powerful and elegant orchid” |
| R-02 | 2026-12-16 | Hard constraint: smaller and more elegant than the Orchid (305 x 190 x 50 mm). | “i want a hard constraint to be that this device must be smaller and even more elegant than the orchid” |
| R-03 | 2026-12-16 | One person performs a whole set on it; it is also a songwriter's instrument. | “perform an entire set with it while acting as the ultimate songwriter's device” |
| R-04 | 2026-12-16 | It teaches music theory, the circle of fifths and key signatures as it is played. | “actually teaches music theory and the circle of fifths and key signatures” |
| R-05 | 2026-12-16 | Bare keys play notes; holding a chord type makes one key play a whole chord in the selected voicing. | “it's just a normal keyboard mode and you can just play whatever the f\*\*\* I want ... if your left hand is holding the cord type that you want then whatever single note you press on the keyboard is going to play the whole cord that's whatever voicing is selected” |
| R-06 | 2026-12-16 | Not an arranger that makes you build and save parts, and not a whole MPC Live. | “I don't want this to become another like song a ranger where you have to like make a part and then save it ... it's not supposed to be the whole production thing it's not supposed to be a whole MPC live” |
| R-07 | 2026-12-16 | Both hands on it, in a hammock or on stage with a guitar on; hands leave for a guitar solo while it loops, and come back. | “I have two hands on this thing either in a hammock with it in my lap or on stage while a guitar hangs around my neck while I wait to create a moment to take my hands off and rip a guitar solo” |
| R-08 | 2026-12-16 | Tempo from a dial, tap tempo, or MIDI clock from another device. | “The temp is set either by a dial or by tap tempo or via midi clock sync with another device” |
| R-09 | 2026-12-16 | A microphone straight in, its effected vocal out to the PA (about 50/50 wet and dry); stereo out where the left output alone works as mono. | “a microphone that is going straight into the device and running a 50/50 wet/dry effected version of my vocal out to the venue mains (device should have stereo out with left only as mono out)” |
| R-10 | 2026-12-16 | A line input for a guitar or other instrument, through the effects; maybe loopable. | “a line in so that you could like run an instrument or like a voice or like other things into it and then it also like acts as an effect module ... maybe I even have the line-in loopable” |
| R-11 | 2026-12-16 | Built around Sonido, which can be extended however the instrument needs. | “imagine all surround sonido my library my repo you know which we can extend however we need” |
| R-12 | 2026-12-16 | An automatic bass that follows the chords, as well as playing and looping your own bass line. | “an "auto bass" kinda thing happening that is tied to the current auto-chord/chord voicing/melody as well as being able to play and loop my own bass line if I want” |
| R-13 | 2026-12-16 | Drums: play a beat in, start a preset beat made in a laptop editor, or a default beat, in any time signature. | “either play a drum beat in or just start a preset drum beat that I've created in the software editor on my laptop or a default beat (at whatever time signature) that comes with the device” |
| R-14 | 2026-12-16 | Mix all the parts of a session easily, like a DJ. | “Should be able to "DJ"/mix all the different parts of a session easily as well” |
| R-15 | 2026-12-16 | Live performance and flow state come first. A song mode is not ruled out. | “I'm not against a "song mode" type thing but I just wanna make sure the idea of being able to actually perform and live flow-state creativity and performance and idea generation and songwriting and learning theory is the first-class design compass” |
| R-16 | 2026-12-16 | The look: the best of the Orchid and of Negative's Rotation Station, made into a new thing. | “the aesthetic should be the best parts about the orchid and the best parts about the road the negative rotation station but all like made into a new thing be ambitious” |
| R-17 | 2026-12-16 | No separate drum pads: the keys double as the drum kit. | “so I guess keys double as input for drum kit as well?” |
| R-18 | 2026-12-17 | As compact as possible while balancing playability, good feel, durability and production cost. | “Let's go as compact as possible while still balancing playability and good feel and durability and production cost.” |
| R-19 | 2026-12-17 | Cut manufacturing cost while staying sleek, elegant, powerful and tuned to flow state. | “cut manufacturing costs but keep this thing sleek and elegant and powerful and tuned into a flow state” |
| R-20 | 2026-12-17 | Show the notes on a staff at all times, the way the owner's circle-of-fifths app does. | “I also brought up the idea of like showing notes on a staff at all times and like you know showing things that way and I've included some images of this app I have that is the circle of fence that also shows like you know the staff” |
| R-21 | 2026-12-19 | Cut production cost as far as it will go, while the instrument still feels and looks high-quality and classy. | “ridiculously reduce production cost while maintaining a product that feels and looks high-quality and classy” |
| R-22 | 2026-12-19 | Its character: high-quality and classy, and a little groovy, a little rock-n-roll and a little psychedelic. | “a product that feels and looks high-quality and classy and a little groovy, a little rock-n-roll, and a little psychedelic” |
| R-23 | 2026-12-19 | When looping a part, the owner plays it round until it sits, rather than keeping one pass. | “Round until it sits” |
| R-24 | 2026-12-22 | The eight hood knobs are eight tracks that can hold whatever the player wants, filled in any order, each loop its own length, all looping in sync, with timers like Ableton's pie timers. | “the 8 hood knobs should be 8 tracks that can be whatever the user wants them to be .. like idk maybe I decide that this session starts with a chord progression so I find a good sonido patch for the chord/harmony sound and then play 16 bars of that (or maybe just 4 bars that could then be easily copied/scaled out to 16 bars) into an arbitrary track slot like idk... Track/knob 3 and then BOOM I decide I want drums next so do the same thing and put that into track/knob 1 and so on and so forth, maybe record guitar over 8 bars into knob/track 4 and while that keeps looping at 8 bars in sync with 16 bars of chords/Harmony and 4 bars of drum track.. you feel me? I think Ableton session view does a good job at this with it's "pie timers" all staying synced up.” |
| R-25 | 2026-12-22 | Any track can play from the sound engine or be a sampler; a whole session can be sampling, looping and effects. | “yeah I should be able to have a track either play from the sound engine or be a sampler... Maybe one day I wake up and want to have a session that's all just sampling/looping/creative effecting...” |
| R-26 | 2026-12-22 | The most comfortable compact key with a good feel that is cheap to make and high quality for the player. The owner half agrees with a view that familiar mini keys are the safe choice. | “I want the most comfortably compact and good-play-feel key design possible that maximizes our monetary and build efficiency (cheap for manufacturing and high quality for the user)” |
| R-27 | 2026-12-22 | A sound is found either way: known in advance, or flipped through. Synth, sound and effect patches and rigs are made in Sonido's web editor and loaded onto the instrument. | “Looking for a patch could be either/or. Should be able to create synth/sound/effect patches/rigs in the sonido web editor and load them up into the device.” |
| R-28 | 2026-12-22 | Software work is not counted as a problem. Any design work on Sonido aims at the best possible flow state for the player. | “Any software work should be considered not a problem, I can have Claude Code design/implement/update any functionality/engine that we need. And if Sonido design is warranted it should be aimed to target the best possible user flow state” |
| R-29 | 2026-12-22 | As powerful for production and songwriting as for performance. | “Remember, this should be equally powerful as an production and songwriting tool as it is a performance tool.” |
| R-30 | 2026-12-22 | Everything about the instrument is designed and considered as a whole, never one control fitted beside another. | “"Fits beside key and voicing" everything about this instrument must be designed and considered holistically.” |
| R-31 | 2026-12-22 | A good idea can be finished on the instrument or elsewhere, such as in Ableton. | “When an idea's good, it's either or.” |
| R-32 | 2026-12-22 | The face wastes no room. It is designed from the whole experience of using it with two hands, with the possibilities of a shift button explored, and the rings round the knobs take the best shape and form for pie timers. | “Notice how much free face real estate is wasted now with that control in the top-left of the bottom-right section... Did you forget to explore the possibility space of a shift button and also forget to holistically explore the overall experience-space of using this instrument with two human hands? Also consider the optimal shape and form of the rings around the knobs acting as pie timers...” |
| R-33 | 2026-12-22 | Sound, key, tempo and volume do not each earn a dedicated button, and a shift button does not get a large part of the face. | “Sound, key, tempo, volume... Do those REALLY need to be dedicated buttons? A shift button taking up that much space is ...” |
| R-34 | 2026-12-22 | A 3D model and a full product spec, once the parts, the design and the way it is played are worked out: the deepest flow state, high quality in the hand, the lowest cost to make, and an engine given room to do its work. | “Use 3d Builds to create the 3d model and full product spec after determining the parts list and design and UI/UX that enables the ultimate flow state in a user and feels super high quality to a user and also minimizes manufacturing cost and empowers the engine underneath” |
| R-35 | 2026-12-16 | Writing starts from the roots; the top note comes next, chosen for the melody, the harmony and the ease of the hand. | “I usually start from the roots and then when it comes to voice leading and melody / progression, that's when I start thinking about the top note and rearranging the voicing/shape of the chord to 1-make for great melody, 2-make for interesting Harmony, and 3-make things easy on my hands” |
| R-36 | 2026-12-24 | With the root under the little finger on the front row, the owner may play the third and fifth on the back row, and a solo or melody with the right hand on the right of the back row. The design is to embrace everything this hardware could do. | “Dude... I might put a root on the bass via pinky and then on the upper keyboard maybe play the 3rd and 5th of the chord and then maybe solo or melody with my right hand on the right side of the upper keyboard.. Like.. embrace the true possibility space of what this hardware could enable with all it's potential... Be ambitious.” |
| R-37 | 2026-12-24 | The experience is to be explored across five roles: jamming alone or with others; the ultimate songwriter's tool; the ultimate music teacher; the ultimate standalone hardware production tool; and the coolest, most fun little magical organ synth, groovebox, sampler, writing and performance tool. | “Explain to me the possibility space of the UX between jamming with this thing alone or with others, it being the ultimate songwriter's tool, it being the ultimate music teacher, it being the ultimate standalone hardware production tool, it being the coolest and most fun little magical music organ synth / grooveboxv / sampler / writing / performance tool ever! Be ambitious.” |
| R-38 | 2026-12-24 | No microphone of its own. A part never carries on by itself when the hands stop. No surprises and no AI. Look at how Ableton's Session View does it, and ask whether the rings as pie timers and the 64-light strip are the best way, and what happens outside 4/4. Research other hardware against this spec, so the design leads in playing, songwriting, teaching theory, production and performance, is fun, and stays very profitable. | “No need for it's own mic. The whole "stop playing a part and it carries on" is bullshit. No surprises, no AI, look at how Ableton handles session view - remember how pie timers are built in to the knob rings? Remember the 64 beat light strip across the top? Is that all really the best way to manage this? B what if somebody wanted a different time signature then 4/4? Explore the possibility space and research other hardware in this realm and how it compares to our specs and let's truly ensure we are pioneering the playability and songwriting and music-theory teaching and production and performance of all hardware like this in the truly ultimate and fun design... And let's remain extremely profitable.” |
| R-39 | 2026-12-25 | How a loop grows into a song is to be taken from what artists say, not from the owner's own habit in Session View. | “Idk do a web search to see what artists say about that...” |
| R-40 | 2026-12-25 | Sections are made by copying and muting, and a track plays on unless it is changed. | “Yeah that sits right, go with it” |
| R-41 | 2026-12-25 | The session layout on the knobs and the eight, and the strip of 80 lights, are the owner's. | “Yeah go with both” |

## Decision log

*What each decision decides. Its reasons, costs, alternatives and the owner's words are in the spec.*

| Id | Status | Date | Decision | What it decides |
|---|---|---|---|---|
| D-001 | **owner** | 2026-12-16 | Two stacked keyboards | Two short keyboards, one behind and above the other, the way organs stack manuals. |
| D-002 | **owner** | 2026-12-17 | One left hand across both rows; the right hand free | The left hand plays a chord across both rows (thumb or little finger on the front row, long fingers on the back row), freeing the right hand for melody, the rest of a voicing, or the controls. |
| D-003 | **owner** | 2026-12-17 | A hood like the Orchid's | A raised, sloped strip across the back, with its controls pointed at the player, so knobs cannot snag. |
| D-004 | proposed | 2026-12-17 | Keys travel straight down | No pivot. A parallelogram of two steel arms with spring-steel hinges keeps each key level (the principle Hammond patented for organ keys in 1940, S-01). |
| D-005 | **owner** | 2026-12-17 | Both rows identical | The same key length, caps and mechanism on both rows: one part for every key, no balancing weights, about half the distinct key parts (Claude's estimate), and less twist on the hinges. |
| D-006 | **owner** | 2026-12-17 | Keys 50 mm long | Every key 50 mm long: a 25 mm white front, then 25 mm black keys. Measured by the owner on a full-size Yamaha keyboard: a big chord fits comfortably in about 5 cm. |
| D-007 | proposed | 2026-12-17 | Shorter travel, lower and narrower black keys | Travel 4 mm, black keys 6.5 mm above the whites (a pressed black key still clears the whites by 2.5 mm, as on a piano), black keys 8.5 mm wide, straight-sided with rounded top edges. The gap between black keys then matches a full-size piano's (15.6 to 16.6 mm), and a finger pressing between them sinks 10.5 mm instead of a piano's 22.5. |
| D-008 | proposed | 2026-12-17 | White key pitch 21 mm | 21 mm per white key (a 147 mm octave, about 89% of a piano's), making the body 266 mm wide. |
| D-009 | proposed | 2026-12-17 | Back row 8 mm higher | The back row's white keys sit 8 mm above the front row's, 1.5 mm above the front row's black keys. |
| D-010 | proposed | 2026-12-17 | Feel from force, not mass | A preloaded spring giving about 50 g from the top and nearly even to the bottom, a soft magnetic click about two thirds down, a soft floor for pressure, and a steel carrier of about 10 g. |
| D-011 | proposed | 2026-12-17 | Coil sensing at 8,000 readings a second per key | A flat coil in the board reads each key's steel carrier; velocity from interpolated threshold times; release velocity and pressure; a drum mode that fires in the first millimetre and re-fires before full release; a second sound past the click. |
| D-012 | proposed | 2026-12-17 | Lines of light on black keys | Black, smoked caps with a line of light along each key and down its front face; one LED per key; an ambient light sensor; flicker-free driving. |
| D-013 | proposed | 2026-12-17 | Key lights wear their track's colour | Dark outside the key; dim in the track's colour inside it; bright in the track's colour where to land; white when pressed. A split shows itself the moment it is made. |
| D-014 | **owner** | 2026-12-17 | 16 bars is the default loop length | In the owner's words: “If 16 bars is the default loop length (I think it should be)” |
| D-015 | proposed | 2026-12-17 | Eight squat endless knobs with light rings | 8 knobs about 16 mm across, each in a ring of 15 lights, in wells below the crest, 25.1 mm apart; contactless sensing; touch-sensitive caps; a press counts only if the knob was not turned. |
| D-016 | proposed | 2026-12-17 | At rest: seven tracks and Master | Track knob: turn for level, click to mute on the next bar, push and turn for filter. Rings show level and state, not bar position. Amended since by D-060 (owner): each knob is now a free slot, and its ring also times its loop as a pie (D-060). |
| D-017 | proposed | 2026-12-17 | Dynamic knobs, only while held | Hold a track: the other seven knobs become its sound, with the same seven names for every sound; the wheel picks a different sound; touching a key gives the track that row from there. Let go and the hood is back to the mix. No shift key, no pages. |
| D-018 | **owner** | 2026-12-17 | Cut the side volume wheel | In the owner's words: “the volume slider on the outside, that just seems like more manufacturing cost than we need. Like, that seems easily cuttable.” |
| D-019 | proposed | 2026-12-17 | Knob 8 is Master | Turn for volume; click to start or stop on the bar; tap four times to set the tempo. Hold it and the other knobs become Tempo, Swing, Bars, Mic in, Line in, Click and Lights. Amended since by D-060 (owner), D-072 (rejected): knob 8 is now a track (D-060). D-072 gave Master's jobs to a Song key, and the owner refused it: they have no home (Q-23). |
| D-020 | proposed | 2026-12-17 | No faders, no touchscreen | Faders break in shipping (some EP-133s arrived with broken ones); a touchscreen is a menu. |
| D-021 | **owner** | 2026-12-17 | Bar indicator on the hood crest | Option B: 64 lights in 16 groups of four, with a small gap between bars. Amended since by D-094 (owner): 2026-12-25: the owner's D-094 puts the lights in one even row of 80, where a light left dark is the bar line. In 4/4 it is still 16 groups of four. |
| D-022 | superseded | 2026-12-17 | The compass | A watch-size round screen inside a turning ring with 12 clicks. One click moves the whole band a fifth; pressing it turns chords in the key on or off. The screen names the chord, the key, a touched knob, a sound being chosen, and the tempo while it is set. No menus. Replaced by D-030 (owner), D-032 (owner). |
| D-023 | proposed | 2026-12-17 | The open area | A capture bar under either thumb, undo above it, the Orchid's eight chord types (tap to set, hold to use while held), a clicky voicing roller, and a 44 mm morph wheel that also senses pressing down. Amended since by D-064 (proposed), D-072 (rejected): d-064 proposes dropping the Capture bar. The owner refused what D-072 and D-075 put round the chord types and the wheel, so the rest of the open area is undesigned (Q-23). |
| D-024 | superseded | 2026-12-17 | Seven tracks and their colours | Drums, Bass, Chords, Lead, Pad, Mic, Line; Master white; red while capturing; grey when muted. Replaced by D-060 (owner). |
| D-025 | proposed | 2026-12-17 | No menus on the device | Anything that would need a menu lives in Sonido's browser editor on a laptop. |
| D-026 | **owner** | 2026-12-17 | A free plugin first, then the hardware campaign | Once the design is canonical, a free CLAP/VST plugin with the same interface, played from a computer keyboard, mouse or MIDI controller, shows people the instrument; the hardware is funded on Kickstarter. |
| D-027 | **owner** | 2026-12-17 | A canonical spec, and no drift | This file is the source of truth. Changes are proposed and weighed (for the human playing, production cost and elegance), recorded here, and approved by the owner before they reach the design sections or the drawings. Drawings are rendered from this file. |
| D-028 | proposed | 2026-12-17 | The screen always shows a staff | The compass screen always shows a staff with the key signature and the notes sounding now: the chord, and whatever is being pressed. The chord's name and Roman numeral sit with it; a touched knob's name or a sound's name appears over it for as long as it is touched or chosen. |
| D-029 | proposed | 2026-12-17 | Inversions named as you roll the voicing | Each click of the voicing roller moves to the next inversion. The screen names it three ways at once: R, 1, 2 (and 3 for a seventh chord) for root position and the inversions; the chord as a slash chord (C/E, C/G); and the classical figure under the Roman numeral (IV6, IV64). The staff shows the notes. |
| D-030 | **owner** | 2026-12-17 | The screen's shape | Option D: A rectangular screen with no ring, whose picture changes. Most of the time it shows a rectangle of fifths, majors on the outer band and minors on the inner one (D-031), with the key's chords lit, around a double staff: the back row on the treble staff, the front row on the bass staff, the chord's name above. While you hold the screen, it shows the whole two-ring circle. Press the screen: chords in the key on or off (a press counts only if no note was touched, like the knobs). Hold it and touch a note: that note's major key; touch the same note again for its minor. Amended since by D-032 (owner), D-033 (proposed), D-034 (proposed), D-036 (proposed), D-037 (proposed): in the message that chose D, the owner asked for one view instead of D's two (D-032, owner) and asked why the screen should be touched at all; D-034, proposed, would replace D's press and hold. |
| D-031 | **owner** | 2026-12-17 | The circle of fifths has two rings | Wherever the circle of fifths is shown, the 12 major keys are on the outer ring and their relative minors on the inner ring, as in the owner's app (S-20). |
| D-032 | **owner** | 2026-12-17 | One view: the circle of fifths is the screen's border | The screen has one view, not two. Its border is always the circle of fifths shaped to the rectangle: majors in the outer band, their relative minors in the inner band (D-031). Each key is split up evenly into a coloured cell, squarish or trapezoidal, that takes up as much of the border as it can, with straight lines between the cells pointing toward the screen's centre and a thin line, white or black, between them. No bubbles or rounded pills: lit keys are lit cells. The middle shows the double staff, or whatever is being changed while it is changed. |
| D-033 | proposed | 2026-12-17 | How the picture is laid out | Three keys along each side, with the corners as dividers: F, C, G along the top, C in the middle where the owner's app has it; D, A, E down the right; B, F♯, D♭ along the bottom; A♭, E♭, B♭ up the left. Majors in the outer band, their relative minors in the inner band. Along each side the lines between cells point at the screen's centre; at each corner one straight line runs from the screen's corner to the middle's corner, like the mitre of a picture frame. The side bands are 1.8 times as thick as the top and bottom ones, so the names on the sides fit as large as those on top, and the two rings are equally thick (D-038, owner). Black lines between cells. The key's six chords light in the owner's app's colours; the chord sounding lights white, as a pressed key does; the rest are dark grey with light names. Cells carry names only; a minor's m is set at 0.7 of its letter's size, so that C♯m and G♯m fit the inner ring's side cells now that the rings are equally thick. In the middle the chord's name sits alone on the top row, centred over the double staff; its Roman numeral and figure (IV6) sit between the staves, just after the clef, and the chord's notes stand to their right. Amended since by D-038 (owner). |
| D-034 | proposed | 2026-12-17 | Hold what you change; the wheel changes it | The screen only shows; nothing presses or holds it. Two keys, Key above Voicing, take the voicing roller's place just left of the morph wheel, under the right thumb. Whatever is held, the wheel changes it in steps and the screen's middle shows it; let go and the wheel morphs again. Amended since by D-071 (owner), D-072 (rejected): its rule is now the owner's grammar for every control (D-071). The owner refused D-072's four hold keys, so key and voicing need a home (Q-23). |
| D-035 | proposed | 2026-12-17 | A wheel that feels like its job | The morph wheel turns on a small flat motor that makes its feel in software, as SmartKnob, Native Instruments' Traktor S4 MK3 jog wheels and Melbourne Instruments' Roto-Control do (S-29). Morphing: smooth and free. Key held: 12 firm clicks a turn, one a fifth. Voicing held: 24 lighter clicks, with a deeper notch at root position. Master held: a light click a beat per minute. A track held: a click a sound. A soft stop at the end of any range. Strain gauges under the motor sense the press that morphing uses, as SmartKnob senses presses. |
| D-036 | proposed | 2026-12-17 | Each note on the staff of its pitch | Each note is written on the staff its pitch falls on, split at middle C (C4 and up on the treble staff), whichever row or track played it. A note too high or too low for the room is written an octave nearer, marked 8va or 8vb as printed music does. Drum hits are not written. With every track at the keys' own pitch this is exactly option D's rows, since the front row is C3 to B3 and the back row C4 to G5. |
| D-037 | proposed | 2026-12-17 | The screen's glass sits under the knobs' light board | The 2.4-inch panel's glass, 58.5 to 60.3 mm wide with its driver's ledge at one end (S-21), is wider than the 52.4 mm between the lights of knobs 4 and 5. So it sits one layer down, under the circuit board that carries the knobs' lights and their magnetic sensors, and its picture shows through a window in that board. Nothing of a knob may reach below that board, so that the glass's ledge can run under knob 4's or 5's ring. The window is cut 0.5 mm larger than the picture at the sides and the back, which leaves 1.2 mm to the knobs' lights, and about 2 mm larger at the front edge, where the board's edge would otherwise hide the nearest cells from an eye looking down at a slant. |
| D-038 | **owner** | 2026-12-18 | The two rings equally thick | The inner ring of the rectangle of fifths is as thick as the outer ring, 3.05 mm along the top and bottom and 5.49 down the sides. The middle grows from 25.85 x 23.88 mm to 27.0 x 24.52. |
| D-039 | proposed | 2026-12-18 | Elevenths and thirteenths from the eight chord keys | The eight keys stay as they are, Maj, Min, Sus and Dim beside 6, 7, M7 and 9, and keys pressed together stack. A type key gives the third and fifth; 7 adds a minor seventh, M7 a major seventh, 9 a major ninth, 6 a major sixth. Three pairings reach chords no single label names. Sus with Min or Maj keeps the third and adds the fourth an octave up, the eleventh: Min, Sus, 7 and 9 on A is Am11. 6 with a seventh is the thirteenth: Maj, 7, 6 and 9 on A is A13. 6 with Dim is the diminished seventh, and 7 with Dim the half-diminished. Each key adds the same interval on every note, in a key or out of one; with chords in the key turned on (D-034) the key gives the third and fifth only while no type key is down. Taps latch (D-023), so Am11 is four taps and then one finger: every note plays its own m11 until the keys are tapped off. Eight keys make 72 different chords on each note. |
| D-040 | proposed | 2026-12-18 | The staff writes what you play, as you play it | Each note appears on the staff in the screen's next frame after its key goes down. The name and numeral follow once no new note has come for about 60 ms, so a chord struck at once is named once, and a chord built a note at a time is named at every step: Am, Am7, Am9, Am11. Fewer than three notes are not yet a chord, and the name row gives their names and octaves (A3). The 60 ms is Claude's estimate of how far apart the notes of one struck chord land, not looked up. |
| D-041 | proposed | 2026-12-18 | One meaning for each colour | Bass becomes aqua and Line chartreuse; the other five tracks keep their colours, and the owner's app's seven stay as they are. No track is then nearer than 7.2 to a chord's colour (Drums and I, kept, since orange is what most apps give drums), and the nearest two tracks are 15.3 apart (Bass and Lead), 8.8 for a deutan eye and 9.8 for a protan one, where they were 14.6, 6.5 and 4.1. Each colour then keeps one meaning across the face: the seven warm colours on the screen are the chords' places in the key; a light in a key, a knob's ring or the wheel's ring wears a track's colour; white is now (a key pressed, the chord sounding, a chord key latched, Master); red is capturing and nothing else; grey is muted; dark is empty or outside the key. |
| D-042 | proposed | 2026-12-18 | One family of corners | Three radii: 6 mm for the body, 3 mm for every panel, well and bar (the hood, the open area's deck, the capture bar, undo), 1.5 mm for every key and button (the playing keys, the chord keys, Key, Voicing) and for the screen's window. Where a part sits in an opening with an even gap, the opening's corner is the part's corner plus the gap, so the gap stays even round the bend. The screen's picture stays straight-lined; its window takes the small radius, and with D-037's margin of 0.5 mm the rounded corners hide none of the picture (its corner sits 1.41 mm from the arc's centre, inside the 1.5). |
| D-043 | proposed | 2026-12-18 | The wheel's ring shows what it is turning | The ring of 24 lights round the morph wheel shows the job of whatever is held (D-034). Key held: the circle of fifths, C at the top as on the screen, two lights a key, centred where the key sits: each of the key's three major chords lights the first of its pair and its relative minor the second, in the owner's colours, as the screen's border lights them, and the chord sounding lights white. One step of the wheel moves the six lights round by one key, so the hand turns the circle the eye sees. Voicing held: one light at the voicing's place, moving a light a step, brighter where the chord is in root position. Master held: the whole ring pulses on each beat. A track held: one light at the sound's place in the track's list. Nothing held: the track's colour, as now. |
| D-044 | proposed | 2026-12-18 | Weight from a spinning disc under each key | Keep the keys sinking level (D-004), and put the turning part under the key instead of in it: each key turns a small steel disc lying flat beneath it, through a steep helical cam on the key's carrier, as a push drill turns its bit. A disc 18 mm across and 3 mm thick, 6 g, turned half a turn by the key's 4 mm, feels like 150 g at the key wherever the key is pressed (Claude's sums; no keybed found that does it). The spring, the click and the soft floor stay (D-010): the disc adds the inertia they lack, the part of a heavy key that resists being played fast. Its half turn ends against felt at each end, with the key's own stops. |
| D-045 | proposed | 2026-12-18 | Each key feels like the track it plays | A small latch under each key couples its disc (D-044) or frees it. The touch that gives a row to a track from a key rightwards (D-017) sets the latches as it sets the lights (D-013): keys playing Drums run free of their discs, light and quick like pads, and keep the spring, the click and the soft floor (D-010); keys playing any other track turn their discs and feel weighted. The latch is bistable: one pulse sets it, one clears it, and nothing holds it. It moves only when a split is made, a few times a song, so it can be slow. A freed disc sits in a detent so it cannot rattle. |
| D-046 | proposed | 2026-12-19 | What Capture takes | The clock runs from the first tempo taps on, and the bar lights show it (D-021). The owner plays a part round until it sits (R-23), so Capture keeps the last pass, not the first. A phrase starts with the first note played after two silent bars, or after the last capture. While it goes round, the instrument finds its length: the shortest of 1, 2, 4, 8 or 16 bars at which what is played comes round again, or, if nothing repeats yet, the longest whole run the phrase fills, never longer than the loop (D-014). The bar lights glow dim red over the last full pass of that length, and the red moves forward each time round, so whenever the part sits, a press takes the pass just played. Holding Capture and turning the wheel steps back a pass at a time, for when the one before was the one, and forward again; the red bars follow (D-034's rule). The capture goes into every track the keys played in that pass. Undo takes it back (D-023). The length rule is a first rule, to be tried in the plugin (D-026). Amended since by D-064 (proposed), D-093 (owner): d-064 proposes that a click on an empty slot keeps the last pass, by this rule. 2026-12-25: the owner's D-093 keeps a pass at a length the hand chose; nothing is found by listening. |
| D-047 | proposed | 2026-12-19 | Click an empty track to fill it | A click on an empty track's knob fills it, on the next bar. Drums: its beat starts, the owner's own from the laptop editor or the default (R-13). Bass: an automatic bass starts and follows the chords in the Chords loop, whether Chords is heard or muted (R-12). Mic and Line: the phrase just sung or played loops, taken by D-046's rule from sound the instrument always remembers. Chords, Lead and Pad: as Capture, for that track alone. Once a track holds something its click mutes and unmutes it as before; on Mic and Line the click mutes the loop, and the live voice or guitar is turned down with the knob. Hold a track and press Undo to empty it. As a first answer to which beat: while Drums is held the eight chord keys choose among eight beats, and while Bass is held among eight ways for the bass to move. Playing a beat or a bass line in on the keys stays as it is (D-017) and replaces what the click started. Amended since by D-064 (proposed), D-072 (rejected): d-064 folds this into one rule with D-046 for free slots. What the eight keys do while a slot is held is open again (Q-23). |
| D-048 | proposed | 2026-12-19 | A footswitch socket | One 6.35 mm socket on the back for a two-switch pedal of the common kind. First switch: fill or capture the track last touched (D-046, D-047). Second switch: Undo. Nothing on the instrument needs the pedal. |
| D-049 | proposed | 2026-12-19 | A hold is never a click | A press shorter than about a third of a second, with the knob turned less than about ten degrees, is a click, and that small turn is ignored. A longer press is a hold and never a click, whatever was or was not turned. On Master, a second tap within two seconds cancels the stop the first one asked for and begins the tempo taps. The third of a second and the ten degrees are Claude's starting values, for the mock-up to tune. |
| D-050 | proposed | 2026-12-19 | Weight from a magnet's drag, in place of the discs and latches | Take the disc and the latch out. Give each key's carrier a small aluminium fin that passes through the gap of a fixed magnet as the key sinks. The magnet drags on the moving fin: nothing at rest, more the faster the key goes, about 0.35 to 1.8 N for each metre a second (Claude's sums from a magnet maker's formula, S-47; an order of size, not a design). A soft drum tap at 0.3 m/s meets 0.1 to 0.5 N and a hard chord at 1 m/s up to 1.8 N, beside the spring's 0.5 N. The spring, the click and the soft floor stay (D-010). Before any tool is cut, three keys are built on a bench: D-010 alone, D-010 with the drag, and D-010 with D-044's disc. The owner's hands decide between them. |
| D-051 | proposed | 2026-12-19 | The key from keyboard switches | Keep the caps exactly as they are: piano-shaped, 21 mm pitch, 50 mm long, black keys 8.5 mm wide, lines of light (D-006, D-007, D-008, D-012). Under each cap put a low-profile magnetic key switch in a steel plate, read by a sensor on the board. Each white cap gets a greased wire stabiliser along its length, so it sinks level wherever it is pressed; the short black caps need none. The spring's weight is chosen on a bench from what switch makers sell, 30 to 60 g. A soft pad under each stem gives D-010's floor, read as pressure by the same sensor. Amended since by D-060 (owner): the owner's R-26 asks for the most comfortable compact key that is cheap to make; they half agree with staying close to familiar mini keys. This key's face is already near mini size (an octave 147 mm). |
| D-052 | proposed | 2026-12-19 | The wheel ticks | Under the wheel, a small tapper of the kind in phones and in Microsoft's Surface Dial (S-51) gives one tick a step: a firm tick a fifth under Key; a lighter one under Voicing, doubled at root position; one a beat a minute under Master; one a sound under a track. Morphing stays smooth and silent. The wheel's press is read by a sprung gap and a magnetic sensor. If a flat motor that fits is found later, D-035 can come back and nothing else changes. |
| D-053 | proposed | 2026-12-19 | The back panel | On the hood's back: a locking microphone socket that takes XLR or 6.35 mm plugs, with 48 volts on a small switch beside it; a 6.35 mm input with a switch for guitar or line; left and right outputs on 6.35 mm, the left alone giving mono (R-09); the footswitch (D-048); headphones on 3.5 mm, which also carry the click; MIDI in and out on 3.5 mm; USB-C for charging, for MIDI and for sound to and from a computer; a power key. No radio. |
| D-054 | **owner** | 2026-12-19 | A body of metal and glass, and its character | The body is one aluminium extrusion: floor, front lip, the step under the back row, the hood's back and its sloped face, cut to 266 mm, machined for the screen, knobs, bar lights and sockets, and anodised black. The face over the keys' board and the open area is 4 mm smoked cast acrylic, laser-cut, its legends printed on its back; the circuit board under it is the picture, black, with its gold drawn as art. Two end cheeks of 7 mm cast acrylic close the ends. Then six touches, each to be taken or left on its own: (a) the cheeks in one fluorescent colour, whose cut edges glow with no light of their own; (b) gold op-art in the board, rings round the wheel and a sunburst behind the knobs, kept off the keys' coils; (c) pale sharps on dark naturals, as the Vox Continental reversed its keys; (d) a red jewel lens closing the line of bar lights, lit while capturing; (e) a strip of amplifier covering set into the hood's back, with the name in gold foil; (f) the tray anodised in one deep colour in place of black. |
| D-055 | proposed | 2026-12-19 | Cheaper parts the player never meets | (a) Lights: plain colour lights driven in a grid by fast driver chips, 29,000 dimming cycles a second, in place of lights with a chip in each, which dim at 1,000 to 4,000 and draw 50 to 95 mA in all while dark (S-43); the key lines on their own driver, in a brighter package. (b) Knobs: two plain magnetic sensors under each knob's magnet, read by the second processor, in place of an angle-sensor chip; still contactless (D-015). (c) Microphone preamp: two quiet transistors and an op-amp in place of a preamp chip, in the same noise class on paper. (d) The battery pack bought from a maker that already holds the shipping test reports. |
| D-056 | proposed | 2026-12-19 | Under a hold, the screen names the eight knobs | While a track or Master is held, the screen's middle shows the eight knobs as two groups of four, left and right, in the order the knobs sit either side of the screen, each with its name under the hold and its value as a bar; the held knob shows the track's name and its sound. Let go and the staff is back (D-032). |
| D-057 | proposed | 2026-12-19 | A processor that sleeps and never switches off | A Rockchip RK3566, four cores at 1.8 GHz, on the main board with its own power chip (RK817: supply rails, charger, battery gauge, clock), 1 GB of memory and 8 GB of storage, running Linux with a real-time kernel. The power key puts it to sleep, never off, so the loops and the layout are still there when it wakes. A small second processor (RP2350) reads the keys, knobs and wheel, drives the lights, and lights the keys within a twentieth of a second of the power key while the main one wakes. Two gates before this is canon: Sonido's worst case measured on a cheap RK3566 board, and waking from sleep shown with sound, screen and USB alive. If the first fails, the next chip up (RK3576), not a bought module. |
| D-058 | proposed | 2026-12-19 | Two cells in the hood | Two 21700 lithium cells side by side in the hood, about 32 Wh and 140 g, bought as a finished pack with its protection and its shipping reports. Charged through USB-C at 5 volts, about three hours from empty. About 8 to 9 hours of normal play and 5 to 6 of hard play (Claude's sums). Asleep, weeks. |
| D-059 | proposed | 2026-12-19 | What the keys play when it wakes | It wakes as it slept: the same loops, splits, sounds, key and tempo (D-057). The first time, and after a flat battery, both rows play Chords, in C, with the clock stopped and nothing looping. The chord keys and chords in the key act on whichever track a key is playing, except Drums, where they do nothing. |
| D-060 | **owner** | 2026-12-22 | Eight tracks that hold anything | The eight hood knobs are eight track slots with no fixed parts (R-24). A part goes into any slot, in any order: chords into knob 3, then drums into knob 1, then eight bars of guitar into knob 4. Each loop keeps its own length, 4, 8 or 16 bars, and all go round on one clock, a short loop several times under a long one. Each knob's ring times its loop as it goes round, as Ableton's pie timers do. |
| D-061 | **owner** | 2026-12-22 | Any track is the sound engine or a sampler | Any slot can play from Sonido's engines or be a sampler, and a whole session can be sampling, looping and effects (R-25). |
| D-062 | proposed | 2026-12-22 | A loop whose chords change while it plays | The instrument always knows the key, the chord and the bar, so each looped part remembers its place in the chord, not its exact notes. Build 16 bars once, then play a new progression, and the bass and the melody go with it: a verse and a chorus with no song mode. The wheel moves between two chords: hold the next chord and turn, and the notes change one at a time, so it can stop partway (C to E passes E minor), and the staff writes each step. Sonido's theory crate already works out smallest moves between chords. The circle shows where the chords went, and the keys that stay lit are the notes the two chords share. |
| D-063 | proposed | 2026-12-22 | The room | An effect that makes drums, voice and guitar ring in whatever chord is sounding, from one knob. It replaces Pad's guessed job. With free slots (D-060) it would be something a slot can hold rather than a fixed knob. Sonido's Harmonic Habitat is close, but it guesses the pitch from its input and would have to be told the chord. |
| D-064 | proposed | 2026-12-22 | Play first, then click an empty knob | Play until it sits, then click any empty knob: the last pass loops there, by D-046's rule. No Capture bar. If nothing has been played, a click on an empty knob starts a part from the sound in hand: a drum sound brings its beat, a bass sound follows the chords (D-047). Amended since by D-093 (owner): 2026-12-25: the owner's D-093 says which bars a click keeps, and gives each knob eight clips. |
| D-065 | superseded | 2026-12-22 | Master on the long thumb bar | With knob 8 a track (D-060), tempo, start and volume move to the long bar under the thumb that was Capture (D-023). Replaced by D-072 (rejected). |
| D-066 | proposed | 2026-12-22 | A loop across the keys | Hold the knob of a sound loop and touch a key: the loop is cut up across the keys from there. This is the audit's row that plays your voice (Q-18), and how a slot becomes a sampler to play (D-061). |
| D-067 | proposed | 2026-12-22 | A muted loop keeps its place | A muted loop keeps going round silently, so when it comes back it is where it would have been. Not yet put to the owner. |
| D-068 | **owner** | 2026-12-22 | Patches are made in Sonido's web editor and loaded onto the instrument | Synth, sound and effect patches and rigs are made in Sonido's web editor on a computer and loaded onto the instrument (R-27). A sound can be chosen either way on the instrument: one already known, or flipped through until one grabs the player. |
| D-069 | superseded | 2026-12-22 | A Sound key beside Key and Voicing | A third key, Sound, beside Key and Voicing under the right thumb (D-034). Hold it and turn the wheel to flip through patches while the left hand plays; hold it and press one of the eight chord keys for one of eight favourites set in the editor. Holding a slot's knob gives the same two moves for that slot's loop of notes. It is needed because D-064 has the player choose a sound before any slot is chosen. Replaced by D-072 (rejected). |
| D-070 | proposed | 2026-12-22 | One patch holds the whole sound | One patch holds the synth or the sample, its effects, its morph and, for drums, a beat, so choosing a sound chooses all of it. Today Sonido's patch format (sonido-patch) describes effect rigs only. |
| D-071 | **owner** | 2026-12-22 | Hold a thing, pick with the eight, turn the wheel | One rule for every control: hold a thing, pick with the eight keys, turn the wheel. At rest the eight are the chord types and the wheel morphs. The owner agreed to this grammar only; which things are held, and what the eight and the wheel do under each, are D-072's proposal. |
| D-072 | rejected | 2026-12-22 | Four hold keys: Sound, Key, Voicing, Song | A column of four keys beside the wheel, in the voicing roller's place: Sound, Key, Voicing and Song, from back to front. Under Sound the eight are favourite patches and the wheel flips through the rest (R-27). Under Key the eight are modes and the wheel walks the circle of fifths (D-034). Under Voicing the eight are chord shapes the player has kept and the wheel rolls inversions. Under Song the eight are moments, such as a verse or a chorus, and the wheel is tempo. Holding a slot's knob, the eight are its takes and the wheel changes its patch. Song takes over Master's jobs, so no knob or bar is Master. Undo takes the Capture bar's place (D-064). |
| D-073 | proposed | 2026-12-22 | A dark key keeps, a lit key brings back | Under a hold, the eight keys show what is there: a lit key holds something, such as a take, a moment or a kept shape, and a press brings it back; a dark key is empty, and a press keeps what was just done there. Amended since by D-093 (owner): 2026-12-25: under a held knob the eight are that track's eight clips, and under the wheel eight sections (the owner's D-093). |
| D-074 | proposed | 2026-12-22 | Finish a song on it or in Ableton | A song can end on either (R-31). On the instrument: playing the moments through is the song, and every track of that run is kept, so one part can be played again over it without redoing the rest. In Ableton: the session opens laid out, the eight slots as tracks, takes as clips and moments as scenes, and a clip changed there can come back into a knob. |
| D-075 | rejected | 2026-12-22 | A Shift bar under the right thumb | A bar of 52 x 11 mm along the front edge, under the chord types and beside the wheel, held by the right thumb as a space bar is. The keys always play and Shift never touches them, so the left hand goes on. While it is held, the near row of chord types becomes Sound, Key, Tempo and Volume, for the wheel to turn, and the far row becomes four snapshots of which loops play. Four taps on it count in the tempo; pressing the wheel under it starts and stops. |
| D-076 | proposed | 2026-12-22 | The chord types in two rows of four | Maj, Min, Sus and Dim in the near row, 6, 7, M7 and 9 in the far one, so each of four fingers has a column. Two columns of four, as before, stack the keys front to back against the hand. As drawn with D-075, 12.1 x 16.1 mm each against 11 x 11, about 60% more area (Claude's sums). |
| D-077 | proposed | 2026-12-22 | The rings are closed pies, one slice a bar | Each knob's ring is a closed circle, a smooth band rather than 15 dots over 270 degrees. It fills clockwise from 12 o'clock and is cut into one slice a bar, so a 4-bar loop shows four fat slices and a 16-bar loop sixteen thin ones, and loops of every length come back to 12 together. A muted loop is a hollow outline and an empty slot a thin circle, so neither rests on colour alone. Level shows only while the knob is touched. |
| D-078 | proposed | 2026-12-22 | Undo is a turn back on the loop's own knob | No Undo key. Push a loop's knob in and turn it: it steps through that slot's takes, so undo is one step back, aimed at the loop it belongs to, with one hand. |
| D-079 | proposed | 2026-12-22 | You play the outside of the chord; it plays the inside | With a kind of chord on (held, latched, or chords in the key), the front row gives the root and the back row picks the top note. The instrument fills the notes between, close under the top so that they hardly move from chord to chord, and lights them on the keys. One left hand does both (D-002), so the right hand is free. A back-row key on its own just plays its note. The top stays where it was left until another is played, and more notes held go into the chord too. When the back row wears another sound's colour it plays that sound, and the chord stays put. With no kind of chord on, both rows are bare keys (R-05). Voicing needs no control. |
| D-080 | proposed | 2026-12-22 | The open area holds the wheel and the eight, and nothing else | Beside the front row, the wheel; to its right, the eight in two rows of four. The near row is Maj, Min, Sus, Dim; the far row M7, 7, 9, 6. The right thumb rests on the wheel and the fingers on the eight: the fingers say what kind of chord, the thumb morphs it. The eight sit 15.25 mm apart, each cap 14.25 x 24, so one finger on a seam presses two: Maj and M7 a major seventh, Min and 7 a minor seventh, Sus and 9 a sus with a ninth, Dim and 6 a diminished seventh. One finger where Min, Sus, 7 and 9 meet presses four, a minor eleventh. A dominant seventh takes two fingers, Maj and 7. No Capture bar, no Undo key, no roller, no hold keys, no Shift, no Master knob. What they did is in D-081 to D-085. |
| D-081 | proposed | 2026-12-22 | The ring is the whole loop, and red on it means a click keeps what you just played | Round each knob, sixteen windows in four groups of four, like the bar lights on the crest (D-021), and one thin ring hugging the knob. The windows always hold the whole loop, clockwise from the top: what has gone is bright, what is to come is dim. So a 16-bar loop shows a bar a window and a 4-bar loop a beat a window, and all of them come back to the top together. Four states: empty, dark. The sound in your hands (D-082), the thin ring alone. A loop playing, its windows. A loop muted, the thin ring bright and the windows very dim, so neither state rests on colour alone. When there is a pass worth keeping, red shows on the ring. Red means a click keeps it; no red means a click mutes or brings back. Kept on an empty knob, the pass loops there and the knob is that loop's level. Kept on a loop that is sounding, it goes on top. Kept on a loop that is muted, it takes its place. So a bad pass needs no undo: mute it, play it again, click. The older takes are lit on the eight while the knob is held (D-073). Amended since by D-093 (owner), D-094 (owner): 2026-12-25: the owner's D-093 says which bars a click keeps, and D-094 shows them in red on the strip. |
| D-082 | proposed | 2026-12-22 | One sound in your hands, found on an empty knob | There is always one sound in your hands. It sits on an empty knob, whose thin ring is lit in the colour of its kind: orange for drums, green for chords and so on. Turn any empty knob and sounds go by while the other hand plays. Hold an empty knob and the eight become kinds of sound, with the wheel running through the kind picked. Play, click that knob, and the part is kept there (D-081). Click an empty knob without playing and the sound starts its own part: the kit's beat, or a bass that follows the chords (D-047). A knob with a loop: turn for level, click to mute, push and turn for the filter, double-click and everything else drops out until the next. Hold it and the other seven shape its sound (D-017), the wheel changes its patch, and touching a key gives it the keys from there. Amended since by D-093 (owner): 2026-12-25: holding an empty knob shows its eight clips (the owner's D-093), so the eight no longer choose a kind of sound there. Turning the knob still does. |
| D-083 | proposed | 2026-12-22 | The first loop sets the key and the tempo; one finger across two keys changes them | The first loop kept sets both. To change the key, lay one finger across Maj and Min, printed KEY on the front lip, and roll the wheel: it walks the circle of fifths a fifth a step, ticking (D-052), with the wheel's lights and the screen showing it (D-043), and the band moves on the next bar. A push of the wheel swaps major and minor. A tap on the two turns chords in the key on or off. With the band stopped, touching a note sets it: the front row major, the back row minor. To change the tempo, lay one finger across Sus and Dim, printed TEMPO: tap four times, or hold and roll. While they are held the other six keys are the feel: straight, swung and the click. With MIDI clock coming in, the instrument follows it. The two must go down together, and the wheel is theirs only after about a third of a second, so a slip changes nothing. Amended since by D-093 (owner), D-094 (owner): 2026-12-25: the first loop does not set the key or the tempo (D-093, R-38). The metre is chosen under the tempo's hold (D-094). |
| D-084 | proposed | 2026-12-22 | Push the wheel: volume, stop and start | At rest the wheel morphs. Push it in and turn, and it is the output volume. Push it and let go without turning (under a third of a second and ten degrees, by D-049's rule) and the band lands together on the next downbeat and rings out. Push again before then and it plays on. Push when stopped and it starts from the top. Printed small round the wheel: PUSH + TURN VOLUME at the back, PUSH STOP at the front. Amended since by D-093 (owner): 2026-12-25: the wheel pushed in and held shows the eight sections (the owner's D-093). |
| D-085 | superseded | 2026-12-22 | A new section is new chords | Play the same chords and they layer. Play different ones and the whole band follows your hands (D-062). Click an empty knob to keep them, and there are two sets of chords. From then on, one click on either set takes the band there on the next bar and brings back whoever was playing with it. On the pedal (D-048), the first switch keeps the pass and the second goes to the next chords; it was Undo, which D-081 no longer needs. Replaced by D-095 (owner). |
| D-086 | proposed | 2026-12-22 | The key on its switch, with a wire that keeps it level | How D-051 is built, as modelled. Every key and each of the eight rides the same bought low-profile magnetic switch, 40 in all, in a steel plate 1.2 mm thick. A sensor on the underside of the board below reads each stem. Travel 3.5 mm in place of 4. Beside each white key's switch, a small greased black acetal rail holds a bent spring-steel wire, 1.5 mm thick. The cap hangs on the wire, so when one end goes down the other goes too. All 19 rails are alike and so are the 19 wires. Each rail's two legs snap through the plate and the board, so the rails also hold the board on: no screws. The sharps are short and need no wire. |
| D-087 | proposed | 2026-12-22 | One extrusion, three trays, two ends, eight screws | How D-054's body is built, as modelled. One length of 6063-T5 aluminium, 252 mm, black anodised, is the floor, the front lip, the step, the hood and the back wall. Four screw channels run its whole length, so the end screws cut their own threads. Everything else slides in from the right-hand end as three trays: the front row with the wheel and the eight; the back row; the hood. Two ends of 5 mm sheet and eight screws close it. The metal floor cools the processor, so there is no fan. |
| D-088 | proposed | 2026-12-22 | Quiet, black steel under the keys | The two plates that hold the switches are 301 stainless steel, half hard, 1.2 mm, with a thin black coat; laser-cut in a run of 1,000 and stamped at 10,000. Their long edges lie on wide shelves in the extrusion, wrapped in four alike strips of silicone, so no metal touches metal and no screw holds them. Three acetal posts stand under the eight, where a palm lands. A sheet of silicone 1 mm thick under the front board stops it ringing. Three silicone strips, 240 x 6 mm, are the feet. Everything that shows between the keys is black. |
| D-089 | proposed | 2026-12-22 | One main board with every socket, and a flat battery in a steel tin | The main board, 220 x 36.4 mm, lies at the back of the floor with all the sockets on it and its processor underneath, against a pad on the metal. The battery is two flat cells end to end, 110.5 x 40 x 6.2 mm each, about 25 Wh, in a closed steel tin under the back row, with a safety board and a heat sensor at its left end. There is 1 mm to spare for the cells to swell as they age. It comes out at the left-hand end after four screws, by an orange ribbon. |
| D-090 | proposed | 2026-12-22 | Two small speakers behind the ends | One 28 mm driver behind each end, playing through a spiral of small holes. The live microphone never goes to them, so they cannot howl: a voice comes out of the sockets and the headphones only, or loops back once it is recorded. |
| D-091 | proposed | 2026-12-22 | Solid brass knobs in a hood made of flat sheets | Each knob is one piece of lead-free brass (C69300), 16 mm across, about 9 g, with 60 fine grooves. It turns for ever in stiff grease in a milky bearing whose rim is D-081's thin ring of light, and clicks 0.3 mm. A magnet on its foot and two sensors on the board read it, so nothing touches and nothing wears. The hood is a stack of flat sheets: a smoked acrylic face, 3 mm; a black mask with the ring's windows; one board with every light; the screen's glass under a window in that board (D-037). The metal's own slots hold the stack, with a soft strip under each lip, and a press on the face still meets solid metal. Amended since by D-094 (owner): 2026-12-25: the crest has 80 lights, each white and red (the owner's D-094), where this counts 64. |
| D-092 | proposed | 2026-12-22 | The look, as modelled | Black, with three things that are not. Touch (a), the ends: 5 mm fluorescent orange acrylic in a slow wave, whose cut edges glow with no light of their own. Touch (b), the gold: a sunburst behind the smoked face, stopping short of every light, and curling lines under the wheel, one set printed on the deck and one on the underside of the clear wheel curling the other way, so they shimmer as it turns. Touch (c), the sharps: pale, on dark naturals, and glowing whole. The naturals have their line of light. The words on the eight sit at each key's outer end, where a finger does not cover them. The wheel is 40 mm of clear acrylic, 4 smaller than D-052's, on a brass hub in an oil-filled bearing, with 24 lights shining up through it. Left out: (d), the red jewel, because red now means one thing, on the rings (D-081); and (e), the amplifier strip, because there is no name to put on it. (f), the coloured anodise: black for now. |
| D-093 | **owner** | 2026-12-24 | Session View, folded onto eight knobs and eight keys | A knob is a track and its ring is that track's pie (D-060, D-081). Nothing happens unless a hand asks, and what is asked lands on the next bar line, with the ring blinking until it does. Clips: hold a knob and the eight are its eight clips, read like a page, far row first. A lit key holds a loop and the bright one is playing. Press a lit key and it takes over on the next bar. Press a dark key and the next loop kept on that knob goes there. Sections: push the wheel in and hold, and the eight are eight sections, as Ableton's scenes are. Press a lit one and every track goes there on the next bar; a track with nothing of its own in that section plays on, so a beat carries over a change of chords. Press a dark one and everything playing is copied there, with its mutes, and the band is in it with no change to the ear; then parts are muted, or one is played again, which is how a verse becomes a chorus. While either is held, the screen's middle shows the same two rows of four: a clip's length in bars, or the tracks a section holds. Keeping: an empty knob is turned to choose the sound (D-082), pushed and turned to choose the length, 1, 2, 4, 8 or 16 bars, and clicked to keep. A click keeps the last whole phrase of that length, counted from the top of the clock, and the strip shows those bars in red before the click (D-094). So the click may come at any time in the round after the good one, and the loop joins in step. On a clip that is sounding the pass goes on top; on a muted one it takes its place (D-081). While a knob is held, a second press on its bright key takes the last layer off, and another puts it back. The tempo is tapped, rolled or clocked (R-08) and the key is set by hand (D-083). |
| D-094 | **owner** | 2026-12-24 | A strip that forms the metre | 80 lights in one even row along the crest, 3 mm apart, where 64 stood in fixed groups. One light is a beat, and a light left dark is the bar line, so the groups are made by light and not by the mask. In 4/4 that is 16 groups of four, as the owner chose. In 3/4 it is 16 groups of three. In 5/4, six lights a bar, it shows 8 bars at a time. Metres counted in eighths light the first of each beat brighter: 6/8 is two threes, and 7/8 is two, two and three. Each light can also show red, for the bars a click will keep (D-093). The metre is chosen where the tempo is: one finger across Sus and Dim (D-083), then push the wheel in and roll. The strip re-forms as it turns, and the screen names the metre. The rings do not change with the metre: a ring is the whole loop, in four quarters. A loop keeps its length in beats if the metre changes under it, as Move's does (S-63). |
| D-095 | **owner** | 2026-12-25 | A section is a copy with parts taken away, and a track plays on unless it is changed | A new section is made by copying everything that is playing, and then taking parts away by muting them, or playing one part again. When the band moves from one section to another, a track with nothing of its own in the new one plays on. A section remembers its mutes. |

## Sources

| Id | Source | Where |
|---|---|---|
| S-01 | Hammond, US patent 2,253,782 (filed 1940): organ keys on pairs of leaf springs, translating without a pivot | <https://patents.google.com/patent/US2253782> |
| S-02 | Sound On Sound review of the Orchid: 305 x 190 x 50 mm, 1.8 kg | <https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid> |
| S-03 | Roland MC-707 owner's and reference manuals: what needs SHIFT or the screen | <https://static.roland.com/assets/media/pdf/MC-707_Reference_eng02_W.pdf> |
| S-04 | MusicRadar review of the MC-707: 'Lots of menu-diving' | <https://www.musicradar.com/reviews/roland-mc-707> |
| S-05 | Ableton Push 3 manual: pad colours by role (root in the track colour, in-scale white, played green) | <https://www.ableton.com/en/push/manual/> |
| S-06 | Boss RC-505mkII owner's manual: the loop ring shows status, position and level, chosen in a setting | <https://www.adorama.com/col/productManuals/BSRC505MK2.pdf> |
| S-07 | Sellen, Kurtenbach and Buxton (1992), 'The prevention of mode errors through sensory feedback': a held mode caused fewer mode errors than a latched one | <https://www.billbuxton.com/ModeErrors.html> |
| S-08 | Bourns PEC11R encoder datasheet: 30,000 rotation cycles minimum | <https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf> |
| S-09 | SK6812MINI-E RGB LED datasheet: light output and 1.2 kHz PWM | <https://akizukidenshi.com/goodsaffix/sk6812mini-e.pdf> |
| S-10 | FAA human factors design guidance citing MIL-STD-1472G: knobs at least 25 mm apart centre to centre, 51 mm preferred, at least 13 mm high Note: The spacing table was read from a related FAA page; this PDF's exhibit is an image. | <https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf> |
| S-11 | Sound On Sound review of the CME Xkey: level-travel keys, about 3 mm of travel, limited nuance | <https://www.soundonsound.com/reviews/cme-xkey> |
| S-12 | Boyle, Boyle and Booker (2015), pianist hand spans: mean 2-5 span 17.0 cm men, 15.7 cm women | <https://paskpiano.org/wp-content/uploads/2023/10/Boyle-Boyle-Booker-_APPCA-2015_Dec-2015.pdf> |
| S-13 | Hand morphometry of 51 young adults (Anatomy and Cell Biology, 2024): finger length differences, thumb tip about 56 mm behind the index tip | <https://synapse.koreamed.org/articles/1516087497> |
| S-14 | Chopin's sketch for a piano method, as quoted: 'the long fingers will occupy the high keys, and the short fingers the low keys' | <https://spot.colorado.edu/~korevaar/Chopin%20talk.htm> |
| S-15 | Piano key dimensions: white key 23.5 mm, octave 164 to 165 mm (Wikipedia); black key widths of eight pianos (patent CA2921912, prior-art table); black keys about 12.5 mm high (piano technicians' list) | <https://en.wikipedia.org/wiki/Musical_keyboard> |
| S-16 | Goebl, Bresin and Galembo (2005): touch, key travel and loudness on a grand piano | <https://iwk.mdw.ac.at/goebl/papers/Goebl-Bresin-Galembo_JASA2005_PianoAction.pdf> |
| S-17 | A haptic grand piano key (Machines, 2020): 9.5 mm dip, finger forces | <https://www.mdpi.com/2075-1702/8/4/76> |
| S-18 | Nakamura, moments of inertia of piano actions (the basis of Claude's estimate of hundreds of grams felt at the key) Note: The research kept no address for this PDF. |  |
| S-20 | Screenshots of the owner's circle-of-fifths phone app (shared 2026-12-17): the wheel's key chords lit as a wedge; in the centre a staff with the chord chosen, under the signature of that chord's own key (in C: C with none, Em with one sharp, F with one flat); Roman numeral buttons below, the minor row in the natural minor (i, ii°, III, iv, v, VI, VII) Note: Screenshots, not a web page. |  |
| S-21 | 2.4-inch 320 x 240 TFT panels: 36.72 x 48.96 mm of picture; glass 42.72 x 58.50 (Orient AFY240320A1), 42.72 x 59.46 (Displaytech DT024DTFT) and 42.72 x 60.26 mm (4D Systems) Note: Figures from a web search's summaries of these datasheets (2026-12-17); the datasheets were not read in full. | <https://www.mouser.com/catalog/specsheets/Displaytech_08232016_DT024DTFT.pdf> |
| S-19 | Finger drummers on pads against keys (Quest for Groove forum): short travel preferred | <https://questforgroove.discourse.group/t/what-advantages-of-a-pad-controller-over-regular-keyboard/703> |
| S-22 | The Orchid's operation manual (v4.0.1, November 2026) and reviews: a tap of the Key dial turns Key Mode on or off and a turn picks the key; in Key Mode one finger plays the key's chord on each note, and out-of-key notes snap to a nearby chord in the key; owners call the voicing dial 'a standout feature' and 'wonderful and wonderfully implemented', and MusicRadar praises cycling through inversions 'with a simple flick of the wrist'; it is played while chords are held Note: The maker's support site refuses automated reading, so the manual was read from a copy a third party uploaded. | <https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments> |
| S-23 | FAA Human Factors Design Standard HF-STD-001B (2016): 13 mm edge to edge between a push button and a rotary control (Exhibit 5.4.1.1.3.8); 25 mm between push buttons pressed by the thumb (5.4.1.5.8.1); text at least 16 minutes of arc where legibility matters, 20 to 22 preferred, at least 10 where reading is not time-critical, from the farthest expected distance (5.6.2.5.6.5 to .9, 5.3.1.7.10) | <https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf> |
| S-24 | MIL-STD-1472H: detents wherever a control works in steps (5.1.1.1.4); rotary selectors 15 to 40 degrees a step, 30 to 90 where positions are found by touch, at most 24 positions (Figure 6); the same control spacings as S-23 (Table III, Figure 14); characters at least 16 minutes of arc on dot-matrix displays (5.2.2.20.5) | <https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf> |
| S-25 | Reading distance and size: phones are read at about 33 to 37 cm (Boccardo 2021, 233 people, 37 cm; Boccardo 2023, 217 people, 33 cm before presbyopia and 40 after; Chen 2022, 600 people photographed in public, 34 cm); a glance-reading study found capitals of 15 minutes of arc much slower to read than 20 (Dobres 2016); printed staves average 6.9 mm across 63 scores, and keyboard players read at about 0.5 m (Essex, 2014); engravers' staff sizes, 6.3 mm for song books and 7.0 mm standard (LilyPond) Note: The 50 to 72 cm seated distance and the 40 to 60 degree view were worked out from surveyed eye heights (FAA) and seat and table heights (HFES 100 draft), not measured. | <https://pmc.ncbi.nlm.nih.gov/articles/PMC8093538> |
| S-26 | Grane, thesis (Luleå University of Technology, 2012): choosing from a menu on a rotary control with a click between items, overshoots per ten choices were 4.2 with clicks alone, 0.7 with the picture alone and 0.1 with both | <https://www.diva-portal.org/smash/get/diva2:990419/FULLTEXT01.pdf> |
| S-27 | MacKenzie, Sellen and Buxton (CHI 1991): dragging with a trackball, the thumb holding its button while the fingers roll the ball, raised errors from 3.9 to 17.3 percent; Li, Hinckley, Guan and Landay (CHI 2005): most errors entering a held mode came from pressing the button late, and a 37 ms grace window would have removed half of them | <https://www.yorku.ca/mack/CHI91.html> |
| S-28 | Named holds on other instruments: Elektron's Digitakt II stages a tempo turned with FUNC held and applies it when FUNC is let go; Polyend Tracker's wheel sets the tempo while Song is held and the volume while Master is held; Ableton Move's wheel changes job under held keys; and an essay on the Synthstrom Deluge's unmarked combinations that can only be learnt from the manual | <https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf> |
| S-29 | Motor-made feel: SmartKnob (32 mm motor, 15 mm tall with its magnet; strain gauges sense presses; a 1 kHz loop), its motor at US$45.95 (SparkFun ROB-20441), BMW's 2001 iDrive built on US$2.50 motors, Native Instruments' Traktor S4 MK3 jog wheels, Melbourne Instruments' Roto-Control, Logitech's switchable magnetic ratchet (patent US12032760B2), an electromagnetic-brake knob (DAFx 2021, under 10 euros at scale), and how small a torque ripple people feel (Tan 2008) Note: Power, heat and the 4.3 degree cogging period are the research's own calculations from datasheets. | <https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md> |
| S-30 | 2.4-inch IPS panels: 80 degrees each way; standard versions about 350 nits, up to 480 (Newhaven NHD-2.4-240320AF-CTXP), bright versions 850 to 1200 (Newhaven NHD-2.4-240320AF-CSXP, US$13.94; Crystalfontz CFAF240320A0-024SN, 850 nits, US$14.20 at 1000); sunlight needs about 800 nits and low reflection; TN panels of the same size reach only 50 to 55 degrees | <https://newhavendisplay.com/content/specs/NHD-2.4-240320AF-CSXP.pdf> |
| S-31 | Players' complaints about holds and modifiers on other instruments: Elektronauts forum posts on held FUNC slips that wiped or reloaded patterns, on holds that tie up a hand and requests to latch them, on tempo moved by an unnoticed knob bump, and on modes owners got stuck in; Sound On Sound on Polyend Play's touch-sensitive encoders jumping modes Note: Single owners' reports, not counts. | <https://www.elektronauts.com/t/220246/1> |
| S-32 | DS Standard Foundation: DS6.0 (152.4 mm octave) and DS5.5, the 7/8 keyboard (140.7 mm), keeping close to a conventional keyboard's natural-to-sharp ratio | <https://dsstandardfoundation.org/the-standards/> |
| S-33 | PASK, players' feedback on smaller keyboards: they adapt 'generally within a few hours' and swap back and forth between sizes | <https://paskpiano.org/summary-of-feedback/> |
| S-34 | AIST Japanese hand dimensions (327 men, 203 women; ISO 7250-1 items): finger breadths at the last joint, 5th, 50th and 95th percentiles | <https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf> |
| S-35 | US patent 7,186,907: on a pivoted key, weight needed falls with distance from the pivot ('40 grams a distance of D ... 20 grams at a distance of 2D') and travel grows with it | <https://patents.google.com/patent/US7186907> |
| S-36 | US patent 8,865,989: each lever's inertia is reflected to the key by the square of its ratio; a 9.8 g hammer at 5.6 to 1; one whole action's effective mass 615 g | <https://patents.google.com/patent/US8865989> |
| S-37 | Living hinge design notes (MIT course copy): no test has worn out a well-made polypropylene hinge; tests stopped at about a million flexes | <https://stuff.mit.edu/afs/athena/course/2/2.75/resources/random/Living%20Hinge%20Design.pdf> |
| S-38 | Doepfer price list, valid from November 2026, with 19% VAT: Fatar 61TP/9 unweighted keybed 180 euros; 88TP/40GH graded hammer action 750 euros | <https://doepfer.de/preise.htm> |
| S-39 | Sound On Sound review of the CME Xkey37: keys 'depressing in exactly the same way no matter where you press along their length' | <https://www.soundonsound.com/reviews/cme-xkey37> |
| S-40 | Telepathic Instruments' Orchid page: chord type buttons over chord modifier buttons; 'Combine chord type buttons to discover them all' | <https://telepathicinstruments.com/products/orchid-orc-1> |
| S-41 | MusicRadar review of the Orchid: 'The keyboard feels cheap and lightweight' | <https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review> |
| S-42 | Keys read by magnets, as gaming keyboards build them: NuPhy's Air75 HE (12.8 mm tall at the front, 18.4 at the back, read 8,000 times a second, plate-mounted stabilisers, US$129.95); Gateron's low-profile Magnetic Jade switch (3.5 mm of travel, 30 g, a firing point anywhere from 0.1 to 3.3 mm, 100 million presses); Keychron on how such keyboards work Note: Read for the 2026-12-19 audit; research/2026-12-19-audit/agents/keybed-and-making.md and key-feasibility.md. | <https://nuphy.com/collections/vendors/products/nuphy-air75-he-magnetic-switch-gaming-keyboard> |
| S-43 | Light drivers: Lumissil's IS31FL3741A and IS31FL3743B dim at 29 kHz and draw about 1 to 2 millionths of an amp shut down; lights with a chip in each (SK6805) dim at 1 kHz, or 4 kHz in the smallest, and draw 0.3 to 0.5 mA each while dark Note: research/2026-12-19-audit/agents/ui-parts.md. | <https://www.mouser.com/datasheet/2/198/IS31FL3743B_DS-1949553.pdf> |
| S-44 | Processors: Raspberry Pi's Compute Module 5 from US$67.50 and its price rises of February 2026; Rockchip's RK817-5 power chip at US$1.54; the RP2350A at US$0.80 on a reel; the RK3326 out of stock. No price for the RK3566 could be read Note: research/2026-12-19-audit/agents/electronics-core.md. That Raspberry Pi's modules cannot sleep with their memory alive is recalled there, not read. | <https://raspberrypi.com/products/compute-module-5> |
| S-45 | Battery: Molicel's P45B 21700 cell (4.5 Ah, 70 g, 21.55 x 70.15 mm, US$7.99 one-off); what testing a battery pack of one's own design costs (UN 38.3 about US$5,000 to 7,000, IEC 62133 about US$6,000 to 10,000) | <https://www.18650batterystore.com/products/molicel-p45b> |
| S-46 | Hewlett-Packard Application Note 1015: what makes a lit display readable in sunlight (contrast against the lit background, and dark filters over the light) Note: The sums for a 1 mm line under smoked plastic are the research's own; research/2026-12-19-audit/agents/key-feasibility.md. | <https://www.hpmemoryproject.org/an/pdf/an_1015.pdf> |
| S-47 | K&J Magnetics on eddy-current brakes: the drag of a magnet on a moving sheet of metal, and a formula for its size Note: An order-of-size sum only; research/2026-12-19-audit/agents/key-feasibility.md. | <https://www.kjmagnetics.com/blog/eddy-current-brakes> |
| S-48 | Bodies and finishes: what an aluminium extrusion costs (Gabrian); JLCPCB's price for gold over more than 30 percent of a board; Sound On Sound on Teenage Engineering's Pocket Operators, 'a bare skeleton circuit board' of 'toy-like construction'; Reverb's history of the Vox Continental (reversed keys, orange lid, chrome legs) Note: research/2026-12-19-audit/agents/body-and-finish.md. No page on Negative's Rotation Station was found. | <https://www.gabrian.com/cost-of-custom-aluminum-extrusions/> |
| S-49 | Loopers and band boxes on sale in December 2026: Boss RC-505mkII (48 volts, 1 megohm instrument inputs, five faders); DigiTech Trio+ manual (worked by foot; bass and drums made from a guitar's chords, one chord a beat); Ableton Move manual and shop page (Capture catches notes, not sound; a microphone or guitar needs an outside preamp; 4 hours); Sound On Sound's review of the Akai MPC Live III; Synthstrom's Deluge (6 hours); Loopy Pro's App Store page (sound captured after the fact) Note: research/2026-12-19-audit/agents/market-loop-bands.md, which says what was read of each. | <https://www.boss.info/US/products/rc-505mk2/> |
| S-50 | Chord instruments on sale in December 2026: Future Music's review of the Orchid (chords kept inside one octave, a bass that follows the chord's root, 20 fixed beats, no clock in, a small output socket); Roland's GO:KEYS 5 (a microphone input with harmony voices, parts that mute); Sound On Sound's review of the OP-XY (16 hours, a built-in microphone, US$2,299) Note: research/2026-12-19-audit/agents/market-chords.md, which says what was read of each. | <https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/> |
| S-51 | A tapper under a dial: iFixit's teardown of Microsoft's Surface Dial; the DRV2605L tapper driver at US$2.30 Note: research/2026-12-19-audit/agents/key-feasibility.md and ui-parts.md. | <https://www.ifixit.com/Teardown/Microsoft+Surface+Dial+Teardown/74808> |
| S-52 | 301 stainless steel, half hard, for the key plates: McMaster-Carr lists 110,000 psi (758 MPa) at which it starts to bend for good; Online Metals lists 120,000 psi and its stiffness Note: Seen in search results on 2026-12-22, not opened. | <https://www.mcmaster.com/products/stainless-steel/specifications-met~sae-ams5518> |
| S-53 | A 28 mm speaker, 5.2 mm thick, 2 W, 8 ohm (Same Sky CMS-28528N-L152): about US$2.41 each at 1,000 from TME Note: Seen in search results on 2026-12-22, not opened. | <https://www.tme.com/ca/en/details/cms-28528n-l152/speakers/same-sky-r/> |
| S-54 | The European Union's battery regulation, 2023/1542: from 18 February 2027 (Article 11) a portable battery must be one the user can take out and replace; and the Commission's guidance of 2026 on it Note: Seen in search results on 2026-12-22, not opened. Which tools and fasteners pass is in the guidance and was not read. | <https://eur-lex.europa.eu/eli/reg/2023/1542/2025-07-31/> |
| S-55 | Fluorescent acrylic sheet: Perspex recommends it for indoor use only and lists its orange in 3 mm as standard; 3A Composites lists fluorescent sheet from 3 to 15 mm; Simply Plastics sells 3, 5 and 10 mm, within 10% and 0.4 mm of its thickness Note: The first two pages were read on 2026-12-22; the third was seen in search results. No fluorescent polycarbonate sheet, which would not shatter, was found in stock. | <https://www.perspex.co.uk/materials/perspex-cast-acrylic/fluorescent/> |
| S-56 | Smoked acrylic sheet: extruded sheet keeps within 5% of its thickness (Perspex, Simply Plastics); listed dark and light smoke pass about 41% and 61% of the light, and some greys 3 to 15% Note: The thickness was read on 2026-12-22; how much light passes was seen in search results. | <https://www.perspex.co.uk/products/extruded-acrylic> |
| S-57 | Lead-free brass C69300 (Concast: 0.02 to 0.09% lead, 8.3 grams a cubic centimetre, machinability 85); and the end of the European Union's allowance for lead in brass, 30 June 2027 (Directive 2025/2364, as LEMO tells its customers) Note: Concast's page was read on 2026-12-22; the other two were seen in search results. | <https://www.concast.com/c69300.php> |
| S-58 | Flat lithium cells: they swell with age, one patent saying 8 to 10% of their thickness over 500 cycles may be typical; one cell's sheet allows charging from 0 to 45 degrees and use from -20 to 60 Note: Seen in search results on 2026-12-22, not opened. The cells in the model are not a maker's: get the maker's own sheet. | <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11158897> |
| S-59 | How acrylic burns: UL 94 HB, the class that burns slowly and does not put itself out (Acrylite, Plaskolite) Note: Seen in search results on 2026-12-22, not opened. | <https://www.acrylite.co/resources/knowledge-base/article/what-are-the-flammability-ratings-and-test-results-of-acrylite-r> |
| S-60 | Makers' drawings behind the 3D model's sizes: Gateron's low-profile KS-33 switch (the low-profile magnetic one's own drawing was not found), its full-size magnetic KS-20 (a sensor under the board, centred under the stem) and its two-unit levelling wire (housings 6 mm wide); Neutrik's microphone and 6.35 mm sockets Note: Read on 2026-12-22. | <https://gateron.com/u_file/2311/10/file/GATERONKS-33LowProfile20RedSwitchBlackBottomHousing-KS-33H10B050NN-Y24.pdf> |
| S-61 | Ableton Live 12 manual: a pie chart for each track with the loop's length in beats; clips that start on a global quantisation; Session Record; Capture MIDI, which finds the phrase and the tempo itself; Capture and Insert Scene; a tempo and a time signature for each scene Note: Read on 2026-12-24. | <https://www.ableton.com/en/live-manual/12/session-view/> |
| S-62 | Ableton Push 3 manual: Scene and Clip Workflow (New, Duplicate); Fixed Length with Phrase Sync, which also loops the last bars of a recording; Double Loop; Capture; the time signature under the held Metronome button; a waiting clip pulses Note: Read on 2026-12-24. | <https://www.ableton.com/en/push/manual/> |
| S-63 | Ableton Move manual and release notes: a loop of up to 16 bars shown a line a bar; Double Loop; Capture assumes the first note starts the clip and offers three tempo guesses; a time signature for the whole Set, in a menu, since version 2.1, with clips keeping their length in beats Note: The manual was read on 2026-12-24; the release notes were seen in search results. | <https://www.ableton.com/en/move/manual/> |
| S-64 | Loop stations: the Singular Sound Aeros manual (tracks drawn as clocks and waveforms with a line for each beat and bar; six song parts; locked tracks; a tempo and a time signature needed for its quantised mode); Roland's support article on the Boss RC-505mkII (the beat is set for each memory before recording and cannot be changed afterward) Note: The Aeros manual was read on 2026-12-24. Roland's article was seen in search results; the page itself gave nothing to a plain reader. | <https://singularsound.com/wp-content/uploads/2021/04/Aeros-Loop-Studio-Manual-Firmware-3.4.2-Printer-Friendly.pdf> |
| S-65 | Time signatures on grooveboxes: Akai MPC 3.9 release notes (for each sequence and each clip); the Deluge (none of its own, by clip length); Novation Circuit Tracks (by pattern length); Elektron (by a track's length and scale); Teenage Engineering EP-133 (a section in its guide) Note: The MPC notes were read on 2026-12-24. The rest were seen in search results; the EP-133 guide gave only its headings. | <https://cdn.inmusicbrands.com/Software/15JM26PSBC/MPC%203.9%20Release%20Notes.pdf> |
| S-66 | Prices on 2026-12-24: the Orchid 649 dollars, sold out (its maker's page); Ableton Move 549, marked down from 648; Novation Circuit Tracks 399.99; Elektron Digitakt II 1,099; PopuPiano 279.99 on offer Note: The Orchid's page was read. The others were seen in search results, with no date on them. | <https://us.telepathicinstruments.com/products/orchid-orc-1> |
| S-67 | What music shops keep: about 30 to 40% of the price, by a shop-software maker and an old trade answer Note: Seen in search results on 2026-12-24, not opened. Anecdotal: no maker's accounts were found. | <https://musicshop360.com/blog/gross-margin-by-product> |
| S-68 | Ableton's book Making Music, by Dennis DeSantis, "Arranging as a Subtractive Process": fill the whole arrangement at once, then take away; and Ableton's note on Danny J Lewis, who turns every clip off and brings them back one by one Note: Read on 2026-12-25. Lewis's own account is a video, and was not watched. | <https://makingmusic.ableton.com/arranging-as-a-subtractive-process> |
| S-69 | MusicRadar: eight producers on breaking out of the loop (Danny Byrd, Eats Everything, Lawrence Hart: copy the loop out into a block, then bring parts in and out); and thirteen artists on Ableton Live (Kayla Painter on blank scenes with the stop buttons taken out and a locked tempo; Blond:ish on scenes) Note: Read on 2026-12-25. | <https://www.musicradar.com/music-tech/8-pro-producers-show-how-to-break-out-of-the-loop-and-turn-basic-ideas-into-finished-tracks> |
| S-70 | Boss's interviews with loop-station performers: ARIatHOME (the whole song made on the looper, 32-bar loops built by adding for an hour, hands not a screen in the sun) and Martin Benati (the first loop is already the music; transitions sung between recordings) Note: Read on 2026-12-25. Published by the maker of their loop station. | <https://articles.boss.info/over-and-over-ariathome-and-the-rc-505mkii-loop-station/> |
| S-71 | Loopers who play songs: Johnny A in Guitar Player (a loop for the theme and a loop for the verse, switched between); Premier Guitar's three ways to loop a verse and a chorus; accounts of Ed Sheeran's rig and how he mutes for a verse Note: The first two were read on 2026-12-25. The accounts of Ed Sheeran were seen in search results, and disagree about his rig. | <https://guitarplayer.com/guitarists/johnny-a-demonstrates-his-live-looping-rig> |
| S-72 | Improvisers on stage: Rachel K Collier in Melodics (eight empty channels, a whole track from scratch, big breakdowns); Beardyman in DJ TechTools (Ableton is built for build-ups and drops, but not from nothing; loops of several lengths that stay in time); Marc Rebillet in Revue; Caribou in Tape Op (what happens if we mute this) Note: The first three were read on 2026-12-25. Caribou's line and Rachel K Collier's on scenes (Shure) were seen in search results. | <https://melodics.com/blog/rachel-k-colliers-secret-sauce-to-her-live-performances> |
