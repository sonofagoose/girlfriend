# Sessions and metres, 2026-12-24

The owner's words (R-38):

> No need for it's own mic. The whole "stop playing a part and it carries on" is bullshit. No surprises, no AI, look at how Ableton handles session view - remember how pie timers are built in to the knob rings? Remember the 64 beat light strip across the top? Is that all really the best way to manage this? B what if somebody wanted a different time signature then 4/4? Explore the possibility space and research other hardware in this realm and how it compares to our specs and let's truly ensure we are pioneering the playability and songwriting and music-theory teaching and production and performance of all hardware like this in the truly ultimate and fun design... And let's remain extremely profitable.

Claude did this reading itself on 2026-12-24, with no agents: makers' manuals and pages, no videos. It builds on the audit's two market reports (`../2026-12-19-audit/agents/`), which are not repeated here.

Marks: **[page]** read on a fetched page or manual; **[search]** seen only in a search result; **[audit]** from the audit's reports, with their own marks; **[mine]** Claude's reading or sums. Prices in US dollars.

See `session-and-metres.png` for the two proposals this led to (D-093, D-094). Neither was decided when this was written. **On 2026-12-25 the owner said yes to both** (R-41), after D-093 had been amended from what artists say (`../2026-12-25-artists-from-loop-to-song.md`). The picture is as drawn on 2026-12-24.

## 1. What the owner ruled out

| Out | What goes with it |
|---|---|
| A microphone of its own | The hummed tune, hearing the room, following a drummer by ear. |
| A part that carries on when the hands stop | Q-25 is answered: a part passes to the instrument only by an act of the hand. |
| Surprises, and AI | Anything that guesses what was meant: a phrase's length found by listening (D-046), a key or tempo heard from the first loop (D-083), a border that follows the hands, a band that answers back, chords heard from a guitar. |

What may stay, because it follows a fixed rule and does only what is asked: naming the chord that is held, filling a chord by a written rule (D-079), a bass that follows the root (R-12), loops that move with new chords (D-062).

## 2. How Ableton does it

Read in the manuals of Live 12, Push 3 and Move (S-61, S-62, S-63).

| Job | How | Mark |
|---|---|---|
| Show a loop | A pie chart for each track: "The number to the right of the circle is the loop length in beats, and the number at the left represents how many times the loop has been played since its launch." | [page] Live |
| Start and stop | A clip starts on the next step of a global quantisation, one bar by default. One clip a track plays at a time. On Push a clip that is waiting pulses. | [page] Live, Push |
| Record | Session Record makes a clip in every armed track of the chosen scene; a second press goes "from recording immediately into loop playback". | [page] Live |
| Record a set length | Fixed Length: "an empty clip of the selected length will be created". With Phrase Sync, recording starts "from the position in the clip that corresponds to that position within a phrase of that length". | [page] Push |
| Keep the last bars | "Enabling Fixed Length while recording will switch recording off and loop the last few bars of the clip, depending on the Fixed Length setting." | [page] Push |
| Keep after playing | Capture MIDI: "Live analyzes the MIDI input to identify a musical phrase ... and then sets the clip's boundaries around the phrase." It "will also detect and set the song tempo in the 80-160 BPM range". The manual advises ending "on the first beat ... of the next bar" to help it. | [page] Live |
| The same, on Move | "it is assumed that the first played note aligns with the start of the clip, and that all notes are meant to be included in the loop." With the clock stopped it makes "three BPM estimates" and the wheel chooses. | [page] Move |
| Make a section | Capture and Insert Scene "places copies of the clips that are currently running in the new scene and launches the new scene immediately with no audible interruption". On Push this is Duplicate. New does the same and leaves an empty slot in the chosen track. | [page] Live, Push |
| Lengthen a loop | Double Loop "doubles the material with the loop, as well as the length of the loop". On Move, a loop's length is shown a line a bar, up to 16 bars. | [page] Push, Move |
| Time signature | Each scene can carry a tempo and a time signature, "a numerator between 1 and 99 and a denominator with a beat value of 1, 2, 4, 8 or 16". On Push: hold the Metronome button and turn two encoders. On Move: in a settings menu, for the whole Set, since version 2.1. | [page] Live, Push; [search] Move |
| A loop when the metre changes | "if your Set is currently in 5/4 and you create a new one-bar clip, it will be five beats long. If you subsequently change the Set's time signature to 3/4, the original clip will still be five beats long". | [search] Move's release notes |

Two things stand out. Ableton already has a keep that does not guess: the last bars, at a length chosen beforehand. And its own Capture, the famous one, guesses both the phrase and the tempo.

## 3. How other hardware does it

