# The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live, plays over it, and sees the harmony as it is played. It runs Sonido, the owner's audio engine. It has no name yet.

![The instrument, from the 3D model](model/outside.png)

**Read [`spec/SPEC.md`](spec/SPEC.md).** It is the whole design: the body, the face, how it plays, the electronics down to each chip, every part with its price, the tests, and who decided what.

## Where things are

| Path | What it is |
|---|---|
| `spec/instrument.toml` | **The design.** The only place it is kept, and the only file to edit. |
| `spec/SPEC.md`, `spec/spec.pdf` | The design for reading, and for printing. Rendered. |
| `spec/parts.csv` | Every part, for a spreadsheet. Rendered. |
| `drawings/` | The pictures. Rendered from the spec; `drawings/lib/` is the code they share. |
| `model/` | The 3D model: its source, a STEP file for any CAD program, pictures of it whole, pulled apart and cut through, and what it weighs. |
| `research/` | What was read on the way: reports about other instruments, parts and players. Evidence, never the design. |
| `tools/` | What renders the spec and what checks it. |

## Changing something

1. Edit `spec/instrument.toml`, and nothing else.
2. Run `tools/build.sh`. It renders every page and picture from the spec, then runs the check.
3. Commit it all together.

`tools/check.py` runs on every push. It fails if a page or picture was not made from the spec as it stands, if a number, a name or a status in one place contradicts another or the 3D model, if a part has no price, or if a design that was turned down turns up anywhere outside the short list of refusals. A picture that no tool here made fails it too. It cannot judge what a sentence means, so a change in words still has to be read against the rest. `tools/prove.py` then breaks a copy of all this in more than eighty ways, and fails if the check lets one through.

The check and its proof need Python 3.13 and nothing more. The drawings also need the Python package shapely, and Node with Playwright and its Chromium.
