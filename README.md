# The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live and plays over it. It runs Sonido. No name yet.

## What's here

| Path | What it is |
|---|---|
| `spec/instrument.toml` | The canonical design. The single source of truth: requirements in the owner's words, every dimension and control, the decision log, open questions, hard problems and sources. |
| `drawings/` | Drawings rendered from the spec. Never edited by hand. |
| `research/` | The research reports and reviews the design rests on, as the agents handed them back. Evidence, not design. |
| `tools/check.py` | Checks the spec: recomputes the derived values, checks that the screen's picture and its window clear the knobs' lights and that its glass is mounted where it can be, and fails on a bad status, a duplicate id or a reference to something that doesn't exist. It notes when a pass rests on something only proposed. |
| `tools/spec.js` | Loads the spec for the drawing scripts. |
| `tools/colours.py` | Measures the colours: the tracks' against the chords' and against each other, under normal sight and simulated colour blindness, and the screen's contrast. `check.py` runs it, and it fails if the numbers a decision states differ from what it measures. |

## How a change gets made

Nothing becomes canon until the owner approves it, and a picture never changes before the spec does.

1. Add a `[[decisions]]` entry with status `proposed`. Say what changes and why, how it plays for the person at the keys, what it does to production cost and to elegance, and what else was considered.
2. The owner decides. Only then does the change reach the design sections, as status `owner`.
3. Bump `revision`, run the check, and render the drawings.
4. Commit the spec and the drawings together, so every picture has a revision behind it.

The statuses are `owner` (the owner decided or asked for it, quoted in the decision), `proposed` (proposed by Claude and not refused, but not approved yet), `open`, `rejected` and `superseded`. Nothing gets deleted: a replaced decision is marked `superseded`.

## Checking and rendering

```sh
python3 tools/check.py
DSF=2 node drawings/face.js        # the face, the side and one key cut through
DSF=2 node drawings/hood.js        # the hood at rest, holding a track, holding Master
DSF=2 node drawings/bars.js        # the bar-light options (decision D-021, decided)
DSF=2 node drawings/screens.js     # the screen-shape options (decision D-030, decided)
DSF=2 node drawings/screen.js      # the screen's one picture, its holds, the open area and the glass (D-032 to D-037)
DSF=2 node drawings/chords.js      # rich chords on the screen, and every chord the keys make measured on the staff (D-039, D-040)
DSF=2 node drawings/audit.js       # the colours, the wheel's ring under Key and the corners (D-041 to D-043)
```

`drawings/picture.js` draws the screen's picture for every drawing that shows it, and `drawings/openarea.js` the open area. A drawing fails if a name or label overflows the room it has, and the picture fails if a note, key signature or numeral would leave its staff or run into another.

You need Python 3.11 or newer and Node with Playwright and its Chromium.

## How this compares with usual hardware documentation

| Usual document | Here |
|---|---|
| Product requirements | `[[requirements]]`, in the owner's words |
| Engineering specification | the design sections of `spec/instrument.toml` |
| Engineering change orders | `[[decisions]]` |
| Drawings with a revision mark | `drawings/`, each marked with the spec revision it came from |
| Bill of materials with costs | not started |
| CAD for the body and the key | not started |
| Research and review records | `research/` |
| Test plans for the risky parts | not started; the hard problems in the spec say what needs testing |
