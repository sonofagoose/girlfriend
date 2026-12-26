# The 3D model

![The instrument, from the 3D model](outside.png)

The instrument in three dimensions, to size. The design is `spec/instrument.toml`; this is its shape. `tools/model.py` reads the sizes, places, materials and printed words that both of them state, and `tools/check.py` fails if one differs.

| Path | What it is | Made by |
|---|---|---|
| `source/*.part.txt` | One part each: its sizes, its material, its shape. | Written in the CAD tool |
| `source/main.asm.txt` | How the parts go together, what moves and how far. | Written in the CAD tool |
| `source/*.test.txt` | The four strength tests. | Written in the CAD tool |
| `source/*.tab.txt` | The model's own pages: play it, see inside, see what it costs, build it. | `tools/model_pages.py` and `tools/model_play.py`, from the spec |
| `measured.json` | What the CAD tool weighed, and how the tests came out. | `tools/measured.py` |
| `instrument.step.gz` | All of it in one file that any CAD program opens. | The CAD tool |
| `outside.png`, `apart.png`, `cut.png` | The model whole, pulled apart, and cut through in two places. | `tools/model_pictures.js` |

The CAD tool is 3D Builds, which Claude drives; the source is its text files. The numbers in the pictures are those of the parts list, and the colours of the cut only tell the pieces apart.

![Pulled apart](apart.png)

![Cut through](cut.png)

## After a change

1. Change the part in the CAD tool. Run the whole model, its exact check for clashes, and the four strength tests. Keep what each run prints.
2. Copy the text files into `source/`, without the meshes, the stress results, `change.json` and `manifest.txt`.
3. Give what was printed to `tools/measured.py`. If a weight or a result moved, put it in the spec.
4. Run `tools/build.sh`. It renders the model's pages too, so copy `source/*.tab.txt` back into the CAD tool and save it there.
5. Export the STEP file and pack it with `gzip -n -9`. Export the shapes with `--built` and give that file to `tools/model_pictures.js`.
6. Run `python3 tools/rendered.py model`, then `tools/build.sh` once more, since the spec sheet shows these pictures.

## What to distrust

- The key switch, the sockets, the battery cells, the speakers and the tapper are drawn from family drawings or from memory. Get each maker's own drawing first.
- The microphone socket is drawn too small. At its true size the hood would hit it on the way in. The lower hood (D-105) has room for it, and is not drawn yet.
- The strength tests are estimates, one part at a time. Drops, wear, heat and years of playing are not tested.
- Someone qualified should check it before anything is made.
