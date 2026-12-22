"""Hands seen from above at true size, posed by their fingertips. Reads poses as JSON on stdin, writes paths as JSON.
Picture coordinates: mm, y down. A pose: side, wrist [x, y], angle (clockwise from straight up), tips, size."""
import json, math, sys
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union, linemerge

MCP = {'index': (-25, 86), 'middle': (-3, 91), 'ring': (18, 86), 'little': (36, 76)}
CMC, TMCP = (-15, 22), (-38, 53)
R = {'index': (10.6, 10.0, 9.4, 8.4, 7.5), 'middle': (10.8, 10.3, 9.7, 8.6, 7.7), 'ring': (10.4, 9.8, 9.1, 8.1, 7.2),
     'little': (9.4, 8.6, 7.9, 7.0, 6.2), 'thumb': (16.0, 13.6, 11.4, 11.2, 9.0)}
FINGERS = ['little', 'ring', 'middle', 'index']


def lerp(a, b, t): return a + (b - a) * t


def prof(r, t):
    u = t * (len(r) - 1); i = min(len(r) - 2, int(u)); v = u - i
    return lerp(r[i], r[i + 1], v * v * (3 - 2 * v))


def catmull(pts, closed, n=12):
    N, out = len(pts), []
    at = (lambda i: pts[i % N]) if closed else (lambda i: pts[max(0, min(N - 1, i))])
    for i in range(N if closed else N - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[c] + (p2[c] - p0[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t
                                    + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    if not closed: out.append(tuple(pts[-1]))
    return out


def bez(a, c, b, n=40):
    return [tuple((1 - u) ** 2 * a[k] + 2 * u * (1 - u) * c[k] + u * u * b[k] for k in (0, 1)) for u in (i / n for i in range(n + 1))]


def tube(path, r, k):
    """The outline of a finger: discs along its path, joined."""
    n, discs = len(path), []
    for i, p in enumerate(path): discs.append(Point(p).buffer(prof(r, i / (n - 1)) * k, 24))
    return unary_union([unary_union([discs[i], discs[i + 1]]).convex_hull for i in range(n - 1)])


def close(g, r): return g.buffer(r, 24).buffer(-r, 24)
def open_(g, r): return g.buffer(-r, 24).buffer(r, 24)


def path_d(coords, closed): return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in coords) + ('Z' if closed else '')


def lines_of(g):
    if g.is_empty: return []
    if g.geom_type == 'LineString': return [g]
    if g.geom_type in ('MultiLineString', 'GeometryCollection'):
        m = [h for h in g.geoms if h.geom_type in ('LineString', 'MultiLineString')]
        if not m: return []
        u = linemerge(unary_union(m)); return [u] if u.geom_type == 'LineString' else list(u.geoms)
    return []


def hand(p):
    k, m, th = p.get('size', 1), (-1 if p['side'] == 'left' else 1), math.radians(p.get('angle', 0))
    def P(q):
        X, Yy = m * q[0] * k, -q[1] * k
        return (p['wrist'][0] + X * math.cos(th) - Yy * math.sin(th), p['wrist'][1] + X * math.sin(th) + Yy * math.cos(th))
    paths, tubes = {}, {}
    for n in FINGERS:
        t = p['tips'][n]; b, bend = (t['at'], t.get('bend', 0)) if isinstance(t, dict) else (t, 0)
        a = P(MCP[n]); L = math.dist(a, b); nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        c = ((a[0] + b[0]) / 2 + nx * bend * m, (a[1] + b[1]) / 2 + ny * bend * m)
        paths[n] = bez(a, c, b); tubes[n] = tube(paths[n], R[n], k)
    t = p['tips']['thumb']; b, bend = (t['at'], t.get('bend', 0)) if isinstance(t, dict) else (t, 0)
    a, j = P(CMC), (t.get('joint') if isinstance(t, dict) and t.get('joint') else P(TMCP))
    L = math.dist(j, b); nx, ny = -(b[1] - j[1]) / L, (b[0] - j[0]) / L
    ip = (lerp(j[0], b[0], 0.55) + nx * bend * m, lerp(j[1], b[1], 0.55) + ny * bend * m)
    paths['thumb'] = catmull([a, j, ip, b], False, 14); tubes['thumb'] = tube(paths['thumb'], R['thumb'], k)
    web = lambda x, y, u: tuple((paths[x][round(u * 40)][c] + paths[y][round(u * 40)][c]) / 2 for c in (0, 1))
    palm = Polygon(catmull([P(q) for q in [(-33, -90), (-30, -40), (-27.5, -8), (-28, 12), (-33, 34), (-36, 60), (-36, 84)]]
                           + [paths['index'][5], web('index', 'middle', 0.2), web('middle', 'ring', 0.2), web('ring', 'little', 0.18), paths['little'][4]]
                           + [P(q) for q in [(45, 75), (46.5, 58), (43, 34), (32.5, 8), (29, -12), (32, -44), (36, -90)]], True)).buffer(0)
    raw = unary_union([palm] + list(tubes.values()))
    # round the webs, and only the webs: near the base of each pair of fingers, and between thumb and index
    zones = [Point(web(x, y, u)).buffer(rad * k) for x, y, u, rad in (('index', 'middle', .27, 13), ('middle', 'ring', .27, 13), ('ring', 'little', .27, 13))]
    tp, ix = paths['thumb'], paths['index']
    tw = [(tp[round(.62 * (len(tp) - 1))][c] + ix[8][c]) / 2 for c in (0, 1)]
    zones.append(Point(tw).buffer(24 * k))
    whole = unary_union([raw, close(raw, 4.6 * k).intersection(unary_union(zones[:3])), close(raw, 9 * k).intersection(zones[3])])
    heel = Point(P((-31, 6))).buffer(34 * k)
    whole = unary_union([whole, close(whole, 45 * k).intersection(heel)])
    side = Point(P((44, 74))).buffer(26 * k)
    whole = unary_union([whole, close(whole, 30 * k).intersection(side)])
    whole = open_(close(whole, 0.8 * k), 2.4 * k)
    if whole.geom_type != 'Polygon': whole = max(whole.geoms, key=lambda g: g.area)
    out = {'fill': path_d(whole.exterior.coords, True), 'lines': [path_d(whole.exterior.coords, True)], 'marks': [], 'nails': []}
    # where fingers overlap, the edge of the one on top
    order = p.get('order', ['thumb', 'little', 'ring', 'middle', 'index'])
    curled = {n for n in FINGERS if math.dist(P(MCP[n]), paths[n][-1]) / k < 26}
    for i, n in enumerate(order):
        if n in curled: continue
        others = unary_union([tubes[o] for o in order[:i]]) if i else None
        above = unary_union([tubes[o] for o in order[i + 1:]]) if i + 1 < len(order) else None
        if others is None: continue
        e = tubes[n].exterior.intersection(others.buffer(2.0))
        e = e.difference(unary_union([palm.buffer(1.5)]))
        if above is not None: e = e.difference(above)
        for l in lines_of(e):
            if l.length > 5 and l.distance(whole.exterior) < (1.2 if l.distance(tubes['thumb']) < 1 else 6): out['lines'].append(path_d(l.coords, False))
    for n in FINGERS + ['thumb']:
        if n in curled: continue
        path = paths[n]; e, q = path[-1], path[-5]; a = math.atan2(e[1] - q[1], e[0] - q[0]); r = R[n][4] * k
        hidden = unary_union([tubes[o] for o in order[order.index(n) + 1:]]) if order.index(n) + 1 < len(order) else Polygon()
        F = lambda u, v: (e[0] + math.cos(a) * u - math.sin(a) * v, e[1] + math.sin(a) * u + math.cos(a) * v)
        w, h = r * 1.22, r * 1.4
        nail = catmull([F(-h * .6, -w * .45), F(-h * .7, 0), F(-h * .6, w * .45), F(h * .1, w * .5), F(h * .4, w * .32), F(h * .5, 0), F(h * .4, -w * .32), F(h * .1, -w * .5)], True, 6)
        if p.get('nails', True) and not hidden.intersects(Polygon(nail).buffer(-1)): out['nails'].append(path_d(nail, True))
        for u in ([0.74] if n == 'thumb' else [0.47, 0.78]):
            i = round(u * (len(path) - 1)); c, z = path[i], path[min(len(path) - 1, i + 1)]; T = math.atan2(z[1] - c[1], z[0] - c[0]); rr = prof(R[n], u) * k * 0.5
            if hidden.contains(Point(c)): continue
            for g in (-0.9, 0.9):
                x, y = c[0] + math.cos(T) * g, c[1] + math.sin(T) * g
                out['marks'].append(f'M{x + math.sin(T) * rr:.2f} {y - math.cos(T) * rr:.2f}Q{x + math.cos(T) * 1.4:.2f} {y + math.sin(T) * 1.4:.2f} {x - math.sin(T) * rr:.2f} {y + math.cos(T) * rr:.2f}')
    out['at'] = {n: [list(paths[n][round(u / 10 * (len(paths[n]) - 1))]) for u in range(11)] for n in paths}
    out['fade'] = [P((0, p.get('fade', [-70, 10])[0])), P((0, p.get('fade', [-70, 10])[1]))]
    out['reach'] = {n: round(math.dist(P(MCP[n]), paths[n][-1]) / k) for n in FINGERS} | {'thumb': round(math.dist(P(CMC), paths['thumb'][-1]) / k)}
    return out


json.dump({n: hand(p) for n, p in json.load(sys.stdin).items()}, sys.stdout)
