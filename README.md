# The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live and plays over it. It runs Sonido. No name yet.

New here? Read [`HANDOFF.md`](HANDOFF.md) first, then the [spec sheet](spec/SHEET.md).

## What's here

| Path | What it is |
|---|---|
| `HANDOFF.md` | Where a new session starts: what the instrument is, what is settled and what is not, the open threads, and what lives outside this repository. |
| `CLAUDE.md` | The rules for working here, which Claude Code reads at the start of every session. |
| `spec/instrument.toml` | The canonical design. The single source of truth: requirements in the owner's words, every dimension and control, the decision log, open questions, hard problems and sources. |
| `spec/SHEET.md`, `spec/sheet.pdf` | The spec sheet: the whole design on a few pages, every line marked as the owner's, proposed or open. Rendered from the spec (with `spec/sheet.html`, the PDF's source). Never edited by hand. |
| `drawings/` | Drawings rendered from the spec. Never edited by hand. |
| `research/` | The research reports and reviews the design rests on, and the 3D model of the design as now proposed (`research/2026-12-22-model/`). Evidence, not design. |
| `tools/check.py` | Checks the spec: recomputes the derived values, checks that the screen's picture and its window clear the knobs' lights and that its glass is mounted where it can be, and fails on a bad status, a duplicate id or a reference to something that doesn't exist. It notes when a pass rests on something only proposed. |
| `tools/spec.js` | Loads the spec for the drawing scripts. |
| `tools/sheet.py`, `tools/sheet-pdf.js` | Render the spec sheet from the spec, and print it to PDF. `check.py` fails if the sheet no longer matches the spec. |
| `tools/colours.py` | Measures the colours: the tracks' against the chords' and against each other, under normal sight and simulated colour blindness, and the screen's contrast. `check.py` runs it, and it fails if the numbers a decision states differ from what it measures. |
| `tools/parts.py` | Renders the two costed parts lists, the audit's three builds (`research/2026-12-19-audit/parts.md`) and the instrument as modelled (`research/2026-12-22-model/parts.md`), each from the `parts.toml` beside it, and works out their sums. With `--check` it fails if either is stale. |

## How a change gets made

Nothing becomes canon until the owner approves it, and a picture never changes before the spec does.

1. Add a `[[decisions]]` entry with status `proposed`. Say what changes and why, how it plays for the person at the keys, what it does to production cost and to elegance, and what else was considered.
2. The owner decides. Only then does the change reach the design sections, as status `owner`.
3. Bump `revision` and `updated`, render the sheet and the drawings, and run the check.
4. Commit the spec, the sheet and the drawings together, so every page and picture has a revision behind it.

The statuses are `owner` (the owner decided or asked for it, quoted in the decision), `proposed` (proposed by Claude and not refused, but not approved yet), `open`, `rejected` and `superseded`. Nothing gets deleted: a replaced decision is marked `superseded`.

## Checking and rendering

```sh
python3 tools/sheet.py             # spec/SHEET.md and spec/sheet.html, from the spec
node tools/sheet-pdf.js            # spec/sheet.pdf, from spec/sheet.html
python3 tools/check.py             # fails on a stale sheet, a wrong derived value or a dangling reference
python3 tools/parts.py             # both costed parts lists, each from the parts.toml beside it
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
| Spec sheet | `spec/SHEET.md` and `spec/sheet.pdf`, rendered from the spec |
| Engineering change orders | `[[decisions]]` |
| Drawings with a revision mark | `drawings/`, each marked with the spec revision it came from |
| Research and review records | `research/` |
| Bill of materials | `research/2026-12-22-model/parts.md`, the instrument as modelled, and `research/2026-12-19-audit/parts.md`, three earlier builds: every part priced at 1,000 and at 10,000, mostly by estimate |
| CAD | started: `research/2026-12-22-model/`, the whole instrument as proposed, as source files and STEP. Not production drawings |
| Electronics, firmware, test plans, certification | not started; `[deliverables]` in the spec keeps the state of each |
