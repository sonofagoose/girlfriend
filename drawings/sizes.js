// The sizes on paper: from above, from behind and from the right, to one scale. Every number and every outline comes from the spec.
const dv = require('./lib/device.js'); const { shoot } = require('./lib/page.js');
const { SPEC, MID, BW, H, D, Y, KX, KNOB_Y, TILT, EIGHT, WHEEL, CHEEK, hoodAt, COL, made, mix, f } = dv, { face: F, body: B, hood: O, back: K, keys: KEY } = SPEC;
const INK = '#1a1a1e', DIM = '#b3390a', PAPER = '#fbfaf6', SIZE = 4.1, FOOT = B.feet;
const num = (n) => String(Math.round(n * 1000) / 1000), by = (w, h) => `${num(w)} × ${num(h)}`;
const text = (x, y, s, o = {}) => `<text x="${f(x)}" y="${f(y)}" text-anchor="${o.at || 'middle'}" font-size="${o.size || SIZE}" font-weight="${o.weight || 500}" fill="${o.fill || DIM}"${o.turn ? ` transform="rotate(${o.turn} ${f(x)} ${f(y)})"` : ''} style="font-family:Inter;paint-order:stroke;stroke:${o.halo || PAPER};stroke-width:1.2px;stroke-linejoin:round">${s}</text>`;
const line = (x0, y0, x1, y1, o = {}) => `<path d="M${f(x0)} ${f(y0)}L${f(x1)} ${f(y1)}" stroke="${o.stroke || INK}" stroke-width="${o.w || 0.25}" fill="none"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
const thin = (x0, y0, x1, y1) => line(x0, y0, x1, y1, { stroke: DIM, w: 0.2 });
const box = (x, y, w, h, o = {}) => `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="${o.r ?? 0.8}" fill="${o.fill || 'none'}" stroke="${o.stroke || INK}" stroke-width="${o.w || 0.3}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
const round = (x, y, d, fill = 'none', w = 0.3) => `<circle cx="${f(x)}" cy="${f(y)}" r="${f(d / 2)}" fill="${fill}" stroke="${INK}" stroke-width="${w}"/>`;
const middle = (x0, y0, x1, y1) => line(x0, y0, x1, y1, { stroke: DIM, w: 0.18, dash: '6 1.4 1.2 1.4' });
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
const END = mix(made('cheek'), '#ffffff', 0.82), PALE = '#efece2', DARK = '#dcdce0', view = (name, vb, s) => `<h3>${name}</h3><svg viewBox="${vb.map(f).join(' ')}" width="1000" height="${f(1000 * vb[3] / vb[2])}">${s}</svg>`;
const [LW, LL] = KEY.light_line, [WW, WH] = F.screen.window, [EW, EH] = F.eight.line, ROW = F.back_row, LONG = ROW.cap_y[1] - ROW.cap_y[0];

