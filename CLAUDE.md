# Working in this repository

The design of a hardware musical instrument, kept for its owner, who decides. Claude researches, engineers, proposes and keeps the record. This repository is public.

Start with `spec/SPEC.md`. Edit only `spec/instrument.toml`.

## Rules

- **One source.** `spec/instrument.toml` is the design. Every page and picture is rendered from it and never edited by hand. A fact stands in one place in it; anything that can be worked out is worked out by `tools/`, not typed. A decision holds its own status; a section only names its decisions, and its status is worked out from them.
- **A design that is turned down goes the same day,** from the spec, the pictures, the model and every page. It is never kept with a label such as "refused" or "old". One line in `[[turned_down]]` says what it was, why, and what stands instead, with the words the check then refuses everywhere. Git keeps the rest. The owner should never see a refused design again.
- **Who decides what.** `owner`: the owner decided it, with their words. `decided`: Claude decided it, as the owner ordered for the parts, the electronics and the engineering (R-42); the owner can overturn it. `proposed`: how it plays or looks, where the owner has not said yes. A proposal says what changes and why, what it costs to make, and what else was weighed. Never pass a proposal off as decided. A decision that has to wait before it is drawn names the open question it waits for (`waits_for`), and the spec's page says so near its top.
- **The owner's words** go into `[[requirements]]`, quoted exactly as dictated, slips included. Newer words win over older ones, and the older design goes.
- The owner is "the owner" in every file and commit, never named. No personal detail about the owner or anyone they know goes into a file, a commit, an issue or a web request. The owner's original brief holds such details, so it is never committed, quoted for its personal parts or summarised here.
- No subagents until the owner asks for them again (2026-12-22). If they do: never more than 8 for one request, and none starts its own.
- Research reads pages and makers' manuals, not videos, and leaves alone a site that refuses automated reading. A report goes in `research/`, with local paths removed and no picture. What a decision rests on is cited in `[[sources]]`.
- Mark Claude's own arithmetic "(Claude's sums)" and its unpriced guesses "(Claude's estimate)".
- Plain words and short sentences. Millimetres and grams. British spelling: colour, centre.

## Commands

```sh
tools/build.sh             # renders every page and picture from the spec, then checks
python3 tools/check.py     # the check alone; it also runs on every push
python3 tools/prove.py     # breaks a copy in every way we know, and fails if the check misses one; also on every push
```

After changing the spec, raise `revision` and `updated`, run `tools/build.sh`, and commit the spec with everything rendered from it. The check compares numbers, names, statuses and pictures; it cannot judge meaning. So read what you changed against every sentence near it that says only, never, every or nothing: that is where contradictions have hidden. After changing the 3D model, copy its source into `model/source/` and render its pictures again, as `model/README.md` says.