| Instrument | Makes a loop | Shows a loop | Sections | Time signature |
|---|---|---|---|---|
| Boss RC-505mkII | Press to record, press to play; a track's MEASURE sets its bars, LOOP SYNC lines tracks up [page, S-06] | A ring round each track's button: "the track's status, loop position and playback level" [page] | 99 memories | Set for each memory, before recording; "it cannot be changed afterward" [search] |
| Singular Sound Aeros | By foot. In quantised mode it needs a tempo and a time signature first; in freeform the first track sets the length and the rest are whole multiples [page] | "Parallel tracks are represented by clocks and waveforms", with a line for each beat and bar [page] | Six song parts of six tracks; a locked track "will continue to play even when a song part is changed" [page] | In the song's settings: "how many beats in a measure" [page] |
| Akai MPC Live III | Record into a clip or a sequence [audit] | On its touch screen | A clip matrix, 8 by 8 [audit] | For each sequence and each clip, since MPC 3.9 [page] |
| Synthstrom Deluge | Loop audio or notes into clip rows [audit] | On its pads | Song rows | None of its own: owners set each clip's length by hand [search] |
| Novation Circuit Tracks | Patterns of 16 or 32 steps | Step pads | Scenes that chain | By a pattern's length [search] |
| Elektron Digitakt II | Patterns, with a length and a scale for each track | Step keys | Patterns and a song mode | By a track's length and scale [search] |
| Teenage Engineering EP-133 | Patterns in scenes | Step keys and a display | Scenes | Its guide has a section for it [page, heading only]; a forum says for each scene [search] |
| Telepathic Instruments Orchid | One loop of up to 16 bars, layered, with undo [audit] | A ring on its small screen [audit] | "Single section only" [audit] | In a metronome submenu [earlier report, manual read] |

Not found: the OP-XY's handling of time signatures.

**What nobody has.** Bars and beats that can be read at a glance in any metre. Each of these sets a number in a menu or a field, and the loop stations make the player choose before recording.

## 4. Against this design

"This design" is the instrument as modelled (D-086 to D-092) with the two proposals below. Its figures are Claude's sums and estimates; the others are from the pages named in the audit unless marked.

| | This design | Push 3 standalone | Move | MPC Live III | Deluge | OP-XY | RC-505mkII | Orchid | Chordcat |
|---|---|---|---|---|---|---|---|---|---|
| Price | about 625 by rule of thumb | 1,799 | 549, marked down from 648 [search] | 1,699 | 1,699 | 2,299 | about 599 (unread) | 649 [page], sold out | 249 |
| Size, mm | 262 x 157 x 48 | 380 x 318 x 45 | 314 x 146 x 34 | 435 x 256 x 67 | 305 x 208 x 46 | small | 420 x 234 x 67 | 305 x 190 x 50 | 247 x 111 x 33 |
| Weight, kg | 1.24 | 3.95 | 0.97 | 3.9 | 1.5 | not read | 1.8 | 1.8 | 0.4 |
| Battery | about 6.5 h | 2 to 2.5 h | up to 4 h | up to 4 h | 6 h and more | 16 h | none | yes | AA, about 5 h |
| Tracks | 8 | many | 4 | 16 audio, 32 instrument | many | 8 and 8 | 5 | 1 loop | 8 |
| Played on | 32 moving keys in two rows, with pressure, and 8 chord keys | 64 pads with pressure | 32 pads | 16 pads | 128 pads | two octaves of button keys | a voice or an instrument | 12 keys | buttons |
| Microphone preamp, 48 V | yes | none stated | no | two | small socket | no | two | none | none |
| Guitar in | yes | yes | no | no true one | line | no | two | none | none |
| Clips and sections | 64 clips in 8 sections (D-093) | Live's scenes | clips, in a session mode | 8 by 8 matrix | rows | scenes and songs | memories | one section | 16 patterns |
| Time signature | any, formed in light (D-094) | a number, under a held button | a number, in a menu | a field | by clip length | not found | fixed before recording | a submenu | by steps |
| A loop's place, at a glance | a ring on its own knob | pads and a screen | a screen | a screen | pads | a screen | a ring on its track | a small screen | step lights |
| Keeps what was just played | one click, the bars shown in red, no guess | Capture guesses the phrase; Fixed Length keeps the last bars | Capture assumes the first note starts it | none found | none found | none found | none found | none found | none found |
| Harmony shown | circle of fifths, staff, lit keys | scales on pads | scales on pads | none | scales | names the key | none | chord name | lights chords that fit |

## 5. Where this design leads, and where it trails

**Leads, on paper:**

