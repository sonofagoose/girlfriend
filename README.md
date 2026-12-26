# The instrument

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid. One person builds a looping band on it live, plays over it, and sees the harmony as it is played. It runs Sonido, the owner's audio engine. It has no name yet.

![The instrument, from the 3D model](model/outside.png)

**Read [`spec/SPEC.md`](spec/SPEC.md).** It holds the whole design: the body, the face, how it plays, the electronics down to each chip, every part with its price, and the tests. [`spec/RECORD.md`](spec/RECORD.md) says who decided what and why, and what each decision rests on.

## Where things are

| Path | What it is |
|---|---|
| `spec/instrument.toml` | **The design, and the only file to edit.** Every size, part, price, decision and sentence, and the shapes of the 3D model. |
| `spec/SPEC.md`, `spec/spec.pdf` | The design for reading, and for printing. |
| `spec/RECORD.md` | The reasons: every decision, the owner's own words, what was turned down, and the sources. |
| `spec/parts.csv` | Every part, for a spreadsheet. |
| `drawings/` | The drawings, each beside the code that draws it. |
| `model/` | The 3D model: a STEP file for any 3D program, pictures, and what it weighs. |
| `research/` | What was read on the way about other instruments, parts and players. It is evidence and never the design. |
| `tools/` | What makes everything above from the one file, and what checks it. |

## Changing something

1. Edit `spec/instrument.toml`, and nothing else.
2. Run `tools/build.sh`. It makes every page and picture again and then checks the whole repository. If the 3D model has changed too, it also needs the 3D tool, as [`model/README.md`](model/README.md) says.
3. Commit it all together.

A size is typed once. Change it, and the drawings, the 3D model, the parts list and every sentence that quotes it follow.

`tools/check.py` runs on every push. It fails if:

- a page or a picture was not made from the spec as it stands, or no tool here made it
- a number, a name or a status contradicts another one, or the 3D model
- the design has moved away from a number the owner agreed to
- a part has no price, or the model holds a part that the list does not
- a design that was turned down turns up anywhere outside the short list of refusals

It cannot judge what a sentence means, so a change in words still has to be read against the rest. `tools/prove.py` then breaks a copy of all this in more than a hundred ways, and fails if the check misses one.

The check and its proof need Python 3.13 and nothing more. The drawings also need the Python package shapely, and Node with Playwright and its Chromium.
