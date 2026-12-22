// The instrument from above, in mm, y down (y = 0 is the back edge, y = 156.5 the front edge), at the 3D model's sizes.
// A picture of the proposal (D-079 to D-092), not one of the spec's drawings.
const path = require('path'), fs = require('fs');
const REPO = process.env.REPO || path.resolve(__dirname, '../../..');
const { picture, PICTURE_CSS, checkFit } = require(path.join(REPO, 'drawings/picture.js'));
const f = (n) => (Math.round(n * 100) / 100).toString();
const D = 155, H = 156.5, BW = 262, MID = 131, W = 21, CHEEK = 5, TILT = Math.cos(18.5 * Math.PI / 180);
const COL = { drums: '#ff8c42', bass: '#ffd23f', chords: '#7bd88f', lead: '#4cc9f0', pad: '#b388ff', mic: '#ff7ac6', line: '#e9d8a6', rec: '#ff3b30', muted: '#8a8a94', gold: '#e0b85c' };
const Y = (y) => D - y;                                              // the model's y (from the front of the metal) to the picture's
const KX = [-113.45, -88.35, -63.25, -38.15, 38.15, 63.25, 88.35, 113.45].map((x) => MID + x);
const KNOB_Y = Y(104.2 + 23.7 * TILT);                               // the hood slopes, so everything on it looks a little shorter from above
const WHEEL = { x: MID + 42.5, y: 29, r: 20 };
const EIGHT = { x: [72.125, 87.375, 102.625, 117.875].map((x) => MID + x), y: [16.5, 41.5], w: 14.25, h: 24, names: [['Maj', 'Min', 'Sus', 'Dim'], ['M7', '7', '9', '6']] };
const colX = (c) => EIGHT.x[c];

