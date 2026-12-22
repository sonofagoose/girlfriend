#!/usr/bin/env python3
"""Render the costed parts lists.

Each list is a parts.toml in research/, and its parts.md is written beside it: every part, how many,
its price at 1,000 and at 10,000 instruments, where the price comes from, and the sums. The sums are
worked out here, never typed by hand.

  research/2026-12-19-audit/parts.toml    the audit's three builds of revision 8
  research/2026-12-22-model/parts.toml    the instrument as modelled in 3D, one build, part by part

  python3 tools/parts.py           write both
  python3 tools/parts.py --check   fail if either parts.md no longer matches its parts.toml
"""
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "research" / "2026-12-19-audit"
MODEL = ROOT / "research" / "2026-12-22-model"
BUILDS = ["p", "a", "b"]
MAKING = "Building, packing and shipping"


def money(x, places=2):
    return f"{x:,.{places}f}"


def each(x):
    """A unit price: more places for parts that cost under ten cents."""
    return f"{x:.4f}".rstrip("0").rstrip(".") if x < 0.1 else f"{x:.2f}"


def of(line, build):
    """[number, each at 1,000, each at 10,000] for a build; a build left out is the one before it."""
    for b in reversed(BUILDS[: BUILDS.index(build) + 1]):
        if b in line:
            return line[b]
    raise KeyError(line["part"])


def cost(line, build, col):
    n, *prices = of(line, build)
    return n * prices[col]


