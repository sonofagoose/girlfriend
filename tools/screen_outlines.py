"""Turns the screen's picture, as drawings/lib/picture.js draws it for [moment], into filled outlines, so that the 3D model can show it.
It needs Node, fontTools and the fonts Inter, FreeSerif and DejaVu Sans."""
import math
import re
import subprocess
from html.parser import HTMLParser

import instrument as I

FONTS = "/usr/share/fonts/"
FILES = {"cell": "opentype/inter/Inter-Bold.otf", "scr": "opentype/inter/Inter-Bold.otf", "num": "opentype/inter/Inter-SemiBold.otf",
         "scrs": "opentype/inter/Inter-SemiBold.otf", "mus": "truetype/freefont/FreeSerif.ttf", "other": "truetype/dejavu/DejaVuSans-Bold.ttf"}


def curve(p0, p1, p2, p3):
    """A curve as short straight lines, no further off than a hundredth of a millimetre or so."""
    d = max(math.dist(p0, p1), math.dist(p1, p2), math.dist(p2, p3))
    n = max(2, min(8, int(math.sqrt(d / 0.01) / 2) + 1))
    out = []
    for i in range(1, n + 1):
        t = i / n
        a, b, c, e = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return out


class Letters:
    def __init__(self):
        from fontTools.pens.basePen import decomposeQuadraticSegment
        from fontTools.pens.recordingPen import DecomposingRecordingPen
        from fontTools.ttLib import TTFont
        self.pen, self.split = DecomposingRecordingPen, decomposeQuadraticSegment
        self.fonts = {k: TTFont(FONTS + f) for k, f in FILES.items()}

    def glyph(self, style, ch):
        font = self.fonts[style] if ord(ch) in self.fonts[style].getBestCmap() else self.fonts["other"]
        glyphs = font.getGlyphSet()
        return font, glyphs, font.getBestCmap()[ord(ch)]

    def width(self, style, ch, size):
        font, glyphs, name = self.glyph(style, ch)
        return glyphs[name].width * size / font["head"].unitsPerEm

    def outline(self, style, ch, x, y, size):
        font, glyphs, name = self.glyph(style, ch)
        pen, k = self.pen(glyphs), size / font["head"].unitsPerEm
        glyphs[name].draw(pen)
        at = lambda q: (x + q[0] * k, y - q[1] * k)
        out, now = [], []
        for op, a in pen.value:
            if op == "moveTo":
                now = [at(a[0])]
            elif op == "lineTo":
                now.append(at(a[0]))
            elif op == "curveTo":
                now += curve(now[-1], *[at(q) for q in a])
            elif op == "qCurveTo":
                for c, e in self.split(list(a)):
                    p0, c, e = now[-1], at(c), at(e)
                    now += curve(p0, tuple(p + 2 / 3 * (q - p) for p, q in zip(p0, c)), tuple(p + 2 / 3 * (q - p) for p, q in zip(e, c)), e)
            else:
                out.append(now[:-1] if len(now) > 1 and math.dist(now[0], now[-1]) < 1e-6 else now)
                now = []
        return out


def path(shapes):
    return "".join("M" + "L".join(f"{x:.3f} {y:.3f}" for x, y in s) + "Z" for s in shapes)


class Outlines(HTMLParser):
    """Reads the drawing and writes each shape and letter as one filled path."""

    def __init__(self, colours):
        super().__init__()
        self.colours, self.letters, self.text, self.out = colours, Letters(), None, []

    def put(self, d, fill):
        self.out.append(f'<path d="{d}" fill="{fill}"/>')

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        g = lambda *names: [float(a.get(k, 0)) for k in names]
        if tag == "rect":
            x, y, w, h = g("x", "y", "width", "height")
            self.put(path([[(x, y), (x + w, y), (x + w, y + h), (x, y + h)]]), a["fill"])
        elif tag == "polygon":
            self.put(path([[tuple(float(v) for v in q.split(",")) for q in a["points"].split()]]), a["fill"])
        elif tag == "line":
            x1, y1, x2, y2, w = g("x1", "y1", "x2", "y2", "stroke-width")
            long = math.hypot(x2 - x1, y2 - y1)
            nx, ny = -(y2 - y1) / long * w / 2, (x2 - x1) / long * w / 2
            # a short line is a ledger line: it belongs to the chord, and not to the staff
            self.put(path([[(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]]), self.colours["numeral"] if long < 5 else self.colours["staff"])
        elif tag == "ellipse":
            cx, cy, rx, ry, w = g("cx", "cy", "rx", "ry", "stroke-width")
            lean = math.radians(-18)

            def ring(more, way):
                out = []
                for i in range(28):
                    x, y = (rx + more) * math.cos(way * 2 * math.pi * i / 28), (ry + more) * math.sin(way * 2 * math.pi * i / 28)
                    out.append((cx + x * math.cos(lean) - y * math.sin(lean), cy + x * math.sin(lean) + y * math.cos(lean)))
                return out
            self.put(path([ring(w / 2, 1), ring(-w / 2, -1)]), a["stroke"])
        elif tag == "text":
            fill = re.search(r"fill:(#[0-9a-f]+)", a.get("style", ""))
            self.text = {"at": g("x", "y"), "style": a["class"], "middle": a.get("text-anchor") == "middle", "fill": fill[1] if fill else self.colours["sounding"], "runs": []}
            self.stack = [(float(a["font-size"]), None, None, 0)]
        elif tag == "tspan":
            self.stack.append((float(a.get("font-size", self.stack[-1][0])), float(a["x"]) if "x" in a else None, float(a["y"]) if "y" in a else None, float(a.get("dy", 0))))

    def handle_data(self, data):
        if self.text is not None and data:
            self.text["runs"].append((data, *self.stack[-1]))

    def handle_endtag(self, tag):
        if tag == "tspan":
            self.stack.pop()
        elif tag == "text":
            t, self.text = self.text, None
            wide = sum(self.letters.width(t["style"], c, size) for words, size, *_ in t["runs"] for c in words)
            (x, y), shapes = t["at"], []
            x -= wide / 2 if t["middle"] else 0
            for words, size, to_x, to_y, down in t["runs"]:
                x, y = x if to_x is None else to_x, (y if to_y is None else to_y) + down
                for c in words:
                    shapes += self.letters.outline(t["style"], c, x, y, size)
                    x += self.letters.width(t["style"], c, size)
            self.put(path(shapes), t["fill"])


def svg(s):
    w, h = s["screen"]["panel"]["picture_size"]
    code = "const p = require('./drawings/lib/picture.js'); process.stdout.write(p.picture(+process.argv[1], +process.argv[2], p.SCENE))"
    drawn = subprocess.run(["node", "-e", code, str(w / 2), str(h / 2)], cwd=I.ROOT, capture_output=True, text=True, check=True).stdout
    out = Outlines(s["screen"]["layout"]["colours"])
    out.feed(drawn)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">\n' + "\n".join(out.out) + "\n</svg>\n"