const DEFS = `
<linearGradient id="gBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34343c"/><stop offset="0.03" stop-color="#1a1a1f"/><stop offset="1" stop-color="#141418"/></linearGradient>
<linearGradient id="gFace" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17161a"/><stop offset="0.5" stop-color="#0d0d10"/><stop offset="1" stop-color="#121216"/></linearGradient>
<linearGradient id="gEnd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffb07a"/><stop offset="0.16" stop-color="#ff6a26"/><stop offset="0.84" stop-color="#ff5a1f"/><stop offset="1" stop-color="#ffa066"/></linearGradient>
<linearGradient id="gKey" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25252b"/><stop offset="0.86" stop-color="#34343c"/><stop offset="1" stop-color="#44444e"/></linearGradient>
<linearGradient id="gPale" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8cfba"/><stop offset="0.82" stop-color="#ece3cf"/><stop offset="1" stop-color="#fbf5e8"/></linearGradient>
<linearGradient id="gPaleLit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7bd88f"/><stop offset="0.85" stop-color="#8fe5a1"/><stop offset="1" stop-color="#c3f5cd"/></linearGradient>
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
const BLACK = [[1 * W - 0.0733 * W, 1], [2 * W + 0.0733 * W, 3], [4 * W - 0.117 * W, 6], [5 * W, 8], [6 * W + 0.117 * W, 10]];

const arc = (cx, cy, r0, r1, a0, a1) => {      // a band from angle a0 to a1, clockwise from the top, in degrees
  const p = (r, a) => [cx + r * Math.sin(a * Math.PI / 180), cy - r * Math.cos(a * Math.PI / 180)];
  const big = a1 - a0 > 180 ? 1 : 0, [x0, y0] = p(r1, a0), [x1, y1] = p(r1, a1), [x2, y2] = p(r0, a1), [x3, y3] = p(r0, a0);
  return `M${f(x0)} ${f(y0)}A${r1} ${r1} 0 ${big} 1 ${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}A${r0} ${r0} 0 ${big} 0 ${f(x3)} ${f(y3)}Z`;
};

// The sixteen windows, in four groups of four: a wall 0.6 wide between two, 1.7 at each quarter.
const WINDOWS = Array.from({ length: 16 }, (_, i) => { const g = (w) => w / 2 / 11.15 * 180 / Math.PI; return [i * 22.5 + g(i % 4 ? 0.6 : 1.7), (i + 1) * 22.5 - g((i + 1) % 4 ? 0.6 : 1.7)]; });

// One knob, flat on the hood's face. slot: { kind, state: 'play' | 'muted' | 'empty' | 'hand', gone (windows of the sixteen, may be a fraction), red: true }
function ring(cx, slot) {
  const col = COL[slot.kind]; let s = '', glow = '';
  const halo = (op) => { const c = `<circle cx="${f(cx)}" cy="0" r="8.35" fill="none" stroke="${col}" stroke-width="0.9" opacity="${op}"/>`; s += c; glow += c; };
  if (slot.state === 'hand' || slot.state === 'muted') halo(1);
  if (slot.red) { WINDOWS.forEach(([a0, a1]) => { const w = arc(cx, 0, 10, 12.3, a0, a1); s += `<path d="${w}" fill="${COL.rec}"/>`; glow += `<path d="${w}" fill="${COL.rec}" opacity="0.7"/>`; }); return { s, glow }; }
  WINDOWS.forEach(([a0, a1], i) => {
    if (slot.state === 'empty' || slot.state === 'hand') { s += `<path d="${arc(cx, 0, 10, 12.3, a0, a1)}" fill="#1b1b20"/>`; return; }
    const full = arc(cx, 0, 10, 12.3, a0, a1), dim = slot.state === 'muted' ? 0.13 : 0.24;
    s += `<path d="${full}" fill="${col}" opacity="${dim}"/>`;
    if (slot.state === 'play' && i < slot.gone) { const b = arc(cx, 0, 10, 12.3, a0, a0 + (a1 - a0) * Math.min(1, slot.gone - i)); s += `<path d="${b}" fill="${col}"/>`; if (i + 1 >= slot.gone) glow += `<path d="${b}" fill="${col}"/>`; }
  });
  return { s, glow };
}
function brass(cx) {
  const y0 = KNOB_Y + 0.6, y1 = KNOB_Y + 1.7, ry = f(8 * TILT);
  let s = `<ellipse cx="${f(cx)}" cy="${f(y1 + 1.5)}" rx="8.6" ry="8.2" fill="#000" opacity="0.5"/>`;
  s += `<path d="M${f(cx - 8)} ${f(y0)}A8 ${ry} 0 0 1 ${f(cx + 8)} ${f(y0)}L${f(cx + 8)} ${f(y1)}A8 ${ry} 0 0 1 ${f(cx - 8)} ${f(y1)}Z" fill="url(#gSkirt)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="8" ry="${ry}" fill="url(#gBrass)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="7.65" ry="${f(7.65 * TILT)}" fill="none" stroke="#5b3f15" stroke-width="0.7" stroke-dasharray="0.4 0.4" opacity="0.8"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="6.9" ry="${f(6.9 * TILT)}" fill="url(#gBrass)" stroke="#fbe7b4" stroke-width="0.18" stroke-opacity="0.8"/>`;
  return s;
}

// keys: light(row, octave, pitch class) -> { col, op, glow } or null
function keyRow(yFront, nat, light, name) {
  let s = '', glow = '';
  for (let i = 0; i < nat; i++) {
    const x = CHEEK + i * W, l = light(name, Math.floor(i / 7), NAT_PC[i % 7]);
    s += `<rect x="${f(x + 0.35)}" y="${f(Y(yFront + 49))}" width="20.3" height="49" rx="0.9" fill="url(#gKey)" stroke="#0a0a0c" stroke-width="0.35"/>`;
    const line = (c, o, w) => `<rect x="${f(x + W / 2 - w / 2)}" y="${f(Y(yFront + 20.5))}" width="${w}" height="20.5" rx="0.4" fill="${c}" opacity="${o}"/>`;
    s += line('#8b8b95', 0.3, 2);
    if (l) { s += line(l.col, l.op, 2); if (l.glow) glow += line(l.col, l.glow, 3.2); }
  }
  for (let o = 0; o * 7 < nat; o++) for (const [c, pc] of BLACK) {
    const cx = o * 7 * W + c; if (Math.floor((cx + 0.01) / W) >= nat) continue;
    const l = light(name, o, pc), x = CHEEK + cx, on = l && l.glow;
    s += `<rect x="${f(x - 5.5)}" y="${f(Y(yFront + 49))}" width="11" height="24.5" rx="0.8" fill="#0b0b0e"/>`;
    s += `<rect x="${f(x - 4.25)}" y="${f(Y(yFront + 49))}" width="8.5" height="24.5" rx="1.2" fill="url(#${on ? 'gPaleLit' : 'gPale'})" stroke="#0a0a0c" stroke-width="0.25"/>`;
    s += `<rect x="${f(x - 3.1)}" y="${f(Y(yFront + 48.2))}" width="6.2" height="22.2" rx="1" fill="#fff" opacity="0.16"/>`;
    if (on) glow += `<rect x="${f(x - 4.25)}" y="${f(Y(yFront + 49))}" width="8.5" height="24.5" rx="1.2" fill="${l.col}" opacity="0.8"/>`;
  }
  return { s, glow };
}