1. **Playing.** Moving keys in two rows that read pressure, with a bass under one finger. The pad boxes have no keys; the chord boxes have twelve keys or buttons.
2. **Teaching.** The circle of fifths, a staff and lit keys on the instrument itself. Nothing read here has all three; lit-key keyboards teach songs through a phone app.
3. **Keeping without a guess.** Nothing read keeps what was just played by a length the hand chose and shows the bars before the click.
4. **Time signatures.** Nothing read shows the metre in light.
5. **A whole band's inputs at this size.** A 48 volt microphone preamp and a guitar input on a battery in 262 mm. The MPC Live III has them at 435 mm and 3.9 kg.
6. **Sections with no grid.** Ableton's scenes on eight keys already on the face, where Push and the MPC give them a surface of their own.

**Trails:**

1. **Editing.** No step sequencer and no editing of single notes. Push, Move, the MPC, Elektron and the OP-XY all have them. The design's answer is to play it again; whether that is enough for production is the owner's call (R-29, R-37).
2. **Depth of sound.** Push runs all of Live. The MPC has a decade of sampler. This has Sonido and its editor.
3. **Tracks.** Eight, against many.
4. **No radio.** Move has Wi-Fi and a cloud.
5. **It does not exist.** Every rival is on sale and proven.

## 6. The possibility space

### Making a loop

| Way | Who | For | Against |
|---|---|---|---|
| Arm, then record | every looper | No guess | The take must be chosen before it is played; the owner plays round until it sits (R-23). |
| Keep the last bars, at a set length | Push's Fixed Length; D-093 | No guess, and the pass is chosen after it is heard | The length must be chosen, once. |
| Keep after playing, by listening | Ableton's Capture; D-046 | Nothing to set | It guesses. Out, by R-38. |
| Carry on when the hands stop | nobody found | No click at all | Refused, by R-38. |

### Showing a loop

A pie for each track is what Ableton, the RC-505mkII and the Aeros all arrived at, each its own way. A ring on the knob that mixes that track is this design's form of it, and it stays. Three things it should add: a blink while something waits for the bar line, as Push's clips pulse; the loop's length as a number on the screen while its knob is held, as Ableton prints beside its pie; and red only where a click will keep.

### Sections

| Way | For | Against |
|---|---|---|
| Each set of chords takes a knob (D-085) | Nothing to learn | Eight knobs fill. |
| Eight sections on the eight, by the owner's rule of holds (D-093) | 64 clips, no new control, Ableton's own way of building a song | The eight cannot choose chord kinds while the wheel is held in. |
| A grid of pads | Everything seen at once | A second surface and a bigger instrument. |

### The strip

| Way | 3/4 | 5/4, 7/8 | Cost | Look |
|---|---|---|---|---|
| 64 in fixed fours, as now (D-021) | three of each four | cannot | none | the owner's choice |
| 80 in an even row; a dark light is the bar line (D-094) | 16 bars of three | 8 bars at a time | about 40 cents (Claude's estimate) | the same in 4/4 |
| 96 in an even row | 16 bars | 16 bars of five | about 55 cents, lights 2.5 mm apart (Claude's estimate) | finer dots |
| 16, one a bar, the beat a pulse | any | any | less | turned down as option C of D-021 |

## 7. Profit

From `../2026-12-22-model/parts.md`: an instrument landed in the United States costs about 250 dollars from a run of 1,000 and 173 from 10,000, and 88,000 to 199,000 is paid once (Claude's estimates; no quote).

What is left of each sale after the instrument and its share of what is paid once, sold direct (Claude's sums):

| Price | From 1,000 | From 10,000 |
|---|---|---|
| 625 | 28 to 46% | 69 to 71% |
| 799 | 44 to 58% | 76 to 77% |
| 899 | 50 to 62% | 79 to 80% |

- **Volume matters more than any part.** At 1,000 the tools cost 88 to 199 dollars an instrument. At 10,000 they cost 9 to 20.
- **Sell direct.** Shops are said to take 30 to 40% (S-67, seen in search results, anecdotal). At 799 in a shop that leaves about 520, and little is left from a run of 1,000.
- **The price has room.** The Orchid, twelve keys and no inputs, is 649 and sold out (S-66). Move is 549. The MPC Live III and the Deluge are 1,699.
- **Duty is the largest lever** not yet pulled: about 50 dollars an instrument at 1,000 if built in China (the audit's part 5).
- **The owner's rulings keep it cheap.** No microphone of its own, and no AI, so no faster processor. The two proposals add about 40 cents.

Not counted: returns, support, payment fees, marketing, and the plugin that comes first (D-026).

## 8. Not read, and unsure

- The maker's support pages for the Orchid and Roland's support page returned nothing to a plain reader, and were left alone. The RC-505mkII's rule on time signatures is from a search result of Roland's own article.
- Prices for Move, Circuit Tracks and the Digitakt II are from search results and carry no date.
- Not read at all: the OP-XY's and the EP-133's guides beyond their headings, the Deluge's guidebook, the Force, the Looper X's display.
- Whether the Aeros lets each song part have its own time signature: its forum disagrees with itself.
