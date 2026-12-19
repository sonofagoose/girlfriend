# Audit, part 5: cost

First the costed parts list, built from the spec. Then production cost cut as far as it will go while the instrument still feels and looks high-quality and classy, and a little groovy, a little rock-n-roll and a little psychedelic (R-21, R-22). Done on 2026-12-19 against `spec/instrument.toml` at revision 8.

The parts list is `parts.md`, rendered from `parts.toml` by `tools/parts.py`: 86 lines, each with its number, its price at 1,000 and at 10,000 instruments, and where the price comes from. Read this page beside it.

**Nothing here is a quote.** 29 lines rest on a price read from a page; 57 are Claude's estimates, each saying what it rests on. The sums are Claude's sums. The reading is in `agents/keybed-and-making.md`, `agents/ui-parts.md`, `agents/electronics-core.md` and `agents/body-and-finish.md`. All prices are US dollars.

## The numbers

| | As proposed | Lean, the level key kept | Lean, the key from keyboard switches |
|---|---|---|---|
| Parts, at 1,000 | 208.70 | 190.07 | 178.65 |
| Parts, at 10,000 | 140.11 | 129.91 | 126.86 |
| Each instrument landed in the United States, at 1,000 | 290.75 | 266.68 | 251.93 |
| The same, at 10,000 | 193.38 | 180.20 | 176.26 |
| Paid once: tools, fixtures, board design, testing | 195,000 to 415,000 | 143,800 to 314,000 | 80,800 to 184,000 |
| Each instrument with its share of that, in a run of 1,000 | 486 to 706 | 410 to 581 | 333 to 436 |
| The same, in a run of 10,000 | 215 to 237 | 195 to 212 | 184 to 195 |

"As proposed" is the spec with every proposed decision in it, and the audit's answers where the spec is open (processor, power, sockets). The two lean builds are below.

For scale: the Orchid sells at 649 dollars, HiChord at 249 to 330, Chordcat at 249, the MPC Live III at 1,699 (part 4). Makers who sell direct often price at about two and a half times the landed cost, which would put these builds at 630 to 730 dollars from a run of 1,000 and 440 to 480 from 10,000. That multiple is a rule of thumb, not a finding.

## What the numbers say

1. **In a run of 1,000, what is paid once costs as much as the parts.** As proposed it is 195 to 415 dollars an instrument, and two thirds of it is tools for the keys. This is where "ridiculously" is possible. In a run of 10,000 it is 21 to 44 dollars and stops mattering.
2. **The parts themselves will not fall far.** Every cut the audit could find that leaves the feel alone takes the parts from 209 to about 180 dollars at 1,000, and from 140 to about 127 at 10,000. The instrument is a computer, a battery, a sound interface, 32 keys and a metal body; those have a floor.
3. **Duty is the second largest line** after the processor group: 50 to 58 dollars an instrument at 1,000 if it is built in China and sold in the United States, at the 25.4 percent read on 2026-12-19. Built in Vietnam it was about 18 percent, in Mexico 10 to 15, and into Europe about 10. Where it is built moves the cost more than any part does, and changes nothing the player meets. It is also the least stable figure here.
4. **The lights are nearly free.** All 252 of them cost about 3 dollars; their three driver chips cost more than they do. Cutting lights saves nothing.
5. **The discs and latches (D-044, D-045) are the worst value in the instrument**: 19.84 dollars at 1,000, 10.11 at 10,000, and 45,000 to 90,000 dollars of tools, for a feel nobody has tried without them.

## Where the money is

The largest lines as proposed, an instrument, at 1,000 and at 10,000:

| Line | At 1,000 | At 10,000 |
|---|---|---|
| Processor, memory, storage and power chip | 24.54 | 20.30 |
| The discs and latches under the keys (D-044, D-045) | 19.84 | 10.11 |
| Battery pack, two cells | 15.00 | 11.00 |
| Sockets | 11.60 | 9.62 |
| Screen, bright, bonded | 11.91 | 8.95 |
| The wheel with its motor (D-035) | 11.61 | 7.40 |
| The rest of the keys | 31.31 | 14.69 |
| Duty | 58.28 | 39.07 |

## The cuts

### 1. Cuts that cost the player nothing [D-055]