function curls(cx, cy, n, r0, len, turn, w, op) {     // the gold lines of the 3D model, printed on the wheel and on the deck under it
  let d = '';
  for (let k = 0; k < n; k++) for (let j = 0; j <= 11; j++) {
    const i = j / 11, a = (k * 360 / n + turn * i * (1.3 - 0.3 * i)) * Math.PI / 180, r = r0 + len * i;
    d += `${j ? 'L' : 'M'}${f(cx + r * Math.cos(a))} ${f(cy - r * Math.sin(a))}`;
  }
  return `<path d="${d}" fill="none" stroke="${COL.gold}" stroke-width="${w}" opacity="${op}"/>`;
}
function wheel(st) {
  const cx = WHEEL.x, cy = Y(WHEEL.y), R = WHEEL.r, col = st.col || COL.chords; let s = '', glow = '';
  s += `<rect x="${f(cx - 21.25)}" y="${f(Y(53.5))}" width="42.5" height="49" rx="2.5" fill="#15151a" stroke="#33333c" stroke-width="0.35"/>`;
  s += `<circle cx="${cx}" cy="${f(cy + 0.9)}" r="${R + 0.4}" fill="#000" opacity="0.6"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="url(#gWheel)" stroke="#9aa1a9" stroke-width="0.4" stroke-opacity="0.75"/>`;
  s += curls(cx, cy, 48, 9, 5, 22, 0.4, 0.3) + curls(cx, cy, 24, 9, 10.4, -58, 0.5, 0.5);
  for (let j = 0; j < 24; j++) {
    const a = j * 15 * Math.PI / 180, l = st.light ? st.light(j) : (j < (st.pos || 9) ? { col, op: 1 } : null), x = cx + 15.8 * Math.sin(a), y = cy - 15.8 * Math.cos(a);
    s += `<circle cx="${f(x)}" cy="${f(y)}" r="1.15" fill="${l ? l.col : '#3c4149'}" opacity="${l ? l.op : 0.9}"/>`;
    if (l) glow += `<circle cx="${f(x)}" cy="${f(y)}" r="1.5" fill="${l.col}" opacity="0.8"/>`;
  }
  s += `<circle cx="${cx}" cy="${cy}" r="14.2" fill="url(#gDish)"/><circle cx="${cx}" cy="${cy}" r="8.4" fill="#0f0f13" opacity="0.55" stroke="${COL.gold}" stroke-width="0.35" stroke-opacity="0.7"/>`;
  for (const [y, word] of [[50.05, 'PUSH + TURN VOLUME'], [5.4, 'PUSH STOP']]) s += `<text x="${cx}" y="${f(Y(y))}" text-anchor="middle" font-size="2.15" class="print" style="fill:${COL.gold}">${word}</text>`;
  return { s, glow };
}

function eight(litSet) {
  let s = '', glow = '', words = '';
  EIGHT.names.forEach((row, r) => row.forEach((name, c) => {
    const x = colX(c) - EIGHT.w / 2, y = Y(EIGHT.y[r] + EIGHT.h / 2), on = litSet.has(name), box = `x="${f(x)}" y="${f(y)}" width="${EIGHT.w}" height="${EIGHT.h}" rx="1.2"`;
    s += `<rect ${box} fill="url(#${on ? 'gPaleLit' : 'gPale'})" stroke="#0a0a0c" stroke-width="0.25"/>`; if (on) glow += `<rect ${box} fill="${COL.chords}" opacity="0.6"/>`;
    words += `<text x="${f(colX(c))}" y="${f(r === 0 ? Y(7.1) : Y(47.15))}" text-anchor="middle" font-size="4.6" class="leg" style="fill:#2a2b30">${name}</text>`;
  }));
  for (const [c, word] of [[0, 'KEY'], [2, 'TEMPO']]) {       // marked by laser on the metal's front lip
    const xm = (colX(c) + colX(c + 1)) / 2;
    s += `<path d="M${f(xm - 7.6)} ${f(Y(2.7))}V${f(Y(3.4))}H${f(xm + 7.6)}V${f(Y(2.7))}" fill="none" stroke="#d9d7cf" stroke-width="0.3"/><text x="${f(xm)}" y="${f(Y(0.7))}" text-anchor="middle" font-size="2.15" class="print" style="fill:#e6e2d9">${word}</text>`;
  }
  return { s, glow, words };
}

