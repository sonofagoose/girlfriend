// Renders drawings/audit.png from spec/instrument.toml: the face's colours, the wheel's ring under Key and the
// corners, as D-041, D-043 and D-042 (proposed) would make them. The colours are drawn from the spec, also as
// colour-blind eyes see them (simulated), and every number printed is one tools/colours.py has measured.
// Usage: DSF=2 node drawings/audit.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const P = require('./picture.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const [D33, D41, D42, D43] = ['D-033', 'D-041', 'D-042', 'D-043'].map((id) => decision(SPEC, id));
if (!D41 || !D42 || !D43) throw new Error('audit.js draws D-041, D-042 and D-043; the spec lacks one');
const T = { bg: '#0b0b0d', ink: '#ece9e2', dim: '#9a988f', faint: '#4a4a54', metal: '#8c8c96' };
const status = (d) => (d.status === 'owner' ? "the owner's" : d.status);
const tag = (d) => `${d.id}, ${status(d)}`;
const FN = D33.layout.function_colours, CELL = D33.layout.colours, MEAS = D41.measured;
const NOW = SPEC.tracks.list.map((t) => ({ name: t.name, colour: t.colour }));
const PROP = SPEC.tracks.list.map((t) => ({ name: t.name, colour: (D41.tracks || {})[t.id] || t.colour, changed: !!(D41.tracks || {})[t.id] }));