// ---- from above
function above() {
  let s = ''; const lit = (x, y, w, h) => `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" fill="${INK}"/>`;
  for (const x of [0, BW - CHEEK]) s += box(x, 0, CHEEK, H, { fill: END });
  s += box(CHEEK, Y(B.metal_depth), B.metal_width, B.metal_depth, { r: 0.3, fill: '#ffffff' });
  for (const at of [hoodAt(0, 0)[0], hoodAt(O.lips[0], 0)[0], hoodAt(O.length - O.lips[1], 0)[0]]) s += line(CHEEK, Y(at), BW - CHEEK, Y(at), { w: 0.2 });
  for (const row of [F.front_row, F.back_row]) {
    const [y0, y1] = row.cap_y, near = y1 - KEY.sharp[1];
    for (const x of row.naturals_x) s += box(MID + x - KEY.white_front_width / 2, Y(y1), KEY.white_front_width, y1 - y0, { fill: DARK }) + lit(MID + x - LW / 2, Y(y0 + LL), LW, LL);
    for (const x of row.sharps_x) s += box(MID + x - KEY.sharp[0] / 2, Y(y1), ...KEY.sharp, { fill: PALE }) + lit(MID + x - LW / 2, Y(near + KEY.sharp_line), LW, KEY.sharp_line);
  }
  const [dw, dh] = F.wheel.deck, [mx, my] = F.wheel.deck_middle, wx = WHEEL.x, wy = Y(WHEEL.y);
  s += box(MID + mx - dw / 2, Y(my + dh / 2), dw, dh, { r: 2.5 }) + round(wx, wy, F.wheel.diameter, DARK) + round(wx, wy, SPEC.wheel.hub, 'none', 0.2);
  EIGHT.y.forEach((y, r) => { for (const x of EIGHT.x) s += box(x - EIGHT.w / 2, Y(y + EIGHT.h / 2), EIGHT.w, EIGHT.h, { fill: PALE, r: 1.2 }) + lit(x - EW / 2, Y(y + (r ? -1 : 1) * SPEC.key_switch.light_at) - EH / 2, EW, EH); });
  const flat = (up) => Y(hoodAt(up, O.face_top)[0]);
  for (const x of KX) s += `<ellipse cx="${f(x)}" cy="${f(KNOB_Y)}" rx="${F.knobs.diameter / 2}" ry="${f(F.knobs.diameter / 2 * TILT)}" fill="#f1dfb4" stroke="${INK}" stroke-width="0.3"/>`;
  s += box(MID + F.screen.centre_x - WW / 2, flat(F.screen.up_the_slope) - WH * TILT / 2, WW, WH * TILT, { r: 0.4, fill: '#ffffff' });
  for (const [x, up] of F.strip.places) s += `<circle cx="${f(MID + x)}" cy="${f(flat(up))}" r="0.7" fill="${INK}"/>`;
  const [at, high] = K.top_names;
  for (const q of K.sockets) s += text(MID + q.x, Y(hoodAt(at, O.strip)[0]), q.label, { size: f(high / 0.727), fill: INK, weight: 700, halo: 'none' });
  s += middle(MID, -5, MID, H + 5);
  // above it: the whole, the metal, the knobs
  s += across(0, BW, -29, { from: [0, 0] }) + across(CHEEK, BW - CHEEK, -20, { from: [0, 0] });
  for (const i of [0, 3, 6]) s += across(KX[i], KX[i + 1], -11, { from: [KNOB_Y - 8, KNOB_Y - 8] });
  // left: the whole, and front to back in the metal
  const fy = F.front_row.cap_y[0], hy = O.starts_at;
  s += down(0, H, -21, { from: [0, 0] }) + down(Y(B.metal_depth), Y(hy), -10, { from: [0, 0] }) + down(Y(hy), Y(ROW.cap_y[0]), -10, { from: [0, 0] }) + down(Y(ROW.cap_y[0]), Y(fy), -10, { from: [0, 0] });
  // right: the lines the switches, the knobs and the lights stand on, up from the front of the metal
  s += thin(BW, D, BW + 13, D) + text(BW + 14.5, D + 1.4, '0', { at: 'start' });
  for (const y of [EIGHT.y[0], WHEEL.y, EIGHT.y[1], ROW.switch_y, D - KNOB_Y, D - flat(F.strip.up_the_slope)]) s += thin(BW, Y(y), BW + 13, Y(y)) + text(BW + 14.5, Y(y) + 1.4, num(Math.round(y * 10) / 10), { at: 'start' });
  // below: the keys, the wheel, the eight
  const ny = Y(fy), [a, b] = F.front_row.naturals_x.map((x) => MID + x), low = Y(EIGHT.y[0] - EIGHT.h / 2);
  s += across(a, b, H + 10, { from: [ny, ny] }) + across(EIGHT.x[0], EIGHT.x[1], H + 10, { from: [low, low] }) + across(EIGHT.x[2], EIGHT.x[3], H + 10, { from: [low, low] });
  s += across(MID, wx, H + 20, { from: [H, wy] }) + across(wx, EIGHT.x[0], H + 20, { from: [wy, H + 10] });
  return view('From above', [-32, -37, BW + 74, H + 64], s);
}

