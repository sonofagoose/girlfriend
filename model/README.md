# The 3D model

![The instrument, from the 3D model](outside.png)

The instrument in three dimensions, to size. Its shapes stand at the end of `spec/instrument.toml`, below the sizes they use, so there is nothing to edit here. `tools/model.py` builds it all from that one file.

| Path | What it is |
|---|---|
| `instrument.step.gz` | The whole instrument in one file that any 3D program opens. |
| `outside.png`, `apart.png`, `cut.png` | The model whole, pulled apart, and cut through in two places. The numbers are those of the parts list. In the cut, the colours only tell the pieces apart. |
| `measured.json` | What came out of it: the weight of each body, the outline, and how the strength tests went. The spec quotes these figures, and the check holds them against it. |

![Pulled apart](apart.png)

![Cut through](cut.png)

## Building it again

The model is built with 3D Builds, a CAD tool that Claude runs. After a change in the spec, give the build command three things:

```sh
CAD=the-command-of-the-tool MODEL=a-folder-outside-this-one PYTHON=a-python-with-fontTools tools/build.sh
```

It writes every shape, builds the model, looks for clashes at rest and in motion, plays its scenes, runs the strength tests, weighs every body and measures the outline. If anything is wrong, it says what and keeps nothing. If all is well, it keeps the new figures and takes the pictures again. That takes two minutes. The folder then also holds the pages of the live 3D model, ready to be saved there.

## What not to trust yet

- The strength tests are estimates, one part at a time. Drops, wear, heat and years of playing are not tested.
- Bought parts have their makers' outside sizes and only a suggestion inside. The battery is a stand-in until a pack maker sends a drawing, and the length of the screen's ribbon is a guess. The spec says so beside each of them.
- Nobody qualified has checked it. Somebody must before anything is made.
