// The sizes on paper: from above, from behind and from the right, to one scale. Every number comes from the spec, and the outline of the
// ends from the 3D model (model/source/cheek.part.txt), which is the only place that shape is kept.
const fs = require('fs'), path = require('path');
const dv = require('./lib/device.js'); const { shoot } = require('./lib/page.js');
const { SPEC, MID, BW, H, D, Y, KX, KNOB_Y, TILT, EIGHT, WHEEL, CHEEK, f } = dv, { face: F, body: B, keys: K } = SPEC;
const INK = '#1a1a1e', DIM = '#b3390a', PAPER = '#fbfaf6', SIZE = 4.1;
const num = (n) => String(Math.round(n * 1000) / 1000);
const text = (x, y, s, o = {}) => `<text x="${f(x)}" y="${f(y)}" text-anchor="${o.at || 'middle'}" font-size="${o.size || SIZE}" font-weight="${o.weight || 500}" fill="${o.fill || DIM}"${o.turn ? ` transform="rotate(${o.turn} ${f(x)} ${f(y)})"` : ''} style="font-family:Inter;paint-order:stroke;stroke:${o.halo || PAPER};stroke-width:1.2px;stroke-linejoin:round">${s}</text>`;
const line = (x0, y0, x1, y1, o = {}) => `<path d="M${f(x0)} ${f(y0)}L${f(x1)} ${f(y1)}" stroke="${o.stroke || INK}" stroke-width="${o.w || 0.25}" fill="none"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
const thin = (x0, y0, x1, y1) => line(x0, y0, x1, y1, { stroke: DIM, w: 0.2 });
const box = (x, y, w, h, o = {}) => `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="${o.r ?? 0.8}" fill="${o.fill || 'none'}" stroke="${o.stroke || INK}" stroke-width="${o.w || 0.3}"/>`;
const head = (x, y, a) => { const p = (t, l) => [x - l * Math.cos((a + t) * Math.PI / 180), y - l * Math.sin((a + t) * Math.PI / 180)].map(f).join(' '); return `<path d="M${f(x)} ${f(y)}L${p(14, 2.4)}L${p(-14, 2.4)}Z" fill="${DIM}"/>`; };
// a dimension: across from x0 to x1 at height y, or down from y0 to y1 at x; `from` is where the thin lines start
function across(x0, x1, y, { from = [y, y], says = num(x1 - x0), out } = {}) {
  const up = y < Math.max(...from), e = up ? -1.2 : 1.2, small = out || x1 - x0 < 11;
  let s = thin(x0, from[0], x0, y + e) + thin(x1, from[1], x1, y + e);
  s += small ? thin(x0 - 5, y, x1 + 5, y) + head(x0, y, 0) + head(x1, y, 180) : thin(x0, y, x1, y) + head(x0, y, 180) + head(x1, y, 0);
  return s + (small ? text(out === 'left' ? x0 - 6 : x1 + 6, y + 1.4, says, { at: out === 'left' ? 'end' : 'start' }) : text((x0 + x1) / 2, y - 1.3, says));
}
function down(y0, y1, x, { from = [x, x], says = num(y1 - y0) } = {}) {
  const left = x < Math.max(...from), e = left ? -1.2 : 1.2;
  return thin(from[0], y0, x + e, y0) + thin(from[1], y1, x + e, y1) + thin(x, y0, x, y1) + head(x, y0, -90) + head(x, y1, 90) + text(x - 1.3, (y0 + y1) / 2, says, { turn: -90 });
}
const END = '#ffe1d3', PALE = '#efece2', DARK = '#dcdce0', view = (name, vb, s) => `<h3>${name}</h3><svg viewBox="${vb.map(f).join(' ')}" width="1000" height="${f(1000 * vb[3] / vb[2])}">${s}</svg>`;

// ---- from above
function above() {
  let s = '';
  for (const x of [0, BW - CHEEK]) s += box(x, 0, CHEEK, H, { fill: END });
  s += box(CHEEK, Y(B.metal_depth), B.metal_width, B.metal_depth, { r: 0.3, fill: '#ffffff' });
  s += line(CHEEK, Y(B.hood_front_edge[0]), BW - CHEEK, Y(B.hood_front_edge[0]));
  for (const row of [F.front_row, F.back_row]) {
    const [y0, y1] = row.cap_y;
    for (const x of row.naturals_x) s += box(MID + x - K.white_front_width / 2, Y(y1), K.white_front_width, y1 - y0, { fill: DARK });
    for (const x of row.sharps_x) s += box(MID + x - K.sharp[0] / 2, Y(y1), K.sharp[0], K.sharp[1], { fill: PALE });
  }
  const [dw, dh] = F.wheel.deck, wx = WHEEL.x, wy = Y(WHEEL.y);
  s += box(wx - dw / 2, wy - dh / 2, dw, dh, { r: 2.5 }) + `<circle cx="${f(wx)}" cy="${f(wy)}" r="${WHEEL.r}" fill="${DARK}" stroke="${INK}" stroke-width="0.3"/><circle cx="${f(wx)}" cy="${f(wy)}" r="8.4" fill="none" stroke="${INK}" stroke-width="0.2"/>`;
  for (const y of EIGHT.y) for (const x of EIGHT.x) s += box(x - EIGHT.w / 2, Y(y + EIGHT.h / 2), EIGHT.w, EIGHT.h, { fill: PALE, r: 1.2 });
  for (const x of KX) s += `<ellipse cx="${f(x)}" cy="${f(KNOB_Y)}" rx="${F.knobs.diameter / 2}" ry="${f(F.knobs.diameter / 2 * TILT)}" fill="#f1dfb4" stroke="${INK}" stroke-width="0.3"/>`;
  const [sw, sh] = F.screen.window;
  s += box(MID - sw / 2, KNOB_Y - sh * TILT / 2, sw, sh * TILT, { r: 0.4, fill: '#ffffff' });
  const step = (F.strip.last_x - F.strip.first_x) / (F.strip.lights - 1), stripY = Y(B.hood_front_edge[0] + F.strip.up_the_slope * TILT);
  for (let i = 0; i < F.strip.lights; i++) s += `<circle cx="${f(MID + F.strip.first_x + i * step)}" cy="${f(stripY)}" r="0.7" fill="${INK}"/>`;
  s += line(MID, -5, MID, H + 5, { stroke: DIM, w: 0.18, dash: '6 1.4 1.2 1.4' });
  const inside = (x, y, says, o = {}) => text(x, y, says, { size: 3.5, fill: INK, weight: 600, halo: 'none', ...o });
  s += inside(KX[0], KNOB_Y + 1.2, `ø ${num(F.knobs.diameter)}`) + text(MID, KNOB_Y + 1.2, `window ${num(sw)} × ${num(sh)}`, { size: 3.5, fill: INK, weight: 600, halo: '#ffffff' }) + inside(wx, wy + 1.2, `ø ${num(F.wheel.diameter)}`);
  s += inside(MID + F.back_row.naturals_x[7] + 0.9, Y(66), `${num(K.white_front_width)} × ${num(F.back_row.cap_y[1] - F.back_row.cap_y[0])}`, { size: 3 }) + inside(MID + F.back_row.sharps_x[5] + 1, Y(F.back_row.cap_y[1] - K.sharp[1] / 2), `${num(K.sharp[0])} × ${num(K.sharp[1])}`, { turn: -90, size: 3.2 });
  s += inside(EIGHT.x[3] + 1.1, Y(EIGHT.y[1]), `${num(EIGHT.w)} × ${num(EIGHT.h)}`, { turn: -90, size: 3.2 });
  // above it: the whole, the metal, the knobs
  s += across(0, BW, -29, { from: [0, 0] }) + across(CHEEK, BW - CHEEK, -20, { from: [0, 0] });
  s += across(KX[0], KX[1], -11, { from: [KNOB_Y - 8, KNOB_Y - 8] }) + across(KX[3], KX[4], -11, { from: [KNOB_Y - 8, KNOB_Y - 8] }) + across(KX[6], KX[7], -11, { from: [KNOB_Y - 8, KNOB_Y - 8] });
  // left: the whole, and front to back in the metal
  const fy = F.front_row.cap_y[0], by = F.back_row.cap_y[0], hy = B.hood_front_edge[0];
  s += down(0, H, -21, { from: [0, 0] }) + down(Y(B.metal_depth), Y(hy), -10, { from: [0, 0] }) + down(Y(hy), Y(by), -10, { from: [0, 0] }) + down(Y(by), Y(fy), -10, { from: [0, 0] });
  // right: the lines the switches, the knobs and the lights stand on, up from the front of the metal
  const marks = [[EIGHT.y[0], EIGHT.x[3]], [WHEEL.y, wx], [EIGHT.y[1], EIGHT.x[3]], [F.back_row.switch_y, MID + F.back_row.naturals_x[11]], [hy + F.knobs.up_the_slope * TILT, KX[7]], [hy + F.strip.up_the_slope * TILT, MID + F.strip.last_x]];
  s += thin(BW, D, BW + 13, D) + text(BW + 14.5, D + 1.4, '0', { at: 'start' });
  for (const [y] of marks) s += thin(BW, Y(y), BW + 13, Y(y)) + text(BW + 14.5, Y(y) + 1.4, num(Math.round(y * 10) / 10), { at: 'start' });
  // below: the keys, the wheel, the eight
  const ny = Y(fy), a = MID + F.front_row.naturals_x[0], b = MID + F.front_row.naturals_x[1];
  s += across(a, b, H + 10, { from: [ny, ny] }) + across(EIGHT.x[0], EIGHT.x[1], H + 10, { from: [Y(EIGHT.y[0] - 12), Y(EIGHT.y[0] - 12)] }) + across(EIGHT.x[2], EIGHT.x[3], H + 10, { from: [Y(EIGHT.y[0] - 12), Y(EIGHT.y[0] - 12)] });
  s += across(MID, wx, H + 20, { from: [H, wy] }) + across(wx, EIGHT.x[0], H + 20, { from: [wy, H + 10] });
  s += text(MID + F.strip.last_x, stripY - 2.4, `${F.strip.lights} lights, ${num(step)} apart`, { at: 'end', size: 3.4, fill: INK, weight: 600, halo: '#ffffff' });
  return view('From above', [-32, -37, BW + 74, H + 64], s);
}

// ---- the ends: their outline, from the 3D model
const cheek = fs.readFileSync(path.join(__dirname, '..', 'model', 'source', 'cheek.part.txt'), 'utf8');
const read = (re) => { const m = re.exec(cheek); if (!m) throw new Error(`cheek.part.txt has changed: ${re}`); return m[1]; };
const FEET = [...fs.readFileSync(path.join(__dirname, '..', 'model', 'source', 'main.asm.txt'), 'utf8').matchAll(/frame foot_\d_at = place\(origin: \[0, ([\d.]+),/g)].map((m) => +m[1]); if (FEET.length !== SPEC.parts.find((p) => p.part.startsWith('Foot strip')).number) throw new Error('the feet in the model are not the feet in the parts list');
const wave = JSON.parse(read(/let wave = (\[\[.*?\]\])\n/)), proud = +read(/param proud: length = ([\d.]+)/), round = +read(/let crest = hood\(47, -([\d.]+)\)/);
const screws = JSON.parse(read(/screw_holes = hole\(sheet\.right, at: (\[\[.*?\]\])/)), screwD = +read(/screw_holes = .*? d: ([\d.]+)/);
const [spkY, spkZ] = [+read(/at: \[([\d.]+) \+ 1\.42/), +read(/, ([\d.]+) \+ 1\.42 \* sqrt\(i\) \* sin/)], spkN = +read(/count: (\d+), at: \[136/);
const slope = B.hood_slope_degrees * Math.PI / 180, hood = (l, n) => [B.hood_front_edge[0] + l * Math.cos(slope) - n * Math.sin(slope), B.hood_front_edge[1] + l * Math.sin(slope) + n * Math.cos(slope)];
const crest = hood(47, -round), top = crest[1] + round + proud, FOOT = B.feet;
if (Math.abs(top + FOOT - B.height) > 0.06) throw new Error(`the ends in the model reach ${top + FOOT} above the table, the spec says ${B.height}`);

// ---- from behind
function behind() {
  const Z = (z) => -z - FOOT, X = (x) => MID - x; let s = '';
  s += box(X(120), Z(0), 240, FOOT, { fill: '#c9c9ce', r: 0.6 });
  s += box(CHEEK, Z(crest[1] + round), B.metal_width, crest[1] + round, { fill: '#ffffff', r: 0.3 });
  for (const x of [0, BW - CHEEK]) s += box(x, Z(top), CHEEK, top + 1.6, { fill: END });
  const rowOne = Z(top) - 7, rowTwo = rowOne - 8;
  SPEC.back.sockets.forEach((h, i) => {
    const x = X(h.x), y = Z(h.up), [w, t] = h.hole;
    s += t ? box(x - w / 2, y - t / 2, w, t, { fill: DARK, r: Math.min(1.8, t / 2.2) }) : `<circle cx="${f(x)}" cy="${f(y)}" r="${w / 2}" fill="${DARK}" stroke="${INK}" stroke-width="0.3"/>`;
    s += line(x, y - 2, x, y + 2, { w: 0.15 }) + line(x - 2, y, x + 2, y, { w: 0.15 });
    const at = i % 2 ? rowTwo : rowOne;
    s += line(x, at + 1.4, x, y - (t || w) / 2, { w: 0.18, stroke: '#8a8a92' }) + text(x, at, h.label, { fill: INK, weight: 700, size: 3.8 });
    s += thin(x, y + (t || w) / 2, x, 6.5) + text(x, 11, num(Math.abs(h.x)), { size: 3.7 }) + text(x, 17, t ? `${num(w)} × ${num(t)}` : `ø ${num(w)}`, { size: 3.2, fill: INK }) + text(x, 23, num(h.up), { size: 3.2, fill: INK });
  });
  s += line(MID, Z(top) - 2, MID, 5, { stroke: DIM, w: 0.18, dash: '6 1.4 1.2 1.4' });
  [[11, 'from the middle', DIM], [17, 'hole', INK], [23, 'up from the metal', INK]].forEach(([y, w, c]) => { s += text(BW + 3, y, w, { at: 'start', size: 3.5, fill: c }); });
  s += down(Z(top), 0, -10, { from: [0, 0], says: num(B.height) });
  return view('From behind', [-32, rowTwo - 7, BW + 74, 27 - rowTwo + 8], s);
}

// ---- from the right
function right() {
  const X = (y) => 40 + y, Z = (z) => -z - FOOT, P = ([y, z]) => `${f(X(y))} ${f(Z(z))}`, r = round + proud, start = hood(9, proud), pts = [start, ...wave.slice(1)];
  let curve = '';                                                  // a smooth line through the points
  for (let i = 0; i < pts.length - 1; i++) { const p = pts[Math.max(0, i - 1)], a = pts[i], b = pts[i + 1], q = pts[Math.min(pts.length - 1, i + 2)]; curve += `C${P([a[0] + (b[0] - p[0]) / 6, a[1] + (b[1] - p[1]) / 6])} ${P([b[0] - (q[0] - a[0]) / 6, b[1] - (q[1] - a[1]) / 6])} ${P(b)}`; }
  const outline = `M${P([1, -1.6])}L${P([153, -1.6])}A2 2 0 0 0 ${P([155, 0.4])}L${P([crest[0] + r, crest[1]])}A${r} ${r} 0 0 0 ${P(hood(47, proud))}L${P(start)}${curve}L${P([-1.5, 0.9])}A2.5 2.5 0 0 0 ${P([1, -1.6])}Z`;
  let s = `<path d="${outline}" fill="${END}" stroke="${INK}" stroke-width="0.35"/>`;
  for (const y of FEET) s += box(X(y) - 3, -FOOT + 0.02, 6, FOOT, { fill: '#c9c9ce', r: 0.6, w: 0.2 });
  for (const [y, z] of screws) s += `<circle cx="${f(X(y))}" cy="${f(Z(z))}" r="${screwD / 2}" fill="${PAPER}" stroke="${INK}" stroke-width="0.3"/>`;
  for (let i = 0; i < spkN; i++) { const n = 0.6 + i * 62 / (spkN - 1), a = n * 137.508 * Math.PI / 180, q = 1.42 * Math.sqrt(n); s += `<circle cx="${f(X(spkY + q * Math.cos(a)))}" cy="${f(Z(spkZ + q * Math.sin(a)))}" r="0.75" fill="${INK}"/>`; }
  // what stands behind the end, dashed: the tops of both rows
  const h = F.heights, sharp = (row, z) => line(X(row.cap_y[1] - K.sharp[1]), Z(z), X(row.cap_y[1]), Z(z), { w: 0.22, dash: '1.6 1' });
  const natural = (row, z) => line(X(row.cap_y[0]), Z(z), X(row.cap_y[1]), Z(z), { w: 0.22, dash: '1.6 1' });
  s += natural(F.front_row, h.front_naturals) + natural(F.back_row, h.back_naturals) + sharp(F.front_row, h.front_sharps) + sharp(F.back_row, h.back_sharps);
  s += across(X(-B.ends_reach[0]), X(B.metal_depth + B.ends_reach[1]), 9, { from: [Z(1), 0] }) + down(Z(top), 0, X(172), { from: [X(crest[0]), X(155)], says: num(B.height) });
  // the heights above the table, listed at the right with a line to each
  const list = [['Back sharps', h.back_sharps, F.back_row.cap_y[1] - 4], ['Back white keys', h.back_naturals, F.back_row.cap_y[0] + 6], ['Front sharps', h.front_sharps, F.front_row.cap_y[1] - 4], ['Front white keys', h.front_naturals, F.front_row.cap_y[0] + 6]];
  s += text(X(186), Z(40), 'Above the table, keys up', { at: 'start', size: 3.7, fill: INK, weight: 700 });
  list.forEach(([name, z], i) => { const y = Z(33 - i * 7.2); s += text(X(186), y, name, { at: 'start', size: 3.7, fill: INK }) + text(X(242), y, num(z + FOOT), { at: 'end', size: 3.7 }); });
  list.forEach(([, z, y], i) => { const at = X(y) - 3; s += text(at, Z(z) - 2, num(z + FOOT), { size: 3.4 }); });
  const e = hood(10, proud + 6), g = hood(34, proud + 6); s += text((X(e[0]) + X(g[0])) / 2, (Z(e[1]) + Z(g[1])) / 2, `${num(B.hood_slope_degrees)}°`, {});
  return view('From the right', [-32 + 27, Z(top) - 9, BW + 74, top + FOOT + 9 + 15], s);
}
shoot('sizes', `<h1>Sizes</h1><p class="u">Millimetres. One scale throughout.</p>${above()}${behind()}${right()}
  <p class="foot">Every number is read from the spec, and the outline of the ends from the 3D model. Someone qualified should check it before anything is made.</p>`, `
  body { background: ${PAPER}; color: ${INK}; } .u { font-size: 28px; color: #5b5b63; padding: 4px 48px 0; } h3 { padding: 44px 48px 10px; font-size: 34px; } .foot { font-size: 24px; line-height: 1.4; color: #5b5b63; padding: 34px 48px 48px; }`);