// ---- from behind
const TOP = O.crest[1] + O.crest_round + B.ends_stand_proud, Z = (z) => -z - FOOT;
if (Math.abs(TOP + FOOT - B.height) > 0.06) throw new Error(`the ends reach ${TOP + FOOT} above the table, and the spec says ${B.height}`);
function behind() {
  const X = (x) => MID - x, metal = O.crest[1] + O.crest_round; let s = '';
  s += box(X(B.foot[0] / 2), Z(0), B.foot[0], FOOT, { fill: '#c9c9ce', r: 0.6 });
  s += box(CHEEK, Z(metal), B.metal_width, metal, { fill: '#ffffff', r: 0.3 });
  for (const x of [0, BW - CHEEK]) s += box(x, Z(TOP), CHEEK, TOP + B.ends_hang, { fill: END });
  const rowOne = Z(TOP) - 7, rowTwo = rowOne - 8;
  K.sockets.forEach((h, i) => {
    const x = X(h.x), y = Z(h.up), [w, t] = h.hole;
    s += t ? box(x - w / 2, y - t / 2, w, t, { fill: DARK, r: Math.min(1.8, t / 2.2) }) : round(x, y, w, DARK);
    s += line(x, y - 2, x, y + 2, { w: 0.15 }) + line(x - 2, y, x + 2, y, { w: 0.15 });
    const at = i % 2 ? rowTwo : rowOne;
    s += line(x, at + 1.4, x, y - (t || w) / 2, { w: 0.18, stroke: '#8a8a92' }) + text(x, at, h.label, { fill: INK, weight: 700, size: 3.8 });
    s += thin(x, y + (t || w) / 2, x, 6.5) + text(x, 11, num(Math.abs(h.x)), { size: 3.7 }) + text(x, 17, t ? by(w, t) : `ø ${num(w)}`, { size: 3.2, fill: INK }) + text(x, 23, num(h.up), { size: 3.2, fill: INK });
  });
  s += middle(MID, Z(TOP) - 2, MID, 5);
  [[11, 'from the middle', DIM], [17, 'hole', INK], [23, 'up from the metal', INK]].forEach(([y, w, c]) => { s += text(BW + 3, y, w, { at: 'start', size: 3.5, fill: c }); });
  s += down(Z(TOP), 0, -10, { from: [0, 0], says: num(B.height) });
  return view('From behind', [-32, rowTwo - 7, BW + 74, 27 - rowTwo + 8], s);
}

