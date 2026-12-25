# The 3D model

The instrument in three dimensions, every part to size. The design is `spec/instrument.toml`; this is its shape. `tools/model.py` reads the sizes, places and printed words that both of them state, and `tools/check.py` fails if one differs.

| Path | What it is |
|---|---|
| `source/*.part.txt` | One part each, written as text: its sizes, its material, its shape. |
| `source/main.asm.txt` | How the parts go together, what moves and how far. |
| `source/*.test.txt` | The four strength tests. |
| `source/*.tab.txt` | The model's own pages. |

It was made in 3D Builds, a CAD tool that Claude drives, and these are its text files.

## What to distrust

- The key switch, the sockets, the battery cells, the speakers and the tapper are drawn from family drawings or from memory. Get each maker's own drawing first.
- The strength tests are estimates, one part at a time. Drops, wear, heat and years of playing are not tested.
- Someone qualified should check it before anything is made.
