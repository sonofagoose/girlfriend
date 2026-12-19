# Audit, part 1: the design

Audit of `spec/instrument.toml` at revision 8, done on 2026-12-19. This part asks of each decision: is it the best answer, and where is the design weak, over-built, inconsistent or under-specified? It then checks the hard problems and names the missing ones.

Views here are Claude's. Sums marked "(Claude's sums)" are Claude's own arithmetic. Facts about parts and other makers come from the seven research reports in `agents/`, which say what was read and what was not. Nothing here is canon: each finding that would change the design is a proposed decision in the spec, named in brackets.

## The short version

1. **The mixing row is the best thing in the design.** One knob a part, always the same: turn for level, click to mute on the bar, push and turn for filter (D-016). No instrument read does this for seven parts (part 4).
2. **Three things the owner asked for have no way to happen.** Nothing starts a ready-made beat (R-13). Nothing starts the automatic bass (R-12). Nothing loops the microphone or the line input: Capture takes "what both rows just played" (D-023). [D-047]
3. **Capture, the centre of the instrument, is one sentence.** How many bars it takes, where the loop starts and what happens when a part was played for five bars are not written down. [D-046, HP-8]
4. **The keys carry four untested inventions at once**: a level key on steel flexures (D-004), weight made from force (D-010), a spinning disc under each key (D-044) and a latch under each disc (D-045). The last two cost about 20 dollars an instrument at 1,000, need 45,000 to 90,000 dollars of tools, and exist to cure a fault (HP-2) nobody has felt yet. [D-050, D-051]
5. **The wheel's motor does not fit the body.** D-035's stack is 17 to 21 mm in a 14 mm body, as HP-5 itself says. [D-052]
6. **The hard problems are five, not three.** Capture that takes what you meant, and a bass that follows the chords and still grooves, are missing. [HP-8, HP-9]
7. **Nobody has drawn the hood in section.** The sockets, two battery cells, the screen and eight knobs all have to live in it. By Claude's sums it is tight. [Q-21]

## A. Each decision

"Holds" means: the best answer found, nothing to change. Decisions marked owner are the owner's; the audit only notes what follows from them.

