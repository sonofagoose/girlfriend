// The instrument from above, in mm, y down: y = 0 is the back edge. Where everything is, how big it is and what
// colour it lights come from the spec: [face], [body], [knobs], [strip], [screen] and [colours].
const path = require('path'), fs = require('fs');
const { SPEC, PANEL, picture, PICTURE_CSS, checkFit } = require('./picture.js');
const f = (n) => (Math.round(n * 100) / 100).toString();
const { body: B, face: F, colours: C } = SPEC;
const BW = B.width, H = B.depth, MID = BW / 2, CHEEK = B.end_thickness, TILT = Math.cos(B.hood_slope_degrees * Math.PI / 180);
const FRONT = B.ends_reach[0], D = H - FRONT;                        // the ends reach a little in front of the metal
const Y = (y) => D - y;                                              // from the spec's y (from the front of the metal) to the picture's
const W = SPEC.keys.white_pitch, KEY_W = SPEC.keys.white_front_width, [SHARP_W, SHARP_L] = SPEC.keys.sharp;
const COL = { ...Object.fromEntries(Object.entries(C).filter(([, v]) => /^#/.test(v))), gold: '#e0b85c' };
const KX = F.knobs.x.map((x) => MID + x), KNOB_R = F.knobs.diameter / 2, [RING0, RING1] = SPEC.knobs.ring_from_centre;
const KNOB_Y = Y(B.hood_front_edge[0] + F.knobs.up_the_slope * TILT); // the hood slopes, so everything on it looks a little shorter from above
const WHEEL = { x: MID + F.wheel.centre[0], y: F.wheel.centre[1], r: F.wheel.diameter / 2 };
const EIGHT = { x: F.eight.columns_x.map((x) => MID + x), y: F.eight.rows_y, w: F.eight.cap[0], h: F.eight.cap[1], names: [F.eight.near_row, F.eight.far_row] };
const colX = (c) => EIGHT.x[c];
const METRE = Object.fromEntries(SPEC.strip.metres.map((m) => [m.metre, m]));

// The strip's lights: one light a beat, and a light left dark is the bar line. Each is dark, dim, accent, trail, now or keep.
function stripLights({ metre = '4/4', bar = 0, beat = 0, keep = null }) {
  const m = METRE[metre], n = F.strip.lights, out = [];
  for (let b = 0; b < m.bars; b++) {
    m.bar.forEach((v, k) => out.push({ on: keep && b >= keep[0] && b < keep[1] ? 'keep' : v === 2 ? 'accent' : 'dim', beat: [b, k] }));
    out.push({ on: 'dark' });
  }
  while (out.length < n) out.push({ on: 'dark' });
  if (out.length !== n) throw new Error(`${metre}: ${out.length} lights where the strip has ${n}`);
  const beats = out.filter((l) => l.beat), at = beats.findIndex((l) => l.beat[0] === bar && l.beat[1] === beat);
  beats.forEach((l, i) => { if (i === at) l.on = 'now'; else if (i < at && i >= at - 3 && l.on !== 'keep') { l.on = 'trail'; l.age = at - i; } });
  return out;
}

const DEFS = `
<linearGradient id="gBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34343c"/><stop offset="0.03" stop-color="#1a1a1f"/><stop offset="1" stop-color="#141418"/></linearGradient>
<linearGradient id="gFace" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17161a"/><stop offset="0.5" stop-color="#0d0d10"/><stop offset="1" stop-color="#121216"/></linearGradient>
<linearGradient id="gEnd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffb07a"/><stop offset="0.16" stop-color="#ff6a26"/><stop offset="0.84" stop-color="#ff5a1f"/><stop offset="1" stop-color="#ffa066"/></linearGradient>
<linearGradient id="gKey" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25252b"/><stop offset="0.86" stop-color="#34343c"/><stop offset="1" stop-color="#44444e"/></linearGradient>
<linearGradient id="gPale" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8cfba"/><stop offset="0.82" stop-color="#ece3cf"/><stop offset="1" stop-color="#fbf5e8"/></linearGradient>
<linearGradient id="gPaleLit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${COL.chords}"/><stop offset="0.85" stop-color="#8fe5a1"/><stop offset="1" stop-color="#c3f5cd"/></linearGradient>
<radialGradient id="gBrass" cx="0.38" cy="0.28" r="0.85"><stop offset="0" stop-color="#f7dc9a"/><stop offset="0.35" stop-color="#d9b25f"/><stop offset="0.8" stop-color="#a87d34"/><stop offset="1" stop-color="#8a6426"/></radialGradient>
<linearGradient id="gSkirt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6d4d1b"/><stop offset="0.3" stop-color="#d6ae5c"/><stop offset="0.55" stop-color="#9a7230"/><stop offset="1" stop-color="#5b3f15"/></linearGradient>
<radialGradient id="gWheel" cx="0.36" cy="0.26" r="0.95"><stop offset="0" stop-color="#5a6067" stop-opacity="0.95"/><stop offset="0.5" stop-color="#2c2f35" stop-opacity="0.95"/><stop offset="1" stop-color="#1a1b20" stop-opacity="0.95"/></radialGradient>
<radialGradient id="gDish" cx="0.62" cy="0.72" r="0.9"><stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="0.6" stop-color="#ffffff" stop-opacity="0.03"/><stop offset="1" stop-color="#000000" stop-opacity="0.18"/></radialGradient>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="ends" x="-300%" y="-20%" width="700%" height="140%"><feGaussianBlur stdDeviation="3.2"/></filter>`;

const CSS = `${PICTURE_CSS}
  .leg { font-family: Inter, sans-serif; font-weight: 700; }
  .print { font-family: Inter, sans-serif; font-weight: 700; letter-spacing: 0.2px; }`;

const NAT_PC = [0, 2, 4, 5, 7, 9, 11];
const SHARP_PC = [1, 3, 6, 8, 10];

const arc = (cx, cy, r0, r1, a0, a1) => {      // a band from angle a0 to a1, clockwise from the top, in degrees
  const p = (r, a) => [cx + r * Math.sin(a * Math.PI / 180), cy - r * Math.cos(a * Math.PI / 180)];
  const big = a1 - a0 > 180 ? 1 : 0, [x0, y0] = p(r1, a0), [x1, y1] = p(r1, a1), [x2, y2] = p(r0, a1), [x3, y3] = p(r0, a0);
  return `M${f(x0)} ${f(y0)}A${r1} ${r1} 0 ${big} 1 ${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}A${r0} ${r0} 0 ${big} 0 ${f(x3)} ${f(y3)}Z`;
};

// The sixteen windows, in four groups of four: a wall 0.6 wide between two, 1.7 at each quarter.
const WINDOWS = Array.from({ length: 16 }, (_, i) => { const g = (w) => w / (RING0 + RING1) * 180 / Math.PI; return [i * 22.5 + g(i % 4 ? 0.6 : 1.7), (i + 1) * 22.5 - g((i + 1) % 4 ? 0.6 : 1.7)]; });

// One knob's ring, flat on the hood's face. slot: { kind, state: 'play' | 'muted' | 'empty' | 'hand', gone (windows of the sixteen,
// may be a fraction), red: true when a click will keep }
function ring(cx, slot) {
  const col = COL[slot.kind]; let s = '', glow = '';
  const halo = (op) => { const c = `<circle cx="${f(cx)}" cy="0" r="8.35" fill="none" stroke="${col}" stroke-width="0.9" opacity="${op}"/>`; s += c; glow += c; };
  if (slot.state === 'hand' || slot.state === 'muted') halo(1);
  if (slot.red) { WINDOWS.forEach(([a0, a1]) => { const w = arc(cx, 0, RING0, RING1, a0, a1); s += `<path d="${w}" fill="${COL.keep}"/>`; glow += `<path d="${w}" fill="${COL.keep}" opacity="0.7"/>`; }); return { s, glow }; }
  WINDOWS.forEach(([a0, a1], i) => {
    if (slot.state === 'empty' || slot.state === 'hand') { s += `<path d="${arc(cx, 0, RING0, RING1, a0, a1)}" fill="#1b1b20"/>`; return; }
    const full = arc(cx, 0, RING0, RING1, a0, a1), dim = slot.state === 'muted' ? 0.13 : 0.24;
    s += `<path d="${full}" fill="${col}" opacity="${dim}"/>`;
    if (slot.state === 'play' && i < slot.gone) { const b = arc(cx, 0, RING0, RING1, a0, a0 + (a1 - a0) * Math.min(1, slot.gone - i)); s += `<path d="${b}" fill="${col}"/>`; if (i + 1 >= slot.gone) glow += `<path d="${b}" fill="${col}"/>`; }
  });
  return { s, glow };
}
function brass(cx) {
  const y0 = KNOB_Y + 0.6, y1 = KNOB_Y + 1.7, R = KNOB_R, ry = f(R * TILT);
  let s = `<ellipse cx="${f(cx)}" cy="${f(y1 + 1.5)}" rx="8.6" ry="8.2" fill="#000" opacity="0.5"/>`;
  s += `<path d="M${f(cx - R)} ${f(y0)}A${R} ${ry} 0 0 1 ${f(cx + R)} ${f(y0)}L${f(cx + R)} ${f(y1)}A${R} ${ry} 0 0 1 ${f(cx - R)} ${f(y1)}Z" fill="url(#gSkirt)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="${R}" ry="${ry}" fill="url(#gBrass)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="7.65" ry="${f(7.65 * TILT)}" fill="none" stroke="#5b3f15" stroke-width="0.7" stroke-dasharray="0.4 0.4" opacity="0.8"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="6.9" ry="${f(6.9 * TILT)}" fill="url(#gBrass)" stroke="#fbe7b4" stroke-width="0.18" stroke-opacity="0.8"/>`;
  return s;
}

// One row of keys. row: [face.front_row] or [face.back_row]; light(row name, octave, pitch class) -> { col, op, glow } or null
function keyRow(row, light, name) {
  let s = '', glow = ''; const [y0, y1] = row.cap_y;
  row.naturals_x.forEach((nx, i) => {
    const x = MID + nx, l = light(name, Math.floor(i / 7), NAT_PC[i % 7]);
    s += `<rect x="${f(x - KEY_W / 2)}" y="${f(Y(y1))}" width="${KEY_W}" height="${f(y1 - y0)}" rx="0.9" fill="url(#gKey)" stroke="#0a0a0c" stroke-width="0.35"/>`;
    const line = (c, o, w) => `<rect x="${f(x - w / 2)}" y="${f(Y(y0 + 20.5))}" width="${w}" height="20.5" rx="0.4" fill="${c}" opacity="${o}"/>`;
    s += line('#8b8b95', 0.3, 2);
    if (l) { s += line(l.col, l.op, 2); if (l.glow) glow += line(l.col, l.glow, 3.2); }
  });
  row.sharps_x.forEach((sx, i) => {
    const x = MID + sx, l = light(name, Math.floor(i / 5), SHARP_PC[i % 5]), on = l && l.glow, box = `x="${f(x - SHARP_W / 2)}" y="${f(Y(y1))}" width="${SHARP_W}" height="${SHARP_L}" rx="1.2"`;
    s += `<rect x="${f(x - SHARP_W / 2 - 1.25)}" y="${f(Y(y1))}" width="${SHARP_W + 2.5}" height="${SHARP_L}" rx="0.8" fill="#0b0b0e"/>`;
    s += `<rect ${box} fill="url(#gPale)" stroke="#0a0a0c" stroke-width="0.25"/>` + (l ? `<rect ${box} fill="${l.col}" opacity="${on ? 0.92 : l.op * 0.9}"/>` : '');
    s += `<rect x="${f(x - SHARP_W / 2 + 1.15)}" y="${f(Y(y1 - 0.8))}" width="${f(SHARP_W - 2.3)}" height="${f(SHARP_L - 2.3)}" rx="1" fill="#fff" opacity="0.16"/>`;
    if (on) glow += `<rect ${box} fill="${l.col}" opacity="0.8"/>`;
  });
  return { s, glow };
}

function curls(cx, cy, n, r0, len, turn, w, op) {     // the gold lines printed on the wheel and on the deck under it
  let d = '';
  for (let k = 0; k < n; k++) for (let j = 0; j <= 11; j++) {
    const i = j / 11, a = (k * 360 / n + turn * i * (1.3 - 0.3 * i)) * Math.PI / 180, r = r0 + len * i;
    d += `${j ? 'L' : 'M'}${f(cx + r * Math.cos(a))} ${f(cy - r * Math.sin(a))}`;
  }
  return `<path d="${d}" fill="none" stroke="${COL.gold}" stroke-width="${w}" opacity="${op}"/>`;
}
function wheel(st) {
  const cx = WHEEL.x, cy = Y(WHEEL.y), R = WHEEL.r, col = st.col || COL.chords; let s = '', glow = '';
  const [dw, dh] = F.wheel.deck, deckFar = WHEEL.y + dh / 2, deckNear = WHEEL.y - dh / 2;
  s += `<rect x="${f(cx - dw / 2)}" y="${f(Y(deckFar))}" width="${dw}" height="${dh}" rx="2.5" fill="#15151a" stroke="#33333c" stroke-width="0.35"/>`;
  s += `<circle cx="${cx}" cy="${f(cy + 0.9)}" r="${R + 0.4}" fill="#000" opacity="0.6"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="url(#gWheel)" stroke="#9aa1a9" stroke-width="0.4" stroke-opacity="0.75"/>`;
  s += curls(cx, cy, 48, 9, 5, 22, 0.4, 0.3) + curls(cx, cy, 24, 9, 10.4, -58, 0.5, 0.5);
  for (let j = 0; j < SPEC.wheel.lights; j++) {
    const a = j * 2 * Math.PI / SPEC.wheel.lights, l = st.light ? st.light(j) : (j < (st.pos ?? 9) ? { col, op: 1 } : null), x = cx + 15.8 * Math.sin(a), y = cy - 15.8 * Math.cos(a);
    s += `<circle cx="${f(x)}" cy="${f(y)}" r="1.15" fill="${l ? l.col : '#3c4149'}" opacity="${l ? l.op : 0.9}"/>`;
    if (l) glow += `<circle cx="${f(x)}" cy="${f(y)}" r="1.5" fill="${l.col}" opacity="0.8"/>`;
  }
  s += `<circle cx="${cx}" cy="${cy}" r="14.2" fill="url(#gDish)"/><circle cx="${cx}" cy="${cy}" r="8.4" fill="#0f0f13" opacity="0.55" stroke="${COL.gold}" stroke-width="0.35" stroke-opacity="0.7"/>`;
  for (const [y, word] of [[deckFar - 3.45, F.wheel.printed[0]], [deckNear + 0.9, F.wheel.printed[1]]]) s += `<text x="${cx}" y="${f(Y(y))}" text-anchor="middle" font-size="2.15" class="print" style="fill:${COL.gold}">${word}</text>`;
  return { s, glow };
}

// The eight. lit: names lit in the chords' colour, or a function of a key's number, 1 to 8 as they are read, far row first; with a
// function the unlit ones are drawn darker, as they look beside lit ones
function eight(lit) {
  let s = '', glow = '', words = '';
  EIGHT.names.forEach((row, r) => row.forEach((name, c) => {
    const l = typeof lit === 'function' ? lit(c + (r ? 1 : 5)) : lit.has(name) ? { col: COL.chords, op: 1 } : null;
    const x = colX(c) - EIGHT.w / 2, y = Y(EIGHT.y[r] + EIGHT.h / 2), box = `x="${f(x)}" y="${f(y)}" width="${EIGHT.w}" height="${EIGHT.h}" rx="1.2"`;
    s += `<rect ${box} fill="url(#gPale)" stroke="#0a0a0c" stroke-width="0.25"/>`;
    if (!l && typeof lit === 'function') s += `<rect ${box} fill="#0b0b0d" opacity="0.6"/>`;
    if (l) { s += `<rect ${box} fill="${l.col}" opacity="${l.op}"/>` + (l.now ? `<rect ${box} fill="none" stroke="#ffffff" stroke-width="0.7"/>` : ''); glow += `<rect ${box} fill="${l.col}" opacity="${f(l.op * 0.6)}"/>`; }
    words += `<text x="${f(colX(c))}" y="${f(r === 0 ? Y(EIGHT.y[0] - 9.4) : Y(EIGHT.y[1] + 5.65))}" text-anchor="middle" font-size="4.6" class="leg" style="fill:#2a2b30">${name}</text>`;
  }));
  for (const mark of F.eight.printed_on_the_lip) {            // marked by laser on the metal's front lip: 'KEY under Maj and Min'
    const [, word, a, b] = /^(\S+) under (\S+) and (\S+)$/.exec(mark), xm = (colX(F.eight.near_row.indexOf(a)) + colX(F.eight.near_row.indexOf(b))) / 2;
    s += `<path d="M${f(xm - 7.6)} ${f(Y(2.7))}V${f(Y(3.4))}H${f(xm + 7.6)}V${f(Y(2.7))}" fill="none" stroke="#d9d7cf" stroke-width="0.3"/><text x="${f(xm)}" y="${f(Y(0.7))}" text-anchor="middle" font-size="2.15" class="print" style="fill:#e6e2d9">${word}</text>`;
  }
  return { s, glow, words };
}

const RAYS = fs.readFileSync(path.join(__dirname, '..', '..', 'model', 'source', 'sunburst.svg.txt'), 'utf8').match(/ d="([^"]+)"/)[1];
let uid = 0;

// The whole face. st: { slots (the eight knobs), strip: { metre, bar, beat, keep }, light, wheel, eight (names, or a function), scene }
function device(st) {
  let s = '', glow = '', hood = '', hglow = ''; const id = 'd' + (++uid);
  const add = (o) => { s += o.s; glow += o.glow; };
  s += `<rect x="-1" y="4" width="${BW + 2}" height="${H + 1}" rx="6" fill="#000" opacity="0.7" filter="url(#soft)"/>`;
  s += `<rect x="1" y="1" width="3" height="${H - 2}" fill="#ff5a1f" opacity="0.6" filter="url(#ends)"/><rect x="${BW - 4}" y="1" width="3" height="${H - 2}" fill="#ff5a1f" opacity="0.6" filter="url(#ends)"/>`;
  s += `<rect x="${CHEEK}" y="1" width="${B.metal_width}" height="${B.metal_depth}" fill="url(#gBody)"/>`;
  // the hood, lying back: x from the middle, y down its slope from the knobs' line
  hood += `<rect x="-125.8" y="-22.7" width="251.6" height="43.6" fill="url(#gFace)" stroke="#2d2d34" stroke-width="0.3"/>`;
  hood += `<clipPath id="${id}r"><path clip-rule="evenodd" d="M-125.3 -17.9H125.3V21.4H-125.3Z M-25.9 -19.6H25.9V19.6H-25.9Z ${KX.map((x) => { const u = x - MID; return `M${f(u - 13.1)} 0A13.1 13.1 0 1 0 ${f(u + 13.1)} 0A13.1 13.1 0 1 0 ${f(u - 13.1)} 0Z`; }).join('')}"/></clipPath>`;
  hood += `<g clip-path="url(#${id}r)"><path d="${RAYS}" transform="translate(-150,-40)" fill="${COL.gold}" opacity="0.85"/></g>`;
  const LOOK = { dim: ['#6f6f7a', 0.85, 1], accent: ['#c9c9d2', 0.85, 1], dark: ['#26262c', 0.7, 1], keep: [COL.keep, 0.95, 1], now: [COL.now, 1.1, 1] };
  stripLights(st.strip || {}).forEach((l, i) => {
    const x = F.strip.first_x + i * (F.strip.last_x - F.strip.first_x) / (F.strip.lights - 1), [col, rad, op] = l.on === 'trail' ? [COL.now, 0.9, 0.8 - 0.2 * l.age] : LOOK[l.on];
    const c = `<circle cx="${f(x)}" cy="${f(F.knobs.up_the_slope - F.strip.up_the_slope)}" r="${rad}" fill="${col}" opacity="${f(op)}"/>`;
    hood += c; if (/now|trail|keep/.test(l.on)) hglow += c;
  });
  st.slots.forEach((sl, i) => { const o = ring(KX[i] - MID, sl); hood += o.s; hglow += o.glow; });
  const [sw, sh] = F.screen.window;
  hood += `<rect x="${f(F.screen.centre_x - sw / 2)}" y="${f(-sh / 2)}" width="${sw}" height="${sh}" rx="0.4" fill="#050507"/>` + picture(F.screen.centre_x, 0, st.scene);
  const lay = (g) => `<g transform="translate(${MID},${f(KNOB_Y)}) scale(1,${TILT.toFixed(4)})">${g}</g>`;
  s += `${lay(hood)}<g filter="url(#glow)" opacity="0.85">${lay(hglow)}</g>` + KX.map(brass).join('');
  add(keyRow(F.front_row, st.light, 'front'));
  add(keyRow(F.back_row, st.light, 'back'));
  add(wheel(st.wheel || {}));
  const e = eight(typeof st.eight === 'function' ? st.eight : new Set(st.eight || [])); add(e);
  for (const x of [0, BW - CHEEK]) s += `<rect x="${x}" y="0" width="${CHEEK}" height="${H}" rx="1.2" fill="url(#gEnd)"/>`;
  return `${s}<g filter="url(#glow)" opacity="0.85">${glow}</g>${e.words}`;
}

module.exports = { SPEC, device, arc, stripLights, DEFS, CSS, COL, D, H, BW, MID, W, CHEEK, Y, KX, KNOB_Y, TILT, PANEL, WHEEL, EIGHT, METRE, colX, f, checkFit };