def once_of(item, build, col):
    if build == "p" and col == 1 and "p10" in item:
        return item["p10"]
    for b in reversed(BUILDS[: BUILDS.index(build) + 1]):
        if b in item:
            return item[b]
    raise KeyError(item["what"])


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def render(data):
    lines, once, names = data["line"], data["once"], data["builds"]
    groups = list(dict.fromkeys(l["g"] for l in lines))
    making = MAKING
    part_groups = [g for g in groups if g != making]

    def group_sum(g, build, col):
        return sum(cost(l, build, col) for l in lines if l["g"] == g)

    def totals(build, col):
        parts = sum(group_sum(g, build, col) for g in part_groups)
        scrap = parts * data["scrap_share"]
        make = group_sum(making, build, col)
        freight = sum(cost(l, build, col) for l in lines if l["part"].startswith("Sea freight"))
        factory = parts + scrap + make - freight
        duty = factory * data["duty_share"]
        landed = factory + freight + duty
        lo = sum(once_of(i, build, col)[0] for i in once)
        hi = sum(once_of(i, build, col)[1] for i in once)
        units = (1000, 10000)[col]
        return dict(parts=parts, scrap=scrap, make=make, duty=duty, landed=landed, lo=lo, hi=hi,
                    lo_each=lo / units, hi_each=hi / units)

    T = {(b, c): totals(b, c) for b in BUILDS for c in (0, 1)}
    out = []
    w = out.append
    w("# The costed parts list")
    w("")
    w(f"Rendered by `tools/parts.py` from `parts.toml`, built on {data['date']} from {data['basis']}. "
      "Never edited by hand: change `parts.toml` and render again.")
    w("")
    w("Prices are in US dollars. **Nothing here is a quote.** A price marked [page] was read on the page named; "
      "every other price is Claude's estimate, and says what it rests on. The sums are Claude's sums. "
      "A real quote for the keys, the body and the processor would move the totals more than anything else here.")
    w("")
    w("Three builds:")
    w("")
    w(f"- **{names['p']}**: the spec at revision 8 with every proposed decision in it (the wheel's motor D-035, "
      "the discs D-044, the latches D-045), and the audit's own answers where the spec is open (processor, power, sockets).")
    w(f"- **{names['a']}**: every cut the audit proposes, with the custom level key (D-004) kept.")
    w(f"- **{names['b']}**: the same, with the key made from gaming-keyboard switches (D-051).")
    w("")
    w("## The sums (Claude's sums)")
    w("")
    head = ["", ] + [f"{names[b]}, at {u}" for b in BUILDS for u in ("1,000", "10,000")]
    rows = []
    for g in part_groups:
        rows.append([g] + [money(group_sum(g, b, c)) for b in BUILDS for c in (0, 1)])
    rows.append(["**Parts**"] + [f"**{money(T[b, c]['parts'])}**" for b in BUILDS for c in (0, 1)])
    rows.append([f"Parts lost in building, {data['scrap_share']:.0%} (Claude's estimate)"]
                + [money(T[b, c]["scrap"]) for b in BUILDS for c in (0, 1)])
    rows.append([making] + [money(T[b, c]["make"]) for b in BUILDS for c in (0, 1)])
    rows.append([f"United States duty, {data['duty_share']:.1%} of the factory price"]
                + [money(T[b, c]["duty"]) for b in BUILDS for c in (0, 1)])
    rows.append(["**Each instrument, landed**"] + [f"**{money(T[b, c]['landed'])}**" for b in BUILDS for c in (0, 1)])
    rows.append(["Paid once (tools, fixtures, design, testing)"]
                + [f"{money(T[b, c]['lo'], 0)} to {money(T[b, c]['hi'], 0)}" for b in BUILDS for c in (0, 1)])
    rows.append(["Paid once, shared over the run, each"]
                + [f"{money(T[b, c]['lo_each'], 0)} to {money(T[b, c]['hi_each'], 0)}" for b in BUILDS for c in (0, 1)])
    rows.append(["**Each instrument with its share of what is paid once**"]
                + [f"**{money(T[b, c]['landed'] + T[b, c]['lo_each'], 0)} to {money(T[b, c]['landed'] + T[b, c]['hi_each'], 0)}**"
                   for b in BUILDS for c in (0, 1)])
    rows.append([f"A usual direct price, {data['retail_multiple']} times landed (a rule of thumb, not a finding)"]
                + [money(T[b, c]["landed"] * data["retail_multiple"], 0) for b in BUILDS for c in (0, 1)])
    w(table(head, rows))
    w("")
    w(f"Duty: {data['duty_source']}. It is the second largest line and the least stable: the same instrument "
      "built in Vietnam was about 18 percent, in Mexico 10 to 15, and into the European Union about 10, as one "
      "trade body's slides had them in July 2026 (agents/keybed-and-making.md).")
    w("")
    w("Not costed: the firmware and the work on Sonido, the look's design work, the free plugin (D-026), "
      "marketing, warranty returns, payment and campaign fees, and tax.")
    w("")
    w(f"## Every part, {names['p'].lower()}")
    for g in groups:
        rows = [[l["part"], of(l, "p")[0], each(of(l, "p")[1]), each(of(l, "p")[2]),
                 money(cost(l, "p", 0)), money(cost(l, "p", 1)), l["src"]]
                for l in lines if l["g"] == g and of(l, "p")[0]]
        if not rows:
            continue
        w("")
        w(f"### {g}")
        w("")
        rows.append(["**Sum**", "", "", "", f"**{money(group_sum(g, 'p', 0))}**", f"**{money(group_sum(g, 'p', 1))}**", ""])
        w(table(["Part", "Number", "Each at 1,000", "Each at 10,000", "An instrument at 1,000",
                 "An instrument at 10,000", "Where the price comes from"], rows))
    for build, key in (("a", "change"), ("b", "change_b")):
        prev = BUILDS[BUILDS.index(build) - 1]
        w("")
        w(f"## What changes in \"{names[build]}\"" + (f", against \"{names[prev]}\"" if build == "b" else ""))
        w("")
        rows = []
        for l in lines:
            if of(l, build) == of(l, prev):
                continue
            n, p1, p10 = of(l, build)
            was = cost(l, prev, 0), cost(l, prev, 1)
            now = cost(l, build, 0), cost(l, build, 1)
            rows.append([l["part"], n or "none", each(p1) if n else "", each(p10) if n else "",
                         f"{now[0] - was[0]:+.2f}", f"{now[1] - was[1]:+.2f}", l.get(key, ""),
                         l["src"] if n and not of(l, prev)[0] else ""])
        d = [T[build, c]["parts"] - T[prev, c]["parts"] for c in (0, 1)]
        rows.append(["**Sum of the changes**", "", "", "", f"**{d[0]:+.2f}**", f"**{d[1]:+.2f}**", "", ""])
        w(table(["Part", "Number", "Each at 1,000", "Each at 10,000", "Change at 1,000", "Change at 10,000",
                 "What it means for the player", "Where a new price comes from"], rows))
    w("")
    w("## Paid once")
    w("")
    rows = []
    for i in once:
        cells = [i["what"]]
        for b in BUILDS:
            lo, hi = once_of(i, b, 0)
            text = f"{money(lo, 0)} to {money(hi, 0)}"
            if b == "p" and "p10" in i:
                text += f" (for 10,000: {money(i['p10'][0], 0)} to {money(i['p10'][1], 0)})"
            cells.append(text)
        rows.append(cells + [i["src"]])
    rows.append(["**Sum, for a run of 1,000**"]
                + [f"**{money(T[b, 0]['lo'], 0)} to {money(T[b, 0]['hi'], 0)}**" for b in BUILDS] + [""])
    w(table(["What", names["p"], names["a"], names["b"], "Where the figure comes from"], rows))
    w("")
    return "\n".join(out)


def lean_of_audit(col):
    """The audit's lean build with switch keys: what the modelled build is set against."""
    data = tomllib.loads((AUDIT / "parts.toml").read_text())
    parts = sum(cost(l, "b", col) for l in data["line"] if l["g"] != MAKING)
    make = sum(cost(l, "b", col) for l in data["line"] if l["g"] == MAKING)
    freight = sum(cost(l, "b", col) for l in data["line"] if l["part"].startswith("Sea freight"))
    factory = parts * (1 + data["scrap_share"]) + make - freight
    return parts, factory * (1 + data["duty_share"]) + freight


