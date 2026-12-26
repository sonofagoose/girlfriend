# Working in this repository

The design of a hardware musical instrument, kept for its owner, who decides. Claude researches, engineers, proposes and keeps the record. This repository is public.

Start with `spec/SPEC.md`. Edit only `spec/instrument.toml`.

## One source

- `spec/instrument.toml` is the design: sizes, parts, prices, decisions, sentences, and the shapes of the 3D model. Everything else is made from it by `tools/` and never edited by hand.
- A fact stands in one place in it. What can be worked out is a sum in the file, such as `"= metal_depth + 3 mm"`. A sentence quotes a number by its name, such as `{body.height}`. The top of the file says how.
- A decision holds its own status. A section only names its decisions, and `tools/` works out its status from them.

## Who decides

- `owner`: the owner decided it, with their words. `decided`: Claude decided it, as the owner ordered for the parts, the electronics and the engineering (R-42), and the owner can overturn it. `proposed`: how it plays or looks, where the owner has not said yes.
- A proposal says what changes and why, what it costs to make, and what else was weighed. Never pass a proposal off as decided. A decision that has to wait before it is drawn names the open question it waits for (`waits_for`), and the spec's page says so near its top.
- A number the owner agreed to stands in `agreed` on its decision, and the check fails when the design moves away from it. Ask the owner first.
- The owner's words go into `[[requirements]]`, quoted exactly as dictated, slips included. Newer words win over older ones, and the older design goes.
- A design that is turned down goes the same day, from the spec, the pictures, the model and every page. It is never kept with a label such as "refused" or "old". One line in `[[turned_down]]` says what it was, why, and what stands instead, with the words the check then refuses everywhere. Git keeps the rest. The owner should never see a refused design again.

## Privacy and research

- The owner is "the owner" in every file and commit, never named. No personal detail about the owner or anyone they know goes into a file, a commit, an issue or a web request. The owner's original brief holds such details, so it is never committed, quoted for its personal parts or summarised here.
- No subagents until the owner asks for them again (2026-12-22). If they do: never more than 8 for one request, and none starts its own.
- Research reads pages and makers' manuals, not videos, and leaves alone a site that refuses automated reading. A report goes in `research/`, with local paths removed and no picture. What a decision rests on is cited in `[[sources]]`.

## Writing

- Write as a person would, in plain words and short sentences (R-50). No long dashes, no semicolons that join two sentences, no "not this but that", no stock phrases, and no bold opening on every point.
- The spec keeps what someone needs to build or to decide. A reason takes a sentence or two. Say a thing once.
- Millimetres and grams. British spelling: colour, centre.
- Mark Claude's own arithmetic "(Claude's sums)" and its unpriced guesses "(Claude's estimate)".

## Commands

```sh
tools/build.sh             # makes everything from the spec, then checks. The 3D model needs more: see model/README.md
python3 tools/check.py     # the check alone. It also runs on every push
python3 tools/prove.py     # breaks a copy in every way we know, and fails if the check misses one. Also on every push
```

After changing the spec, raise `revision` and `updated`, run `tools/build.sh`, and commit the spec with everything made from it. The check compares numbers, names, statuses and pictures, and cannot judge meaning. So read what you changed against every sentence near it that says only, never, every or nothing. That is where contradictions have hidden.
