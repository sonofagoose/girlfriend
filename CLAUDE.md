# Working in this repository

The design of a hardware musical instrument, kept for its owner, who decides. Claude researches, proposes and keeps the record. This repository is public.

Start with `HANDOFF.md`.

## Rules

- `spec/instrument.toml` is the single source of truth, and nothing becomes canon until the owner approves it (D-027). Write a change as a `[[decisions]]` entry with status `proposed`: what changes and why, how it plays for the person at the keys, what it does to production cost and to elegance, and what else was considered. It reaches the design sections, as `owner`, only after the owner says yes. Never slip a change into a drawing or the sheet first.
- The owner's own words go into `[[requirements]]`, quoted exactly as dictated, slips included. Newer words win over older ones.
- The drawings and the spec sheet are rendered from the spec and never edited by hand. After changing the spec: bump `revision` and `updated`, render the sheet and the drawings, run the check, and commit the spec with everything rendered from it.
- The owner is "the owner" in every file and commit, never named. No personal detail about the owner or anyone they know goes into a file, a commit, an issue or a web request. The owner's original brief holds such details, so it is never committed, quoted for its personal parts or summarised here.
- Research goes to subagents: never more than 8 agents for one request, and no subagent starts its own. Research reads pages and makers' manuals, not videos, and leaves alone a site that refuses automated reading. Save each report in `research/` with local paths removed, and cite what a decision rests on in `[[sources]]`.
- Mark Claude's own arithmetic "(Claude's sums)" and its unpriced guesses "(Claude's estimate)", as the spec does.
- Plain words and short sentences. Millimetres and grams. British spelling: colour, centre.

## Commands

```sh
python3 tools/sheet.py && node tools/sheet-pdf.js
for d in face hood bars screens screen chords audit; do DSF=2 node drawings/$d.js; done
python3 tools/check.py
```

`check.py` fails on a wrong derived value, a bad status, a dangling id, a colour that no longer measures what D-041 says, or a sheet that no longer matches the spec.