def render_model(data):
    lines, once = data["line"], data["once"]
    groups = list(dict.fromkeys(l["g"] for l in lines))
    part_groups = [g for g in groups if g != MAKING]

    def total(l, col):
        return l["m"][0] * l["m"][1 + col]

    def group_sum(g, col):
        return sum(total(l, col) for l in lines if l["g"] == g)

    lo, hi = (sum(i["m"][n] for i in once) for n in (0, 1))
    rows, T = [], []
    for col in (0, 1):
        parts = sum(group_sum(g, col) for g in part_groups)
        scrap, make = parts * data["scrap_share"], group_sum(MAKING, col)
        freight = sum(total(l, col) for l in lines if l["part"].startswith("Sea freight"))
        factory = parts + scrap + make - freight
        duty = factory * data["duty_share"]
        units = (1000, 10000)[col]
        T.append(dict(parts=parts, scrap=scrap, make=make, duty=duty, landed=factory + freight + duty,
                      lo=lo / units, hi=hi / units))
    out = []
    w = out.append
    w("# The parts list of the instrument as modelled")
    w("")
    w(f"Rendered by `tools/parts.py` from `parts.toml`, built on {data['date']} from {data['basis']}. "
      "Never edited by hand: change `parts.toml` and render again.")
    w("")
    w("Prices are in US dollars. **Nothing here is a quote.** Each price is Claude's estimate, or was read on a page "
      "for the audit of 2026-12-19, and its line says which. The sums are Claude's sums. The lines follow the 3D model "
      "part by part, so what is in the model is what is priced; the flat cables and the glue are priced and not drawn.")
    w("")
    w("## The sums (Claude's sums)")
    w("")
    for g in part_groups:
        rows.append([g] + [money(group_sum(g, c)) for c in (0, 1)])
    rows.append(["**Parts**"] + [f"**{money(x['parts'])}**" for x in T])
    rows.append([f"Parts lost in building, {data['scrap_share']:.0%} (Claude's estimate)"] + [money(x["scrap"]) for x in T])
    rows.append([MAKING] + [money(x["make"]) for x in T])
    rows.append([f"United States duty, {data['duty_share']:.1%} of the factory price"] + [money(x["duty"]) for x in T])
    rows.append(["**Each instrument, landed**"] + [f"**{money(x['landed'])}**" for x in T])
    rows.append(["Paid once (tools, fixtures, design, testing)"] + [f"{money(lo, 0)} to {money(hi, 0)}"] * 2)
    rows.append(["**Each instrument with its share of what is paid once**"]
                + [f"**{money(x['landed'] + x['lo'], 0)} to {money(x['landed'] + x['hi'], 0)}**" for x in T])
    rows.append([f"A usual direct price, {data['retail_multiple']} times landed (a rule of thumb, not a finding)"]
                + [money(x["landed"] * data["retail_multiple"], 0) for x in T])
    w(table(["", "At 1,000", "At 10,000"], rows))
    w("")
    lean = [lean_of_audit(c) for c in (0, 1)]
    w(f"For comparison, the audit's leanest build that still feels right came to {money(lean[0][0])} and {money(lean[1][0])} "
      f"dollars of parts, and {money(lean[0][1])} and {money(lean[1][1])} landed.")
    w("")
    w("Not costed: the firmware and the work on Sonido, the free plugin (D-026), marketing, warranty returns, payment and "
      "campaign fees, and tax.")
    w("")
    w("## Every part")
    for g in groups:
        w("")
        w(f"### {g}")
        w("")
        rows = [[l["part"], l["m"][0], l["of"] or "", l["made"] or "", each(l["m"][1]), each(l["m"][2]),
                 money(total(l, 0)), money(total(l, 1)), l["src"]] for l in lines if l["g"] == g]
        rows.append(["**Sum**", "", "", "", "", "", f"**{money(group_sum(g, 0))}**", f"**{money(group_sum(g, 1))}**", ""])
        w(table(["Part", "Number", "Made of", "How", "Each at 1,000", "Each at 10,000", "An instrument at 1,000",
                 "An instrument at 10,000", "Where the price comes from"], rows))
    w("")
    w("## Paid once")
    w("")
    rows = [[i["what"], f"{money(i['m'][0], 0)} to {money(i['m'][1], 0)}", i["src"]] for i in once]
    rows.append(["**Sum**", f"**{money(lo, 0)} to {money(hi, 0)}**", ""])
    w(table(["What", "Dollars", "Where the figure comes from"], rows))
    w("")
    return "\n".join(out)


def main():
    stale = []
    for folder, renderer in ((AUDIT, render), (MODEL, render_model)):
        text = renderer(tomllib.loads((folder / "parts.toml").read_text()))
        target = folder / "parts.md"
        if "--check" in sys.argv:
            if not target.exists() or target.read_text() != text:
                stale.append(str(target.relative_to(ROOT)))
            continue
        target.write_text(text)
        print(f"wrote {target.relative_to(ROOT)}")
    if stale:
        sys.exit(f"stale: {', '.join(stale)}: run python3 tools/parts.py")
    if "--check" in sys.argv:
        print("both parts lists match their parts.toml")


if __name__ == "__main__":
    main()
