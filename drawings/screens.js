// Renders drawings/screen-options.png from spec/instrument.toml: the options of the open decision about the
// screen's shape, each at true size in the hood, all showing the same thing (C/E, IV in G, first inversion).
// Usage: DSF=2 node drawings/screens.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const { barLights } = require('./hood.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const D = decision(SPEC, 'D-030');
const BW = SPEC.body.width, CHEEK = SPEC.body.cheek, HOOD = SPEC.hood.depth + SPEC.body.back_wall;
const TR = {};
for (const t of SPEC.tracks.list) TR[t.id] = t.colour;
TR.master = SPEC.tracks.master.colour;
const LEVEL = { drums: 0.78, bass: 0.62, chords: 0.7, lead: 0.55, pad: 0, mic: 0.5, line: 0.66, master: 0.72 };
const FIFTHS = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯', 'D♭', 'A♭', 'E♭', 'B♭', 'F'];
const WEDGE = { F: '#ff7f86', C: '#ff9e6b', G: '#ffd35c' };   // the key's IV, I, V lit at the top, as in the owner's app

// A staff. step 0 is the bottom line; each step is half a space.
function staff(x, cy, width, sp, clef, notes, sharps) {
  let s = '';
  const yOf = (step) => cy + 2 * sp - step * sp / 2;
  for (let i = 0; i < 5; i++) s += `<line x1="${f(x)}" y1="${f(yOf(2 * i))}" x2="${f(x + width)}" y2="${f(yOf(2 * i))}" stroke="#cfcfd6" stroke-width="${f(sp * 0.09)}"/>`;
  const glyph = clef === 'treble' ? '\u{1D11E}' : '\u{1D122}';
  const clefY = clef === 'treble' ? yOf(2) + sp * 0.02 : yOf(6) + sp * 0.02;
  s += `<text x="${f(x + sp * 0.15)}" y="${f(clefY)}" class="mus" font-size="${f(sp * 4.0)}" fill="#ececf2">${glyph}</text>`;
  let kx = x + sp * 3.1;
  for (const st of sharps) { s += `<text x="${f(kx)}" y="${f(yOf(st) + sp * 0.75)}" class="mus" font-size="${f(sp * 2.3)}" fill="#ececf2">♯</text>`; kx += sp * 1.0; }
  const nx = x + width * 0.66;
  for (const st of notes) {
    for (let l = -2; l >= st; l -= 2) s += `<line x1="${f(nx - sp * 1.0)}" y1="${f(yOf(l))}" x2="${f(nx + sp * 1.0)}" y2="${f(yOf(l))}" stroke="#cfcfd6" stroke-width="${f(sp * 0.09)}"/>`;
    s += `<ellipse cx="${f(nx)}" cy="${f(yOf(st))}" rx="${f(sp * 0.68)}" ry="${f(sp * 0.48)}" fill="none" stroke="#ffffff" stroke-width="${f(sp * 0.2)}" transform="rotate(-18 ${f(nx)} ${f(yOf(st))})"/>`;
  }
  return s;
}