// ---- from the right
function right() {
  const X = (y) => 40 + y, P = ([y, z]) => `${f(X(y))} ${f(Z(z))}`, proud = B.ends_stand_proud, r = O.crest_round + proud, pts = [hoodAt(O.ends_line_from, proud), ...O.ends_line];
  let curve = '';                                                  // a smooth line through the points
  for (let i = 0; i < pts.length - 1; i++) { const p = pts[Math.max(0, i - 1)], a = pts[i], b = pts[i + 1], q = pts[Math.min(pts.length - 1, i + 2)]; curve += `C${P([a[0] + (b[0] - p[0]) / 6, a[1] + (b[1] - p[1]) / 6])} ${P([b[0] - (q[0] - a[0]) / 6, b[1] - (q[1] - a[1]) / 6])} ${P(b)}`; }
  const front = -B.ends_reach[0], back = B.metal_depth + B.ends_reach[1], under = -B.ends_hang, [rf, rb] = B.ends_corners, out = B.metal_depth + B.sockets_stand_out;
  const outline = `M${P([front + rf, under])}L${P([back - rb, under])}A${rb} ${rb} 0 0 0 ${P([back, under + rb])}L${P([O.crest[0] + r, O.crest[1]])}A${f(r)} ${f(r)} 0 0 0 ${P(hoodAt(O.length, proud))}L${P(pts[0])}${curve}L${P([front, under + rf])}A${rf} ${rf} 0 0 0 ${P([front + rf, under])}Z`;
  const jack = K.sockets.find((q) => q.id === 'left');
  let s = box(X(back - 1), Z(jack.up + K.nut / 2), out - back + 1, K.nut, { fill: '#e4e4e8', r: 0.4 }) + `<path d="${outline}" fill="${END}" stroke="${INK}" stroke-width="0.35"/>`;
  for (const y of B.feet_at) s += box(X(y) - B.foot[1] / 2, -FOOT + 0.02, B.foot[1], FOOT, { fill: '#c9c9ce', r: 0.6, w: 0.2 });
  for (const [y, z] of B.end_screws) s += round(X(y), Z(z), B.end_screw_holes[1], PAPER, 0.25) + round(X(y), Z(z), B.end_screw_holes[0], PAPER);
  // what stands behind the end, dashed: the tops of both rows
  const h = F.heights, dash = { w: 0.22, dash: '1.6 1' }, flat = (y0, y1, z) => line(X(y0), Z(z), X(y1), Z(z), dash);
  s += flat(...F.front_row.cap_y, h.front_naturals) + flat(...ROW.cap_y, h.back_naturals) + flat(F.front_row.cap_y[1] - KEY.sharp[1], F.front_row.cap_y[1], h.front_sharps) + flat(ROW.cap_y[1] - KEY.sharp[1], ROW.cap_y[1], h.back_sharps);
  s += across(X(front), X(back), 9, { from: [Z(1), 0] }) + down(Z(TOP), 0, X(172), { from: [X(O.crest[0]), X(back)], says: num(B.height) });
  s += across(X(B.metal_depth), X(out), 17, { from: [Z(under), Z(jack.up - K.nut / 2)], says: `${num(B.sockets_stand_out)}, the nuts of the sockets` });
  // the heights above the table, listed at the right with a line to each
  const list = [['Back sharps', h.back_sharps, ROW.cap_y[1] - 4], ['Back white keys', h.back_naturals, ROW.cap_y[0] + 6], ['Front sharps', h.front_sharps, F.front_row.cap_y[1] - 4], ['Front white keys', h.front_naturals, F.front_row.cap_y[0] + 6]];
  s += text(X(186), Z(38), 'Above the table, keys up', { at: 'start', size: 3.7, fill: INK, weight: 700 });
  list.forEach(([name, z], i) => { const y = Z(31 - i * 7.2); s += text(X(186), y, name, { at: 'start', size: 3.7, fill: INK }) + text(X(242), y, num(z + FOOT), { at: 'end', size: 3.7 }); });
  list.forEach(([, z, y]) => { s += text(X(y) - 3, Z(z) - 2, num(z + FOOT), { size: 3.4 }); });
  const e = hoodAt(10, proud + 6), g = hoodAt(34, proud + 6); s += text((X(e[0]) + X(g[0])) / 2, (Z(e[1]) + Z(g[1])) / 2, `${num(O.slope_degrees)}°`, {});
  return view('From the right', [5 - 10, Z(TOP) - 9, BW + 74, TOP + FOOT + 9 + 23], s);
}
const list = [['White key', by(KEY.white_front_width, LONG), by(LW, LL)], ['Sharp', by(...KEY.sharp), by(LW, KEY.sharp_line)], ['One of the eight', by(EIGHT.w, EIGHT.h), by(EW, EH)],
  ['Knob', `ø ${num(F.knobs.diameter)}, ${num(F.knobs.rise - O.face_top)} high`, ''], ['Wheel', `ø ${num(F.wheel.diameter)}`, ''], ['Window of the screen', by(WW, WH), ''], ['Lights along the crest', `${F.strip.lights}, ${num(F.strip.pitch)} apart`, '']];
shoot('sizes', `<h1>Sizes</h1><p class="u">Millimetres. One scale throughout.</p>${above()}
  <table><tr><th></th><th>across × front to back</th><th>its line of light</th></tr>${list.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</table>${behind()}${right()}
  <p class="foot">Every number is read from the spec. Someone qualified should check them before anything is made.</p>`, `
  body { background: ${PAPER}; color: ${INK}; } .u { font-size: 28px; color: #5b5b63; padding: 4px 48px 0; } h3 { padding: 44px 48px 10px; font-size: 34px; } .foot { font-size: 24px; line-height: 1.4; color: #5b5b63; padding: 34px 48px 48px; }
  table { border-collapse: collapse; margin: 0 48px; width: 904px; font-size: 24px; } th { text-align: left; font-weight: 500; color: #5b5b63; } th, td { padding: 9px 0; border-bottom: 1px solid #d8d6cd; } td + td { color: ${DIM}; }`);