const RAYS = fs.readFileSync(path.join(__dirname, 'sunburst.svg'), 'utf8').match(/ d="([^"]+)"/)[1];
let uid = 0;

// The whole face. st: { slots, bar, beat, light, wheel, types, scene }
function device(st) {
  let s = '', glow = '', hood = '', hglow = ''; const id = 'd' + (++uid);
  const add = (o) => { s += o.s; glow += o.glow; };
  s += `<rect x="-1" y="4" width="${BW + 2}" height="${H + 1}" rx="6" fill="#000" opacity="0.7" filter="url(#soft)"/>`;
  s += `<rect x="1" y="1" width="3" height="${H - 2}" fill="#ff5a1f" opacity="0.6" filter="url(#ends)"/><rect x="${BW - 4}" y="1" width="3" height="${H - 2}" fill="#ff5a1f" opacity="0.6" filter="url(#ends)"/>`;
  s += `<rect x="${CHEEK}" y="1" width="${BW - 2 * CHEEK}" height="154" fill="url(#gBody)"/>`;
  // the hood, lying back 18.5 degrees: x from the middle, y down its slope from the knobs' line
  hood += `<rect x="-125.8" y="-22.7" width="251.6" height="43.6" fill="url(#gFace)" stroke="#2d2d34" stroke-width="0.3"/>`;
  hood += `<clipPath id="${id}r"><path clip-rule="evenodd" d="M-125.3 -17.9H125.3V21.4H-125.3Z M-25.9 -19.6H25.9V19.6H-25.9Z ${KX.map((x) => { const u = x - MID; return `M${f(u - 13.1)} 0A13.1 13.1 0 1 0 ${f(u + 13.1)} 0A13.1 13.1 0 1 0 ${f(u - 13.1)} 0Z`; }).join('')}"/></clipPath>`;
  hood += `<g clip-path="url(#${id}r)"><path d="${RAYS}" transform="translate(-150,-40)" fill="${COL.gold}" opacity="0.85"/></g>`;
  const now = st.bar * 4 + st.beat;
  for (let i = 0; i < 64; i++) {
    const b = Math.floor(i / 4), x = -114.375 + b * 15.25 + (i % 4 - 1.5) * 3.4, isNow = i === now, trail = i < now && i >= now - 3;
    const c = `<circle cx="${f(x)}" cy="-19.7" r="${isNow ? 1.05 : 0.85}" fill="${isNow || trail ? '#ffffff' : '#4b4b55'}" opacity="${isNow ? 1 : trail ? 0.35 + 0.18 * (i - now + 3) : 1}"/>`;
    hood += c; if (isNow || trail) hglow += c;
  }
  st.slots.forEach((sl, i) => { const o = ring(KX[i] - MID, sl); hood += o.s; hglow += o.glow; });
  hood += `<rect x="-24.7" y="-18.5" width="49.4" height="37" rx="0.4" fill="#050507"/>` + picture(0, 0, st.scene);
  const lay = (g) => `<g transform="translate(${MID},${f(KNOB_Y)}) scale(1,${TILT.toFixed(4)})">${g}</g>`;
  s += `${lay(hood)}<g filter="url(#glow)" opacity="0.85">${lay(hglow)}</g>` + KX.map(brass).join('');
  add(keyRow(4.5, 7, st.light, 'front'));
  add(keyRow(54.5, 12, st.light, 'back'));
  add(wheel(st.wheel || {}));
  const e = eight(new Set(st.types || [])); add(e);
  for (const x of [0, BW - CHEEK]) s += `<rect x="${x}" y="0" width="${CHEEK}" height="${H}" rx="1.2" fill="url(#gEnd)"/>`;
  return `${s}<g filter="url(#glow)" opacity="0.85">${glow}</g>${e.words}`;
}

module.exports = { device, arc, DEFS, CSS, COL, D, H, BW, W, CHEEK, Y, KX, KNOB_Y, WHEEL, EIGHT, colX, f, checkFit };