function hood(ox, oy, depth, half) {
  let s = '', glow = '';
  s += `<rect x="${f(ox + CHEEK - 3)}" y="${f(oy)}" width="${f(BW - 2 * (CHEEK - 3))}" height="${f(depth)}" rx="3.5" fill="#1c1c23" stroke="#3a3a44" stroke-width="0.4"/>`;
  for (const el of barLights(SPEC.hood.bar_indicator.current, CHEEK + 1.5, BW - CHEEK - 1.5, { bar: 5, beat: 1 })) {
    const shape = el.kind === 'dot' ? `<circle cx="${f(ox + el.x)}" cy="${f(oy + 2.9)}" r="${f(el.r)}" fill="${el.col}" opacity="${el.op}"/>`
      : `<line x1="${f(ox + el.x0)}" y1="${f(oy + 2.9)}" x2="${f(ox + el.x1)}" y2="${f(oy + 2.9)}" stroke="${el.col}" stroke-width="${el.w}" opacity="${el.op}"/>`;
    s += shape; if (el.glow) glow += shape;
  }
  const cxC = BW / 2, ky = oy + depth / 2 + 1.5;
  const zoneL = [CHEEK, cxC - half], zoneR = [cxC + half, BW - CHEEK];
  const centres = [];
  for (let i = 0; i < 4; i++) centres.push(zoneL[0] + (zoneL[1] - zoneL[0]) * (i + 0.5) / 4);
  for (let i = 0; i < 4; i++) centres.push(zoneR[0] + (zoneR[1] - zoneR[0]) * (i + 0.5) / 4);
  SPEC.hood.knobs.order.forEach((id, i) => {
    const cx = ox + centres[i];
    for (let j = 0; j < 15; j++) {
      const th = (225 - j * (270 / 14)) * Math.PI / 180;
      const on = j <= Math.round(LEVEL[id] * 14) && LEVEL[id] > 0;
      s += `<circle cx="${f(cx + 11 * Math.cos(th))}" cy="${f(ky - 11 * Math.sin(th))}" r="0.95" fill="${on ? TR[id] : '#2a2a33'}"/>`;
    }
    s += `<circle cx="${f(cx)}" cy="${f(ky)}" r="8" fill="#23232b" stroke="#8c8c96" stroke-width="0.5"/>`;
  });
  return { s, glow, cx: ox + cxC, cy: ky, pitch: (zoneL[1] - zoneL[0]) / 4 };
}

function roundScreen(cx, cy, rRing, rScreen) {
  let s = `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(rRing)}" fill="#2a2a33" stroke="#8c8c96" stroke-width="0.6"/>`;
  const rLab = (rRing + rScreen) / 2, fs = (rRing - rScreen) * 0.62;
  FIFTHS.forEach((k, i) => {
    const a = i / 12 * 2 * Math.PI, x = cx + rLab * Math.sin(a), y = cy - rLab * Math.cos(a);
    const lit = WEDGE[k];
    if (lit) {
      const a0 = (i - 0.5) / 12 * 2 * Math.PI, a1 = (i + 0.5) / 12 * 2 * Math.PI;
      const p = (r, t) => `${f(cx + r * Math.sin(t))},${f(cy - r * Math.cos(t))}`;
      s += `<path d="M ${p(rScreen + 0.3, a0)} L ${p(rRing - 0.3, a0)} A ${rRing - 0.3} ${rRing - 0.3} 0 0 1 ${p(rRing - 0.3, a1)} L ${p(rScreen + 0.3, a1)} A ${rScreen + 0.3} ${rScreen + 0.3} 0 0 0 ${p(rScreen + 0.3, a0)} Z" fill="${lit}" opacity="0.9"/>`;
    }
    s += `<text x="${f(x)}" y="${f(y + fs * 0.36)}" text-anchor="middle" font-size="${f(fs)}" class="ring" fill="${lit ? '#1b1b20' : '#9a9aa4'}">${esc(k)}</text>`;
  });
  s += `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(rScreen)}" fill="#050507"/>`;
  const sp = rScreen * 0.072, w = rScreen * 1.45;
  s += staff(cx - w / 2, cy + rScreen * 0.02, w, sp, 'treble', [0, 2, 5], [8]);
  s += `<text x="${f(cx)}" y="${f(cy - rScreen * 0.42)}" text-anchor="middle" font-size="${f(rScreen * 0.26)}" class="scr">C/E</text>`;
  s += `<text x="${f(cx)}" y="${f(cy + rScreen * 0.55)}" text-anchor="middle" font-size="${f(rScreen * 0.13)}" class="scrs">IV6 in G · inversion 1</text>`;
  return s;
}