| Decision | Status | Verdict |
|---|---|---|
| D-001 Two stacked keyboards | owner | Holds, and nobody else does it (part 4). The cost is the jump between rows for a tune (Q-05); the back row alone runs C4 to G5, 19 semitones, so most tunes stay on it. |
| D-002 One left hand across both rows | owner | Holds. |
| D-003 A hood like the Orchid's | owner | Holds. Under-specified: what the hood must hold has never been added up (section C). |
| D-004 Keys travel straight down | proposed | The boldest bet. Best for feel on paper: level, and nothing slides. Unproven (HP-1), and the dearest tools in the instrument: 90,000 to 175,000 dollars (Claude's estimate, `agents/keybed-and-making.md`). Arm length, hinge length and steel thickness are not in the spec, and the hinge's life depends on them: at 0.1 mm steel and a 3 mm hinge the stress is about 330 MPa, inside good spring steel's limit; at 2 mm it is 500 MPa, at the limit (Claude's sums). A cheaper way to the same job exists [D-051]. |
| D-005 Both rows identical | owner | Holds, and it halves the key tools. |
| D-006 Keys 50 mm long | owner | Holds. |
| D-007 Shorter travel, lower and narrower black keys | proposed | Holds on paper. Only a 1:1 mock-up settles it (Q-02). |
| D-008 White key pitch 21 mm | proposed | Holds: between the two reduced-size piano standards (S-32). |
| D-009 Back row 8 mm higher | proposed | Holds. It agrees with D-007: front-row black keys end 1.5 mm below the back row's whites (Claude's sums). |
| D-010 Feel from force, not mass | proposed | Reasonable and cheap. Unproven (HP-2). The spec then adds D-044 and D-045 before D-010 has been felt. Build this key first. |
| D-011 Coil sensing at 8,000 readings a second | proposed | Feasible, and the cheapest reading per key (3 to 10 cents). But the least proven at this speed: the ready chip with enough channels reads 4,000 a second and one distributor lists it as discontinued; its successor is not out. Magnets read by Hall sensors are how every 8,000-a-second gaming keyboard does it (`agents/key-feasibility.md`). Under-specified: which chip, or which circuit. |
| D-012 Lines of light on black keys | proposed | Holds as a look. In sun only a bright line survives: a full-white 1 mm line under 20 percent smoke reads at 10,000 lux, a dim single colour does not (`agents/key-feasibility.md`). So the "in the key: dim" state will vanish outdoors (section B). |
| D-013 Key lights wear their track's colour | proposed | Holds. |
| D-014 16 bars is the default loop | owner | Holds. |
| D-015 Eight squat endless knobs with light rings | proposed | Holds. The 120 ring lights cost about 1.50 dollars in all, so they are not where the money is (part 5). Knob height is not given. Touch that only names a knob is harmless, but it takes the staff off the screen every time a hand rests on a knob. |
| D-016 At rest: seven tracks and Master | proposed | The design's best part. One gap: nothing shows that a part's filter is closed. |
| D-017 Dynamic knobs, only while held | proposed | Holds as a rule. Two weak points: a hold that turns nothing counts as a click and mutes the part [D-049]; and the seven names (Tone, Shape, Attack, Release, Space, Echo, Drive) fit a synth, not a microphone, a guitar or a drum kit (section B). The names cannot be printed, since they change [D-056]. |
| D-018 Cut the side volume wheel | owner | Holds. |
| D-019 Knob 8 is Master | proposed | Holds, with one clash: one click stops the music, and four taps set the tempo, so the first tap of four is also a stop [D-049]. |
| D-020 No faders, no touchscreen | proposed | Holds. Rings show level as faders would, and they can be recalled. |
| D-021 Bar indicator on the hood crest | owner | Holds for 16 bars of four. What the 64 lights do for other loop lengths and other metres is open (Q-11). |
| D-022 The compass | superseded | Its best part, walking the key round a circle, lives on in D-034 and D-043. |
| D-023 The open area | proposed | Holds as a layout. Capture is under-specified [D-046]. The capture bar and the wheel sit where the right palm hovers when the right hand plays the back row's top notes: a risk of a brushed capture, for the mock-up. |
| D-024 Seven tracks and their colours | proposed | Holds. Pad is a guess (Q-12). Under-specified: on Mic and Line, is the track the live input or its loop? [D-047] |
| D-025 No menus on the device | proposed | Holds. It makes the laptop editor part of the product (Q-10). |
| D-026 A free plugin first | owner | Holds. It is also the cheapest test of D-046 and D-047. |
| D-027 A canonical spec | owner | Holds. |
| D-028, D-029, D-033, D-036, D-040 The staff and its rules | proposed | Hold. A live staff with the chord's name and numeral on the instrument itself was found nowhere else (part 4). |
| D-030, D-031, D-032, D-038 The screen and the circle | owner | Hold. No hardware read shows the circle of fifths at all (part 4). |
| D-034 Hold what you change; the wheel changes it | proposed | One rule for every deep control: good. Its own text names the cost: a thumb holding while fingers turn. Q-15 decides. |
| D-035 A wheel that feels like its job | proposed | Over-built for this body: it does not fit in 14 mm, the motor is the least sure price in the instrument, and it adds HP-5. A tapper gives the tick for a third of the cost and fits [D-052]. |
| D-037 The screen's glass under the light board | proposed | Holds. |
| D-039 Elevenths and thirteenths from the eight chord keys | proposed | Holds, and it is new: no instrument read reaches past ninths from one finger (part 4). |
| D-041, D-042, D-043 Colours, corners, the wheel's ring | proposed | Hold. They cost nothing. |
| D-044 Weight from a spinning disc | proposed | The sums are right: a 6 g disc of 9 mm radius turned half a turn in 4 mm feels like 150 g (Claude's sums, checked again). But no keybed spins a mass, the cam loses a third of the push, the key takes 50 ms to come back, and it comes before anyone has felt D-010 alone. Over-built until a mock-up says D-010 is not enough [D-050]. |
| D-045 Each key feels like the track it plays | proposed | Over-built. It exists because D-044's disc is too heavy for drums. Take the disc away and the latch has no job [D-050]. A latching solenoid small enough was not found; shape-memory wire takes about a second (`agents/key-feasibility.md`). |

## B. Where the design contradicts itself

1. **Capture and the inputs.** `open_area.capture` loops "what both rows just played". R-09 and R-10 want the voice and the guitar in the band, and the owner's performance loops a guitar. No control loops either. [D-047]
2. **R-12 and R-13 have no design.** The automatic bass and the ready-made beat are owner requirements with no control, no light and no decision. [D-047]
3. **"Not thrown off by magnets"** (`keys.sensing.why_not_magnets`). The key's own click is two magnets (D-010), each knob holds one (D-015), and a latch would add more (D-045). A coil reads any metal that moves near it, magnets included. The claim holds only for magnets that stay still.
4. **D-035 and the body.** The decision stands as if it could be built; HP-5 says the stack is taller than the body.
5. **The same seven names for every sound** (D-017) and tracks that are not synths. Attack and Release mean nothing for a looped guitar. Either the names change by kind of track, which breaks "the same names", or they are re-read: Attack and Release as the gate and the compressor on Mic and Line.
6. **Click and hold on one knob.** `click_rule` says a press is a click if the knob was not turned. Holding a track to look at its sound, or to take the wheel, and letting go, is then a click: the part mutes. [D-049]
7. **Start, stop and tap tempo** share one click on Master. [D-049]
8. **A click level but nowhere private to hear it.** Master's hold has a Click knob (D-019); headphones are undecided (`io`). Without them the audience hears the click. [D-053]
9. **"In the key: dim"** (`lights.states`) and lights that read in daylight (HP-3). Dim is what sun removes first.
10. **64 bar lights and a loop length that can change** (Bars, under Master) or a metre that is not four (R-13 says any time signature). Open as Q-11.
11. **"Rings show level and state"** (D-016), but a closed filter is a state and shows nowhere.
12. **Weight for chords, lightness for drums.** D-044 adds mass; D-045 then takes it away again key by key. Two mechanisms to undo each other is a sign the first one is wrong for an instrument whose keys are also the kit (R-17).

## C. What the spec does not say

- **Capture**: how many bars, from where, into which tracks, and what the lights show before the press. [D-046]
- **Mic and Line**: how they are looped, and whether the knob's click mutes the live input or the loop. [D-047]
- **What the keys play when it wakes**, and where chords in a key and the chord keys act. [D-059]
- **Switching on and off.** No power control, no wake time, nothing on what survives sleep or a flat battery. A processor that runs Sonido takes 3 to 8 seconds to start cold (`agents/electronics-core.md`). [D-057, Q-19]
- **The names of the knobs under a hold.** `hood-states.png` draws labels that change; printed labels cannot. [D-056]
- **The hood's contents.** By Claude's sums: sockets need about 140 mm of the back panel; two cells side by side need 43 x 70 mm; a full-size microphone socket is about 26 mm across and, from memory, about 35 mm deep, under a face that slopes down. It may all fit only one way round. No drawing shows it. [Q-21]
- **Sockets**: phantom power, an instrument input, headphones, a footswitch. [D-048, D-053]
- **Tempo and recorded sound.** Notes follow a new tempo. A looped voice does not, unless it is stretched. [Q-20]
- **Drums on the keys**: which key is which drum, and what the drum keys' lights show. Sonido was not seen to have a drum engine or to follow a MIDI clock (as earlier sessions read it; not re-checked).
- **The body's material and weight.** [D-054]
- **Arm and hinge sizes of the key** (D-004), which decide its life.
- **A time budget from key to sound.** About 4 to 5 ms looks reachable (Claude's sums, `agents/electronics-core.md`); no target is written.

## D. What is over-built

| What | Why it is too much | Cost of it, at 1,000 and 10,000 (Claude's estimates) |
|---|---|---|
| D-044 discs and D-045 latches | 64 more moving parts under 32 keys, two more hard problems, and the coil must read past them | 19.84 and 10.11 dollars an instrument; 45,000 to 90,000 dollars of tools |
| D-035's motor | Does not fit; the hardest part to buy | 9.25 and 6.00 dollars for motor, driver and gauges |
| Lights with a chip in each (the plain reading of D-012's source, S-09) | They dim at 1,000 to 4,000 cycles a second, which a phone camera sees, against D-012's own wish; they draw 50 to 95 mA while dark | about 3.50 and 2.30 dollars more than plain lights on fast drivers |
| An angle-sensor chip in each knob | Two plain magnetic sensors a knob do the same | 5.44 and 3.44 dollars |

What is **not** over-built, though it looks it: the 252 lights (about 3 dollars of lights in all, on fast drivers), the eight knobs' rings, the bright screen.

## E. The hard problems

| Problem | Does it hold up? |
|---|---|
| HP-1 The key's motion | Yes. Add to it: the whole stack (cap, 4 mm of travel, arms, carrier, board, floor) must fit in 14 mm. A whole magnetic-switch keyboard is 12.8 mm at its front edge (`agents/keybed-and-making.md`), so it can be done; nobody has drawn this one. |
| HP-2 The key's feel | Yes, and it is the cheapest to test: three keys on a bench. Nothing else about the keys should be decided before that. |
| HP-3 Lights you can read in daylight | Yes, partly answered on paper: a bright line under dark smoke passes the old rule for sunlight-readable displays; a dim colour does not. Add: light must cross a gap that closes by 4 mm without leaking into the next key. |
| HP-4 A speaker beside a live microphone | Yes, if there are speakers (Q-01). |
| HP-5 The wheel's motor | Yes. As drawn it also does not fit. Gone if D-052 is taken. |
| HP-6 A spinning weight under each key | Yes. Gone if D-050 or D-051 is taken. |
| HP-7 A latch under every key | Yes. Gone if D-050 or D-051 is taken. |

### Missing, and added to the spec

- **HP-8 Capture that takes what you meant.** No hardware read makes capture-after-playing the only way to record, for sound as well as notes (part 4). The instrument must guess the length and the start. A wrong guess costs the take.
- **HP-9 A bass that follows the chords and still grooves.** Following the root is solved (the Orchid does it). A line with feel that follows chords played freely, bar by bar, is not. The count of 2026-12-16 had it; the spec dropped it.

That makes five certain hard problems, and four more that depend on choices. The spec's count is corrected.

### Risks that are not hard problems, but need a test

From `agents/key-feasibility.md` and Claude's own reading. Each has a known answer; none has been tried here.

1. The keys' own noise in a looped microphone. Each overdub adds the clatter again.
2. Light power in sun: all 32 key lines at full white is about 10 W (Claude's estimate). The battery sums assume far less.
3. Matching 32 keys in production: each needs its own calibration, as gaming keyboards do.
4. One key's coil reading its neighbour, 12 mm away.
5. Sonido's worst case on the processor: seven parts with a reverb each takes 2.4 to 3.5 of four cores (Claude's sums from two figures in the engine's notes). A day with a 40-dollar board settles it.
6. Waking from sleep in about a second with sound, screen and USB all alive. Common on this processor family, not proven here.
7. A reach to the hood passes over keys that fire in their first millimetre when they play Drums.

## F. The two open threads

**Q-17** (does a beat get the keys to itself?) decides only what D-045's latch must be. If the discs go [D-050, D-051], no latch is needed either way and Q-17 stops costing anything. It still says something about how the keys are split, so it stays open.

**Q-07 and Q-06** (processor and power). Proposed: a Rockchip RK3566 with its power chip on the main board, 1 GB of memory, sleeping rather than switching off; a small second processor for keys, knobs and lights; two 21700 cells in the hood for about 8 to 9 hours (Claude's sums). [D-057, D-058] The reading is in `agents/electronics-core.md`. Two things gate it: Sonido measured on the chip, and the hood drawn in section.

## Proposals that follow from this part

D-046 what Capture takes · D-047 click an empty track to fill it · D-048 a footswitch socket · D-049 clicks, holds and taps told apart · D-050 weight from a magnet's drag · D-051 the key from keyboard switches · D-052 the wheel ticks · D-053 the back panel · D-054 a body of metal and glass · D-055 cheaper parts the player never meets · D-056 the screen names the knobs under a hold · D-057 the processor · D-058 the battery · D-059 what the keys play when it wakes.

New hard problems HP-8 and HP-9. New questions Q-18 to Q-21.