| Cut | Saves at 1,000 | Saves at 10,000 | Why it is free |
|---|---|---|---|
| Plain lights on fast drivers, not lights with a chip in each | 3.45 | 2.30 | Better, not worse: 29,000 dimming cycles a second against 1,000 to 4,000, so no bands on phone video, as D-012 asks; and nothing drawn while dark. |
| Two plain magnetic sensors a knob, not an angle chip | 5.44 | 3.44 | The same endless, contactless turn (D-015). It costs a calibration step on the line. |
| A microphone preamp built from two quiet transistors and an op-amp, not a preamp chip | 4.00 | 3.30 | The same noise class on paper. It costs design care; a poor layout would be heard. |
| The processor on the main board, not on a bought module | 18 to 43 | 18 to 43 | Already in every build here. A module also cannot sleep and wake in a second. |
| A battery pack from a maker that already holds the shipping reports | 11,000 to 17,000 once | | Already in every build here. |
| Small tactile switches under the chord keys | | | The only kind that fits their 12 mm pitch; already in every build. |
| Where it is built | up to about 35 | up to about 23 | Duty at 10 percent in place of 25.4 (Claude's sums). Not in any build: a business choice for the owner. |

### 2. Cuts that take something: each is a proposal with its trade-off

| Cut | Saves at 1,000 | Saves at 10,000 | Saves once | What it takes |
|---|---|---|---|---|
| **A magnet's drag in place of the discs and latches** [D-050] | 15.04 | 7.55 | 42,000 to 85,000 | No spun mass. The key resists speed, weakly, and has no throw. One feel for every key, drums included. Two hard problems go (HP-6, HP-7). |
| **The key from keyboard switches** [D-051], on top of that | 11.42 | 3.05 | 63,000 to 130,000 | The flexure's silence, the click two thirds down, half a millimetre of travel. A sliding stem and a stabiliser that can rattle. In return: proven sensing, 100 million presses, and a third hard problem gone (HP-1). |
| **A tapper under the wheel, not a motor** [D-052] | 6.05 | 4.30 | | Ticks, but no notch, no stop, no push back. It fits the 14 mm body; the motor does not. HP-5 goes. |
| **The screen's glass not bonded to the panel** | 2.00 | 1.50 | | More reflection in sun. The 1,000-nit panel stays. |

Both lean builds take the first, third and fourth. "The key from keyboard switches" takes the second as well.

### 3. Where the audit spends instead [D-054, D-053, D-048]

| Spend | Adds at 1,000 | Adds at 10,000 | Why |
|---|---|---|---|
| **A body of metal and glass**: an extruded aluminium tray, the circuit board as the face under smoked cast acrylic, two end cheeks | 14.85 | 10.20 | See below. It also saves 9,000 to 16,000 dollars of moulds at 1,000. |
| Black mask and gold artwork on the boards | 2.50 | 2.00 | The board is what is seen. |
| 48 volts for a condenser microphone | 3.00 | 2.00 | Rivals at this level have it (part 4). |
| A footswitch socket | 1.80 | 1.50 | Part 3: the guitar has no foot. |

### 4. Cuts not taken, and what they would save

Each would be felt or seen, so each is left for the owner to call.

| Cut | Saves at 1,000 | Saves at 10,000 | What it takes |
|---|---|---|---|
| A moulded plastic body at 10,000 | | about 12 | The Orchid's own weak point: one review calls its build "somewhat cheap and plasticky, given the price tag". |
| Plain sockets in place of Neutrik and metal ones | 7.90 | 6.88 | Plugs feel loose and wear sooner. The back panel is where a touring player judges a box. |
| A standard screen panel, 350 nits | 6.10 | 4.30 | The circle and the staff fade outdoors. The hammock is outdoors. |
| One battery cell | 5.00 | 3.50 | About 4.5 hours in place of 8 to 9 (Claude's sums). |
| No 48 volts | 3.00 | 2.00 | No condenser microphones. |
| A cheaper sound converter | 0.54 | 0.50 | Not worth it. |

## High-quality and classy (R-21)

One rule comes out of the reading: **spend where the hand and the eye go, and nowhere else.** Reviewers judge a small instrument by three things: what the keys feel like, what the body is made of, and whether the controls wobble. The Orchid is faulted on all three by one reviewer or another, at 649 dollars and 1.8 kg (`agents/body-and-finish.md`).

- **The keys' feel** is the first thing a player meets. It is why the cuts above leave the key itself alone and take only what sits under it. Nothing about feel should be decided on paper again: three keys on a bench cost almost nothing (HP-2).
- **The body** is the one place the audit adds cost. The cross-section is the same from end to end, which is exactly what aluminium extrusion makes: one die, a few thousand dollars, gives the floor, the front lip, the step and the hood in one cold, anodised piece with a sharp front edge. Moulded plastic needs 12,000 to 50,000 dollars of tools to give less.
- **The face is the circuit board.** The instrument already needs a board the size of its face under the keys. Left bare, a board reads as a toy; under 4 mm of smoked cast acrylic it reads as a jewel. That is the Rotation Station's half of R-16, on the Orchid's slab.
- **The knobs** are turned, knurled aluminium on bushings: 80 cents each, kept in every build.
- **Weight**: about 0.8 kg of shell, perhaps 1.3 to 1.6 kg in all (Claude's estimate). Reviewers reward weight, but this lives in a lap and a hammock. No ballast.

## A little groovy, a little rock-n-roll, a little psychedelic (R-22)

Nothing in the spec had been checked against R-22. As drawn, the instrument is black with coloured lights: classy, and none of the three. Six touches, each cheap, each a part of D-054 the owner can take or leave. The reading and the risks are in `agents/body-and-finish.md`.

| Touch | Which word it answers | Cost an instrument | What could go wrong |
|---|---|---|---|
| **End cheeks of fluorescent cast acrylic**, one colour. The cut edges glow with no light of their own and blaze under stage ultraviolet. | Psychedelic | 1.50 the pair | Too loud reads as a toy. Two cheeks, one colour, everything else black and gold. |
| **Gold op-art in the board**: rings round the wheel, a sunburst behind the knobs, drawn in the board's own gold under the smoked face. | Psychedelic, groovy | About 0.72 a board (Claude's sums) | Smoke turns gold toward brown; two tints to try. No copper art over the key coils. |
| **Pale sharps on dark naturals**, the Vox Continental's reversed keyboard. | Rock-n-roll | Nothing | It changes D-012's look: the sharps would glow whole instead of showing a line. A change to the keys, so the owner's call on its own. |
| **A red jewel lens** closing the line of bar lights, lit while anything is being captured. | Rock-n-roll | 1.00 | It can look stuck on. Seat it flush, as the line's full stop. |
| **A strip of amplifier covering** set into the hood's back, the name stamped in gold foil. | Rock-n-roll, classy | 2.60 | It peels at exposed edges. One flat rectangle in a 0.5 mm pocket. |
| **One deep anodised colour for the tray** in place of black, if the owner wants more. | Groovy | Nothing | Reds and oranges fade in sun and vary by batch. Black is the safe default. |

## What a first run must raise

Claude's sums from the table at the top, for 1,000 instruments: the landed cost of all of them plus what is paid once.

| Build | To make 1,000 |
|---|---|
| As proposed | 486,000 to 706,000 dollars |
| Lean, the level key kept | 410,000 to 581,000 |
| Lean, the key from keyboard switches | 333,000 to 436,000 |

Not in these sums: the firmware and the work on Sonido, the look's design work, the free plugin, marketing, returns, fees and tax.

## What to get quoted first

In the order the answers would move the sums.

1. **Tools for the keys.** The widest range here: 30,000 to 265,000 dollars across the three builds.
2. **The extrusion.** A profile 160 mm wide needs a large press, and the machining time is a guess that could double.
3. **The processor and memory.** No price for the processor could be read. Memory about doubled in 2026.
4. **Duty**, by country of build, from a customs broker.
5. **The wheel's motor**, if D-035 stays: the least sure price in the list.
6. **Minutes to build and test one.**

## What could not be read or priced

- No maker's price at volume for any moulded, stamped or sprung part of the keys. Every such line is an estimate.
- Distributor pages showed only their lowest price to the page reader, with no price ladder. The 10,000 prices built on them are estimates.
- No price at all for the RK3566, the charger chip, plain sockets, cover glass, coatings, bonding, magnets, bearings or the tapper.
- No real quote for a body this size in any material.
- Negative's Rotation Station: no page was found, so its look here rests on earlier sessions' description, not a source.
- Exchange rates were assumed, not read.
