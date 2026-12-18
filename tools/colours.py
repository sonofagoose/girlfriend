"""Measures the instrument's colours: the tracks' (D-024) against the owner's app's function colours (D-033),
the tracks against each other, under normal sight and simulated colour blindness, and the contrast of the
screen's names on their cells. Recomputes what D-041 states in its [decisions.measured] table and fails if
they differ. tools/check.py runs it.

CIEDE2000 between sRGB values (Sharma, Wu and Dalal's formulation); colour blindness simulated with the
matrices of Machado, Oliveira and Fernandes (2009) at full severity, applied to linear RGB. Contrast is WCAG's.

Usage: python3 tools/colours.py         (prints the audit)
"""
import itertools
import math
import sys
import tomllib
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent / "spec" / "instrument.toml"

CVD = {  # Machado, Oliveira and Fernandes (2009), severity 1.0
    "deutan": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "protan": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "tritan": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def delin(c):
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def simulate(c, kind):
    if kind is None:
        return c
    l, m = [lin(v) for v in c], CVD[kind]
    return [delin(sum(m[i][j] * l[j] for j in range(3))) for i in range(3)]


def lab(h, kind=None):
    r, g, b = [lin(v) for v in simulate(rgb(h), kind)]
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > (6 / 29) ** 3 else t / (3 * (6 / 29) ** 2) + 4 / 29
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def de2000(p, q):
    L1, a1, b1 = p
    L2, a2, b2 = q
    cb = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    g = 0.5 * (1 - math.sqrt(cb ** 7 / (cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + g) * a1, (1 + g) * a2
    c1, c2 = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1 = math.degrees(math.atan2(b1, a1p)) % 360
    h2 = math.degrees(math.atan2(b2, a2p)) % 360
    dh = 0 if c1 * c2 == 0 else (h2 - h1 if abs(h2 - h1) <= 180 else (h2 - h1 - 360 if h2 > h1 else h2 - h1 + 360))
    dH = 2 * math.sqrt(c1 * c2) * math.sin(math.radians(dh / 2))
    lb, cbp = (L1 + L2) / 2, (c1 + c2) / 2
    hb = h1 + h2 if c1 * c2 == 0 else ((h1 + h2) / 2 if abs(h1 - h2) <= 180 else ((h1 + h2 + 360) / 2 if h1 + h2 < 360 else (h1 + h2 - 360) / 2))
    t = (1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb))
         + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63)))
    dth = 30 * math.exp(-((hb - 275) / 25) ** 2)
    rc = 2 * math.sqrt(cbp ** 7 / (cbp ** 7 + 25 ** 7))
    sl = 1 + 0.015 * (lb - 50) ** 2 / math.sqrt(20 + (lb - 50) ** 2)
    sc, sh = 1 + 0.045 * cbp, 1 + 0.015 * cbp * t
    rt = -math.sin(math.radians(2 * dth)) * rc
    return math.sqrt(((L2 - L1) / sl) ** 2 + ((c2 - c1) / sc) ** 2 + (dH / sh) ** 2 + rt * ((c2 - c1) / sc) * (dH / sh))


def de(a, b, kind=None):
    return de2000(lab(a, kind), lab(b, kind))


def contrast(a, b):
    lum = lambda h: sum(w * lin(v) for w, v in zip((0.2126, 0.7152, 0.0722), rgb(h)))
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def nearest(pal, kind=None):
    """The nearest two colours of a palette: (distance, 'A-B')."""
    return min((de(pal[a], pal[b], kind), f"{a}-{b}") for a, b in itertools.combinations(pal, 2))


def audit(spec):
    decisions = {d["id"]: d for d in spec["decisions"]}
    d33, d41 = decisions["D-033"], decisions.get("D-041")
    funcs = d33["layout"]["function_colours"]
    cells = d33["layout"]["colours"]
    now = {t["name"]: t["colour"] for t in spec["tracks"]["list"]}
    names = {t["id"]: t["name"] for t in spec["tracks"]["list"]}
    prop = dict(now)
    for tid, colour in (d41 or {}).get("tracks", {}).items():
        prop[names[tid]] = colour
    inks = [contrast(cells["lit_ink"], c) for c in funcs.values()]
    inks += [contrast(cells["unlit_ink_outer"], cells["unlit_outer"]), contrast(cells["unlit_ink_inner"], cells["unlit_inner"])]
    near_now = [nearest(now, k) for k in (None, "deutan", "protan")]
    near_prop = [nearest(prop, k) for k in (None, "deutan", "protan")]
    harmony = min((de(c, f), f"{t}-{n}") for t, c in prop.items() for n, f in funcs.items())
    return {
        "now_bass_v": de(now["Bass"], funcs["V"]),
        "now_line_iii": de(now["Line"], funcs["iii"]),
        "now_drums_i": de(now["Drums"], funcs["I"]),
        "now_tracks": [d for d, _ in near_now],
        "now_tracks_pairs": [p for _, p in near_now],
        "proposed_bass_v": de(prop["Bass"], funcs["V"]),
        "proposed_line_iii": de(prop["Line"], funcs["iii"]),
        "proposed_harmony": harmony[0],
        "proposed_harmony_pair": harmony[1],
        "proposed_tracks": [d for d, _ in near_prop],
        "proposed_tracks_pairs": [p for _, p in near_prop],
        "deutan_left": {"chords_vi": de(prop["Chords"], funcs["vi"], "deutan"), "line_v": de(prop["Line"], funcs["V"], "deutan")},
        "ink_least": min(inks),
        "sounding_ink": contrast(cells["lit_ink"], cells["sounding"]),
    }


def check(spec):
    """The differences between what D-041 states and what is measured; empty when they agree."""
    d41 = next((d for d in spec["decisions"] if d["id"] == "D-041"), None)
    if not d41:
        return []
    got, want, errors = audit(spec), d41.get("measured", {}), []

    def same(a, b):
        if isinstance(b, (int, float)):
            return abs(a - b) <= 0.051
        if isinstance(b, list):
            return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
        if isinstance(b, dict):
            return all(k in a and same(a[k], v) for k, v in b.items())
        return a == b

    for k, v in want.items():
        if k not in got:
            errors.append(f"D-041 measured.{k}: nothing measures it")
        elif not same(got[k], v):
            g = got[k]
            shown = [round(x, 1) if isinstance(x, float) else x for x in g] if isinstance(g, list) else (
                {a: round(b, 1) for a, b in g.items()} if isinstance(g, dict) else (round(g, 1) if isinstance(g, float) else g))
            errors.append(f"D-041 measured.{k}: the spec says {v}, tools/colours.py measures {shown}")
    return errors


def main():
    spec = tomllib.loads(SPEC.read_text())
    for k, v in audit(spec).items():
        print(f"{k:24s}", [round(x, 1) if isinstance(x, float) else x for x in v] if isinstance(v, list) else (
            {a: round(b, 1) for a, b in v.items()} if isinstance(v, dict) else (round(v, 1) if isinstance(v, float) else v)))
    errors = check(spec)
    for e in errors:
        print("  -", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