function rectScreen(cx, cy, w, h) {
  let s = `<rect x="${f(cx - w / 2)}" y="${f(cy - h / 2)}" width="${f(w)}" height="${f(h)}" rx="2.2" fill="#050507" stroke="#8c8c96" stroke-width="0.6"/>`;
  s += `<text x="${f(cx - w / 2 + 2.4)}" y="${f(cy - h / 2 + 6.2)}" font-size="5.4" class="scr">C/E</text>`;
  s += `<text x="${f(cx + w / 2 - 2.4)}" y="${f(cy - h / 2 + 5.8)}" text-anchor="end" font-size="2.7" class="scrs">IV6 in G · inversion 1</text>`;
  const sp = 1.45, sw = w - 5;
  s += staff(cx - sw / 2, cy - 1.2, sw, sp, 'treble', [0, 2, 5], [8]);
  s += staff(cx - sw / 2, cy + 8.4, sw, sp, 'bass', [3], [6]);
  s += `<text x="${f(cx - w / 2 + 2.4)}" y="${f(cy + h / 2 - 1.8)}" font-size="2.3" class="scrs">back row above, front row below</text>`;
  return s;
}

(async () => {
  const W = 300, ox = (W - BW) / 2;
  let y = 30, body = '', glow = '';
  // the owner's app, for scale
  body += `<circle cx="${f(ox + 14)}" cy="${f(y - 2)}" r="10" fill="#050507" stroke="#9a988f" stroke-width="0.4" stroke-dasharray="1.2 1"/>`;
  body += staff(ox + 14 - 7.2, y - 2.6, 14.4, 0.72, 'treble', [0, 2, 5], [8]);
  body += `<text x="${f(ox + 28)}" y="${f(y - 3)}" class="lab">For scale: your app's staff circle, about 20 mm across (estimated from your screenshots),</text>`;
  body += `<text x="${f(ox + 28)}" y="${f(y + 2.6)}" class="lab">drawn here at true size like everything below.</text>`;
  y += 20;
  for (const o of D.options) {
    const depth = o.id === 'C' ? HOOD + 8 : HOOD;
    const half = o.id === 'C' ? 25 : o.id === 'B' ? 23 : 21.5;
    const mark = o.id === D.recommendation ? ` (${D.recommendation_by}'s pick)` : '';
    body += `<text x="${f(ox)}" y="${f(y)}" class="sub">${esc(o.id)}${esc(mark)}</text>`;
    const hd = hood(ox, y + 3, depth, half);
    body += hd.s; glow += hd.glow;
    if (o.id === 'A') body += roundScreen(hd.cx, hd.cy, 19, 15.2);
    if (o.id === 'C') body += roundScreen(hd.cx, hd.cy, 23, 19);
    if (o.id === 'B') body += rectScreen(hd.cx, hd.cy, 43, 36);
    let ly = y + 3 + depth + 7;
    for (const [label, text] of [['', o.what], ['For the hand and eye', o.human], ['Cost', o.cost], ['Elegance', o.elegance]]) {
      for (const line of wrap(label ? `${label}: ${text}` : text, 110)) { body += `<text x="${f(ox)}" y="${f(ly)}" class="${label ? 'lab' : 'labw'}">${esc(line)}</text>`; ly += 6.0; }
    }
    y = ly + 9;
  }
  const H_total = y + 6;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: #ece9e2; }
    .head { font-size: 7.5px; font-weight: 600; }
    .sub { font-size: 6px; font-weight: 700; }
    .lab { font-size: 4.7px; fill: #9a988f; }
    .labw { font-size: 4.7px; fill: #ece9e2; }
    .mus { font-family: FreeSerif, serif; }
    .ring { font-weight: 700; }
    .scr { font-weight: 700; fill: #ffffff; }
    .scrs { font-weight: 600; fill: #b8b8c2; }
  </style>
  <rect width="100%" height="100%" fill="#0b0b0d"/>
  <text x="${W / 2}" y="13" text-anchor="middle" class="head">${esc(D.title)}: the options (${esc(D.id)}, ${esc(D.status)})</text>
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision}. Every screen shows the same chord: C/E, IV in G, first inversion.</text>
  </svg>`;
  const out = path.join(__dirname, 'screen-options');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:#0b0b0d">${svg}</body></html>`);
  await page.waitForTimeout(400);
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png');
})();
