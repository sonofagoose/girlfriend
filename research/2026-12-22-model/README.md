# The 3D model and full spec, 2026-12-22

The owner asked for a 3D model and a full product spec, once the parts, the design and the way it is played were worked out (R-34). This is the design worked out, drawn whole, priced and tested on paper. It is what D-079 to D-092 describe. When it was drawn none of that was canon: all fourteen were proposals the owner had not yet seen.

It is also the answer proposed to the open problem of the face (Q-23).

## Since 2026-12-25

The owner has decided three things since (R-40, R-41): a section is a copy with parts taken away (D-095), Session View is folded onto the eight knobs and the eight (D-093), and the crest's strip is 80 lights in one even row that forms any metre (D-094). The model follows them:

- The light mask has 80 windows along the crest, 3 mm apart, and the light board a white light and a red one behind each.
- Its pages on controls, spec and cost say the same. The parts list counts the lights: about 38 cents more an instrument at 1,000 (Claude's estimate).
- The strength test that leans on the hood was run again, since the light board changed: the same answer. The exact check for overlaps passes again.
- `how-it-plays.png` is as drawn on 2026-12-22. Two of its lines no longer hold: new chords taking a knob for each section, and the first loop setting the key and the tempo (refused in R-38). For sessions and the strip see `../2026-12-24-sessions-and-metres/session-and-metres.png`.

Everything else here is still a proposal: D-079 to D-084 and D-086 to D-092.

## What is here

| File | What it is |
|---|---|
| `how-it-plays.png` | The idea on one page: both hands on the face, and where sound, key, tempo, volume and loops live. Start here. |
| `from-above.png`, `outside.png`, `pulled-apart.png` | Rough renders of the 3D model. In `from-above.png` the smoked face is hidden, to show the lights, the gold and the screen; in `outside.png` it is on, and hides them. |
| `parts.md`, `parts.toml` | The parts list, 80 lines at 1,000 and at 10,000, beside the leanest build of the audit. Change `parts.toml` and run `python3 tools/parts.py`. |
| `instrument.step.gz` | The whole model in STEP, which any CAD program reads. Unzip it first. |
| `source/` | The model as text: `main.asm.txt` puts it together, each `.part.txt` is one part with its sizes and the reasons for them, each `.test.txt` a strength test's set-up, each `.tab.txt` a page of the model. The solved meshes are left out: they are large and the tool makes them again. |
| `picture/` | The scripts behind `how-it-plays.png`: `node page.js`, with Node, Playwright, and Python with `shapely`. |

The model was made with 3D Builds in Claude, the tool the owner named. The live one can be played, opened tray by tray and built step by step on screen. It is private to the owner: ask them for the link.

## The idea

You play the outside of the chord; it plays the inside. One left hand gives the root on the front row and the top note on the back row, and the instrument fills the notes between. That gives the second row a reason to exist, does away with the voicing roller, and frees the right hand: thumb on the wheel, fingers on the eight. Everything else the face was missing went into those and the eight knobs, with no key, bar or roller added.

| Job | Where it went | Decision |
|---|---|---|
| Voicing | The back row picks the top note | D-079 |
| Keeping a loop | A click keeps the last full round at the length chosen, shown in red on the strip first | D-093 (the owner's), D-081 |
| Undo and takes | Hold a knob: the eight are its eight clips, and a second press on the bright one takes the last layer off | D-093 (the owner's) |
| The sound for the next part | Turn any empty knob | D-082 |
| Key | One finger across Maj and Min, and roll the wheel | D-083 |
| Tempo and metre | One finger across Sus and Dim: tap, or roll; push the wheel in and roll for the metre | D-083, D-094 (the owner's) |
| Volume | Push the wheel in and turn | D-084 |
| Stop and start | Push the wheel and let go | D-084 |
| Sections | Hold the wheel in: the eight are eight sections. A section is a copy with parts taken away | D-093, D-095 (the owner's) |

Least sure of these: a hand leaning on the wheel could stop the band.

## The hardware

| | |
|---|---|
| Size | 262 × 156.5 × 47.8 mm with ends and feet; 71% of the Orchid's footprint |
| Weight | about 1.24 kg without the flat cables |
| Body | one aluminium extrusion, 252 mm; three trays slide in from the right; two 5 mm ends; eight screws |
| Keys | 40 low-profile magnetic switches in two black steel plates that float in silicone; a wire under each white key keeps it level |
| Controls | eight solid brass knobs, a 40 mm clear wheel that turns and presses, the eight |
| Lights | 304 places: 192 in the rings, the wheel and the eight, 32 in the keys, and 80 along the crest, each of those white and red |
| Boards | four, and no wire from any board to a socket |
| Battery | two flat cells, about 25 Wh, in a steel tin that slides out at the left; about 6.5 hours (Claude's sums) |
| Parts | about 178 dollars at 1,000 and 125 at 10,000 (Claude's estimates; no quote) |
| Landed in the United States | about 251 and 173 with scrap, assembly, box, freight and duty (Claude's estimates) |

343 bodies. No two overlap, by exact shape. Every key, knob and the wheel was moved through its travel, one at a time, and touched nothing.

## Strength, on the computer

The pass mark was chosen before the first run: every part must take at least twice its load. These are estimates by calculation, not tests of anything real.

| Test | Load | It takes | Moves |
|---|---|---|---|
| Hit hard | 200 N, the heel of a hand on three keys of the back row | 2.0 times the load | 0.18 mm |
| Hit the eight | 200 N, a palm | 7.1 times | 0.05 mm |
| Cable yank | 150 N at 30 degrees on the microphone's plug | 2.5 times | 0.08 mm |
| Lean on the hood | a thumb at 100 N on the screen, 50 N between two knobs | 2.6 times | 0.45 mm |

Not tested: a drop, wear, heat, spilt drinks, or years of playing.

## What Claude's own safety check found

It is a check by the one who drew it, not an independent one, and it can miss things. Someone qualified should check the design before anything is built. None of these is fixed yet.

1. **The ends.** They are acrylic, which burns (S-59) and breaks into sharp pieces. They stand 1 to 1.5 mm proud of the metal, so they land first in a drop, and the battery's plug sits 1.2 mm from the left one. Smallest fix: fold the tin's tray up into a steel wall between the plug and the end. A tougher plastic with the same glow would be better; none was found in stock (S-55).
2. **Heat in the sun.** Black metal in full sun and still air reaches about 60 °C on a 25 °C day and about 70 on a 35 °C one (Claude's sums). That is hot to hold, and at the cells' limit: charge them to 45, use them to 60 (S-58). Smallest fix: stop charging at 45, sleep at 60, and say so on the screen. A paler anodise helps too.
3. **The battery's lead** lies in an open notch under the left end, so refitting that end could pinch it. Smallest fix: a closed hole set in from the end, or a foam plug.

Also worth a line each: headphones can play louder than is safe; the knobs and the wheel hold small strong magnets; and whole-face flashes should stay under three a second.

## What to distrust

- **The switch.** No maker's drawing of the low-profile magnetic key switch was found. The model uses its plain sister's drawing (S-60). Its travel and height decide the whole stack.
- **Heights from memory:** the sockets, the USB socket, the speakers, the cells, the tapper.
- **Prices.** Most are Claude's estimates.
- **The key.** Whether a 50 mm cap on one stem and a wire neither rattles nor rocks (HP-1) is for a bench, not a model: three keys first.
- **The fluorescent sheet** is sold for indoor use. One maker lists its orange in 3 mm as standard; others list fluorescent sheet in 5, without naming the colour (S-55).
- **The electronics.** The boards are outlines with their sockets on. There is no schematic, and the hours and the heat are sums.
- **Not modelled:** the four flat cables, the small parts on the boards, solder, glue and grease.

## Tried in the model's playable scene

It is a simulation, not hands. A loop kept from 0.3 beats early to 1.2 beats late played back every chord. 120 clicks were read with none wrong. The notes it filled in agreed with the rule in D-079 over 7,200 chords.
