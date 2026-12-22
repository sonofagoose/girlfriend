# The face, after two refusals

Written by Claude on 2026-12-22, revision 14, for whoever designs the face next. The owner has seen two layouts of the right-hand section (the 105 x 50 mm beside the front row) and refused both. Everything here is evidence and leads, not design. The question is Q-23.

## What was refused, and why

1. **Four hold keys and an Undo key** (D-072, `drawings/face.png`). Undo sat alone in a corner with empty room under it. The keys were fitted into an old layout one by one, not worked out from two hands. No shift was considered (R-32).
2. **A Shift bar under the right thumb** (D-075, `two-hands.png`, `face-shift-bar.png`). Holding it turned the chord types into Sound, Key, Tempo, Volume and four snapshots. The owner's answer: those four do not need buttons, and a shift does not deserve that much room (R-33). A shift as such was not refused; its size was.

What both share is the mistake to avoid: they started from a list of functions and gave each one a control. The owner asks for the face to start from the hands and the whole experience, and for each function to prove it needs a control at all.

On these parts of the second layout the owner said nothing either way: chord types in two rows of four (D-076), closed pies with one slice a bar (D-077), undo as a turn back on the loop's own knob (D-078).

## Every job, and whether it has a home

How often each comes up is Claude's estimate from the performance the owner described; nobody has counted.

| Job | How often | Home today |
|---|---|---|
| Play notes, chords, drums | always | the keys |
| Chord type for one-key chords | all through a chord part | the eight chord types (D-023) |
| Voicing up or down | several times a part | none since the roller went |
| Morph, with a microphone in the other hand | all through a vocal | the wheel, one hand |
| Mute and bring back a loop | every section | click its knob (D-016) |
| Level of a loop | often | turn its knob (D-016) |
| Filter on a loop | often | push and turn its knob (D-016) |
| Keep what was just played | once a part | click an empty knob (D-064) |
| Undo, and other takes | while building | none; D-078 clashes with the filter |
| Find the sound for the next part | before each part | none |
| Change the sound of a loop already caught | sometimes | hold its knob, turn the wheel (D-017): both hands |
| Move between sections, such as verse and chorus | every section | none; moments or snapshots are Claude's idea |
| Key | once or twice a song | none |
| Tempo: a dial, taps, or MIDI clock (R-08) | once a song | none since Master went |
| Start and stop | at the ends | none |
| Output volume | once a room | none; the side wheel was cut (D-018, owner) |
| Swing, bars, input gains, click, lights | rarely | none; D-019 had them under Master |
| Split the keys, or play a loop across them | sometimes | hold a knob, touch a key (D-017, D-066) |

## Two hands

- The left hand plays both rows by itself: thumb and little finger in front, long fingers behind (D-002, owner). Anything that needs it stops the music.
- The right hand works the open area, the knobs, or the right end of the back row. When it plays lead there, its palm hangs over the open area.
- Often there is only one hand: the other holds a microphone or has just left a guitar.
- It is played in a lap, in a hammock, and standing with a guitar on (R-07), so the front edge and the body get leaned on.
- With a thumb holding one control while fingers turn another, errors rose from 3.9% to 17.3% in a trackball study (MacKenzie, Sellen and Buxton 1991, in `../2026-12-17-wheel-and-screen/human.md`).

`real-size-print.pdf` prints the second layout at real size on US Letter at 100%. Nobody has put a hand on it. The keys, knobs and wheel in it are still the design; only the Shift bar and its labels are refused.

## Leads, none shown to the owner

These are Claude's, unargued. Each is there to be broken.

- **An empty knob has no level to turn.** So turning an empty knob could flip through sounds while the other hand plays, and clicking it catches the pass there. Finding a sound, naming its slot and keeping the part become one knob and one hand, and Sound needs no button. The knob would have to show plainly that it is empty (D-077's thin circle).
- **Some jobs may need no control.** The first loop kept can set the tempo by its length, with taps and MIDI clock still there (R-08). The key can be heard from what is played and corrected on the circle. Output volume is set once a room.
- **A shift can cost no room** if it is a control that already exists: two chord types pressed together, the wheel's press (taken by Energy today), a touch-sensitive part of the body, or the footswitch (D-048). Each has a way to be pressed by accident.
- **Voicing** could be a held chord type and the wheel: the grammar the owner agreed to (D-071), no new control.
- **Before the first loop exists** the wheel has nothing to morph. Setting up could live there, at the price of a control that changes meaning by itself, which `[interaction]` rules out today.

## Files

`draw-face.py` draws the two pictures and the print (cairosvg and the Inter font). It is a sketch and does not read the spec. `screen-picture.png` is the screen's picture, cut from the revision 13 face.