// Colour blindness, simulated as tools/colours.py does: Machado, Oliveira and Fernandes (2009), full severity,
// on linear RGB.
const CVD = {
  deutan: [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
  protan: [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
};
const lin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const delin = (c) => { c = Math.max(0, Math.min(1, c)); return c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; };
function sim(hex, kind) {
  if (!kind) return hex;
  const l = [1, 3, 5].map((i) => lin(parseInt(hex.slice(i, i + 2), 16) / 255)), m = CVD[kind];
  return '#' + m.map((row) => Math.round(delin(row[0] * l[0] + row[1] * l[1] + row[2] * l[2]) * 255).toString(16).padStart(2, '0')).join('');
}

(async () => {
  const W = 300, M = 16;
  const fitWrap = (s, width, x) => wrap(s, Math.min(width, Math.floor((W - M - x) / 2.45)));
  const text = (x, yy, s, cls = 'lab', anchor = 'start', maxw) => `<text x="${f(x)}" y="${f(yy)}" text-anchor="${anchor}" class="${cls}"${maxw ? ` data-maxw="${f(maxw)}"` : ''}>${esc(s)}</text>`;
  const para = (s, x, yy, width = 120, cls = 'lab', lh = 5.6) => { let out = ''; const lines = fitWrap(s, width, x); lines.forEach((line, i) => { out += text(x, yy + i * lh, line, cls, 'start', W - M - x); }); return { svg: out, h: lines.length * lh }; };
  const subtitle = `Proposed, not yet the owner's: ${D41.id} (${D41.title.toLowerCase()}), ${D43.id} (${D43.title.toLowerCase()}) and ${D42.id} (${D42.title.toLowerCase()}). The seven colours of chords in the key are the owner's app's (S-20) and stay as they are.`;
  let body = '', y = 19.5 + fitWrap(subtitle, 120, M).length * 5.4 + 6;

  // 1. Colours
  body += text(M, y, `One meaning for each colour (${tag(D41)})`, 'sub');
  y += 9;
  const LABW = 84, SW = 24.8, SH = 11, GAP = 1.6, X0 = M + LABW;
  const swatch = (x, yy, w, h, fill, label, ink, ring) => {
    let s = `<rect x="${f(x)}" y="${f(yy)}" width="${f(w)}" height="${f(h)}" rx="0.8" fill="${fill}"${ring ? ` stroke="${T.ink}" stroke-width="0.6"` : ''}/>`;
    if (label) s += `<text x="${f(x + w / 2)}" y="${f(yy + h / 2 + 1.6)}" text-anchor="middle" class="sw" style="fill:${ink}" data-maxw="${f(w - 1)}">${esc(label)}</text>`;
    return s;
  };
  const row = (label, items, kind, sw = SW, sh = SH) => {
    let s = text(M, y + sh / 2 + 1.6, label, 'lab', 'start', LABW - 2);
    items.forEach((it, i) => { s += swatch(X0 + i * (sw + GAP), y, sw, sh, sim(it.colour, kind), it.label, it.ink || CELL.lit_ink, it.changed); });
    y += sh + 3;
    return s;
  };
  const chords = Object.entries(FN).map(([n, c]) => ({ label: n, colour: c }));
  const nowT = NOW.map((t) => ({ label: t.name, colour: t.colour }));
  const propT = PROP.map((t) => ({ label: t.name, colour: t.colour, changed: t.changed }));
  const states = [
    { label: 'now', colour: CELL.sounding },
    { label: 'capturing', colour: SPEC.tracks.capturing_colour, ink: '#ffffff' },
    { label: 'muted', colour: SPEC.tracks.muted_colour },
    { label: 'empty', colour: CELL.unlit_inner, ink: CELL.unlit_ink_inner },
  ];
  body += row('Chords in the key, on the screen', chords);
  body += row(`Tracks now (D-024, ${status(decision(SPEC, 'D-024'))})`, nowT);
  body += row(`With ${D41.id} (changed: outlined)`, propT);
  body += row('White, red, grey, dark', states);
  y += 2;
  for (const kind of ['deutan', 'protan']) {
    body += text(M, y + 3, `As a ${kind} eye sees them (simulated)`, 'labw');
    y += 6;
    body += row('Chords in the key', chords, kind, SW, 8);
    body += row('Tracks now', nowT, kind, SW, 8);
    body += row(`Tracks with ${D41.id}`, propT, kind, SW, 8);
    y += 1;
  }
  // the collisions, side by side
  y += 2;
  const pair = (x, a, b, la, lb, cap, sub) => {
    let s = swatch(x, y, 22, 12, a, la, CELL.lit_ink) + swatch(x + 22, y, 22, 12, b, lb, CELL.lit_ink);
    s += text(x, y + 17, cap, 'labw', 'start', 62) + text(x, y + 22.4, sub, 'lab', 'start', 62);
    return s;
  };
  const trackNow = (n) => NOW.find((t) => t.name === n).colour, trackProp = (n) => PROP.find((t) => t.name === n).colour;
  body += pair(M, trackNow('Bass'), FN.V, 'Bass', 'V', `Bass now beside V: ${MEAS.now_bass_v}`, 'one colour to the eye');
  body += pair(M + 68, trackNow('Line'), FN.iii, 'Line', 'iii', `Line now beside iii: ${MEAS.now_line_iii}`, 'one colour at a glance');
  body += pair(M + 136, trackProp('Bass'), FN.V, 'Bass', 'V', `With ${D41.id}: ${MEAS.proposed_bass_v}`, `Line beside iii: ${MEAS.proposed_line_iii}`);
  body += pair(M + 204, trackNow('Drums'), FN.I, 'Drums', 'I', `Drums beside I: ${MEAS.now_drums_i}`, 'kept: apart side by side');
  y += 30;
  for (const k of ['found', 'what', 'cue']) {
    const p = para(`${k === 'found' ? 'Found' : k === 'what' ? 'Proposed' : 'Never colour alone'}: ${D41[k]}`, M, y, 120);
    body += p.svg; y += p.h + 1.5;
  }
  y += 7;

  // 2. The wheel's ring under Key, beside the screen
  body += text(M, y, `The wheel's ring under Key (${tag(D43)})`, 'sub');
  y += 7;
  const ORDER = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯', 'D♭', 'A♭', 'E♭', 'B♭', 'F'];   // clockwise from the top
  const MAJ_FN = { 0: 'IV', 1: 'I', 2: 'V' }, MIN_FN = { 0: 'ii', 1: 'vi', 2: 'iii' };
  const WR = SPEC.open_area.morph_wheel.diameter / 2, KW = 1.2;
  function wheel(cx, cy, key, sounding) {
    const ki = ORDER.indexOf(key);
    let s = `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(WR * KW)}" fill="#1a1a21" stroke="${T.metal}" stroke-width="0.6"/>`;
    for (let j = 0; j < 24; j++) {
      // two lights a key, the pair centred on the key: the key's major first (anticlockwise), its relative minor second
      const pos = Math.floor((j + 1) / 2) % 12, isMajor = j % 2 === 1 || j === 23;
      const step = (pos - (ki - 1) + 12) % 12;                    // 0 for the key's IV, 1 for I, 2 for V
      let fill = '#33333d', r = 0.8;
      if (step <= 2) {
        const fn = isMajor ? MAJ_FN[step] : MIN_FN[step];
        const chordName = isMajor ? ORDER[pos] : null;
        fill = sounding && isMajor && chordName === sounding ? CELL.sounding : FN[fn]; r = 1.2;
      }
      const a = (j + 0.5) / 24 * 2 * Math.PI;
      s += `<circle cx="${f(cx + (WR - 3) * KW * Math.sin(a))}" cy="${f(cy - (WR - 3) * KW * Math.cos(a))}" r="${f(r * KW)}" fill="${fill}"/>`;
    }
    s += `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f((WR - 7) * KW)}" fill="#111116" stroke="#3b3b46" stroke-width="0.4"/>`;
    ORDER.forEach((n, i) => {
      const a = i / 12 * 2 * Math.PI, rr = WR * KW + 4.2;
      s += `<text x="${f(cx + rr * Math.sin(a))}" y="${f(cy - rr * Math.cos(a) + 1.5)}" text-anchor="middle" class="ring${n === key ? ' on' : ''}">${n}</text>`;
    });
    return s;
  }
  const PK = 1.3, PW = P.PANEL[0] * PK, PH = P.PANEL[1] * PK;
  const panels = [
    { key: 'G', sounding: 'C', cap: 'Key held in G, the loop playing C', sub: 'C, G and D with their relative minors light in the owner\'s colours; C, sounding, white' },
    { key: 'D', sounding: null, cap: 'One step clockwise: D', sub: 'The six lights move round one key, as the border\'s lit cells do' },
  ];
  const colW = (W - 2 * M) / 2;
  panels.forEach((pn, i) => {
    const x = M + i * colW, cyW = y + 8 + WR * KW + 6;
    body += text(x, y + 3, pn.cap, 'labw', 'start', colW - 4);
    body += wheel(x + WR * KW + 6, cyW, pn.key, pn.sounding);
    const scene = { key: pn.key, mode: 'major', sounding: pn.sounding, middle: { kind: 'staff', name: `${pn.key} major` } };
    const px = x + 2 * (WR * KW + 6) + 3, py = cyW - PH / 2;
    body += `<g transform="translate(${f(px + PW / 2)} ${f(py + PH / 2)}) scale(${PK})">${P.picture(0, 0, scene)}</g>`;
    body += para(pn.sub, x, cyW + WR * KW + 11, Math.floor((colW - 6) / 2.45), 'lab', 5.2).svg;
  });
  y += 8 + 2 * (WR * KW + 6) + 22;
  for (const [k, lab] of [['what', 'Proposed'], ['human', 'At the keys']]) {
    const p = para(`${lab}: ${D43[k]}`, M, y, 120);
    body += p.svg; y += p.h + 1.5;
  }
  y += 7;

  // 3. Corners
  body += text(M, y, `One family of corners (${tag(D42)})`, 'sub');
  y += 8;
  const NOW_R = [['body', 6], ['hood, capture bar', 3.5], ['deck, undo', 3], ['chord keys, Key', 2.2], ['playing keys', 1.6], ['roller window', 1.4]];
  const NEW_R = [['body', 6], ['panels, bars', 3], ['keys, buttons', 1.5]];
  const CK = 3.2;
  const corner = (x, yy, r, label) => {
    const s = 9 * CK, R = r * CK;
    return `<path d="M ${f(x)} ${f(yy + s)} L ${f(x)} ${f(yy + R)} A ${f(R)} ${f(R)} 0 0 1 ${f(x + R)} ${f(yy)} L ${f(x + s)} ${f(yy)}" fill="none" stroke="${T.ink}" stroke-width="0.7"/>`
      + text(x, yy + s + 5, `${r} mm`, 'labw') + text(x, yy + s + 10, label, 'lab', 'start', 46);
  };
  body += text(M, y + 3, 'As drawn now: six radii', 'labw');
  body += text(M + 162, y + 3, `With ${D42.id}: three`, 'labw');
  y += 7;
  NOW_R.forEach(([lab, r], i) => { body += corner(M + (i % 3) * 48, y + Math.floor(i / 3) * 46, r, lab); });
  NEW_R.forEach(([lab, r], i) => { body += corner(M + 162 + (i % 3) * 36, y, r, lab); });
  y += 2 * 46 + 4;
  for (const [k, lab] of [['found', 'Found'], ['what', 'Proposed']]) {
    const p = para(`${lab}: ${D42[k]}`, M, y, 120);
    body += p.svg; y += p.h + 1.5;
  }
  y += 8;

  const H_total = y + 6;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <style>
    text { font-family: Inter, sans-serif; fill: ${T.ink}; }
    .head { font-size: 7.5px; font-weight: 600; }
    .sub { font-size: 6px; font-weight: 700; }
    .lab { font-size: 4.7px; fill: ${T.dim}; }
    .labw { font-size: 4.7px; fill: ${T.ink}; }
    .sw { font-size: 4.2px; font-weight: 700; }
    .ring { font-size: 3.6px; font-weight: 600; fill: ${T.dim}; }
    .ring.on { fill: ${T.ink}; font-weight: 800; }
    ${P.PICTURE_CSS}
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="12" text-anchor="middle" class="head">Colours, the wheel's ring and corners</text>
  ${para(subtitle, M, 19.5, 120, 'lab', 5.4).svg}
  ${body}
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision}. Colour distances measured by tools/colours.py.</text>
  </svg>`;
  const out = path.join(__dirname, 'audit');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(400);
  const overText = await P.checkFit(page);
  if (overText.length) throw new Error('text overflows its room: ' + overText.join('; '));
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', W * 4, 'x', Math.ceil(H_total * 4));
})();
