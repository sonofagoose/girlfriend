# How loops, sections and time signatures are handled elsewhere, 2026-12-24

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

What makers' manuals and pages say about making, showing and switching loops, and about time signatures. Read by Claude itself; pages, not videos. The market reports beside it (`2026-12-19-electronics-and-making/`) cover what each instrument costs, weighs and holds.

Marks: **[page]** read on a fetched page or manual; **[search]** seen only in a search result; **[audit]** from the market reports, with their own marks.

## 1. How Ableton does it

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

## 2. How other hardware does it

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

## 3. Not read, and unsure

- The maker's support pages for the Orchid and Roland's support page returned nothing to a plain reader, and were left alone. The RC-505mkII's rule on time signatures is from a search result of Roland's own article.
- Prices for Move, Circuit Tracks and the Digitakt II are from search results and carry no date.
- Not read at all: the OP-XY's and the EP-133's guides beyond their headings, the Deluge's guidebook, the Force, the Looper X's display.
- Whether the Aeros lets each song part have its own time signature: its forum disagrees with itself.
