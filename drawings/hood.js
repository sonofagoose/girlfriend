// Renders drawings/hood-states.png from spec/instrument.toml: the hood at rest, while a track is held
// (Chords, as the example) and while Master is held. To scale (mm). Edit the spec, not this drawing.
// Usage: DSF=2 node drawings/hood.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const SPEC = loadSpec();
const H = SPEC.hood;

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

const T = { bg: '#0b0b0d', hood: '#1c1c23', stroke: '#3a3a44', metal: '#8c8c96', ink: '#ece9e2', dim: '#9a988f', faint: '#4a4a54', muted: '#8a8a94', rec: '#ff3b30' };
const TR = {};
for (const t of SPEC.tracks.list) TR[t.id] = { name: t.name, col: t.colour };
TR.master = { name: SPEC.tracks.master.name, col: SPEC.tracks.master.colour };
const KNOBS = H.knobs.order;
T.muted = SPEC.tracks.muted_colour;
const hueOf = (pc) => ((pc * 7) % 12) * 30;
const noteCol = (pc, l = 62) => `hsl(${hueOf(pc)}, 92%, ${l}%)`;
const IN_KEY = new Set([7, 9, 11, 0, 2, 4, 6]);

// The bar indicator's options (spec decision for hood.bar_indicator), as in drawings/face.js.
function barLights(option, x0, x1, st) {
  const out = [], bars = SPEC.tracks.loop_length_bars, now = st.bar * 4 + st.beat, pitch = (x1 - x0) / bars;
  if (option === 'C') {
    for (let k = 0; k < bars; k++) {
      const isNow = k === st.bar, past = k < st.bar;
      out.push({ kind: 'seg', x0: x0 + k * pitch + 1.6, x1: x0 + (k + 1) * pitch - 1.6, w: isNow ? 1.5 : 1.1, col: isNow ? '#ffffff' : past ? '#8d8d98' : '#34343e', op: isNow ? 1 : past ? 0.6 : 1, glow: isNow });
    }
    return out;
  }
  for (let k = 0; k < bars * 4; k++) {
    const bar = Math.floor(k / 4), beat = k % 4;
    const x = option === 'B' ? x0 + bar * pitch + pitch / 2 + (beat - 1.5) * 3.1 : x0 + (x1 - x0) * (k + 0.5) / (bars * 4);
    const isNow = k === now, trail = k < now && k >= now - 3, down = beat === 0 && option === 'A';
    let col = option === 'B' ? '#5a5a64' : down ? '#8d8d98' : '#3a3a44', r = down ? 0.78 : 0.66, op = 1;
    if (trail) { col = '#ffffff'; op = 0.25 + 0.15 * (k - now + 3); }
    if (isNow) { col = '#ffffff'; r = 0.95; }
    out.push({ kind: 'dot', x, r, col, op, glow: isNow });
  }
  return out;
}
module.exports = { barLights };

const BW = SPEC.body.width, HH = H.depth + SPEC.body.back_wall, CHEEK = SPEC.body.cheek;

function strip(ox, oy, cfg) {
  // svg coords: x right, y down; strip top-left at (ox, oy)
  let s = '', glow = '';
  const circ = (x, y, r, extra) => `<circle cx="${f(ox + x)}" cy="${f(oy + y)}" r="${f(r)}" ${extra}/>`;
  s += `<rect x="${f(ox + CHEEK - 3)}" y="${f(oy)}" width="${f(BW - 2 * (CHEEK - 3))}" height="${HH}" rx="3.5" fill="${T.hood}" stroke="${T.stroke}" stroke-width="0.4"/>`;
  // the bars along the crest: whichever option the spec says is current
  const cx0 = CHEEK + 1.5, cx1 = BW - CHEEK - 1.5, cy = 2.9;
  for (const el of barLights(H.bar_indicator.current, cx0, cx1, { bar: 5, beat: 1 })) {
    const shape = el.kind === 'dot' ? `<circle cx="${f(ox + el.x)}" cy="${f(oy + cy)}" r="${f(el.r)}" fill="${el.col}" opacity="${el.op}"/>`
      : `<line x1="${f(ox + el.x0)}" y1="${f(oy + cy)}" x2="${f(ox + el.x1)}" y2="${f(oy + cy)}" stroke="${el.col}" stroke-width="${el.w}" stroke-linecap="round" opacity="${el.op}"/>`;
    s += shape; if (el.glow) glow += shape;
  }
  // knobs
  const ky = HH / 2 + 1.5, cxC = BW / 2;
  const zoneL = [CHEEK, cxC - 21.5], zoneR = [cxC + 21.5, BW - CHEEK];
  const centres = [];
  for (let i = 0; i < 4; i++) centres.push(zoneL[0] + (zoneL[1] - zoneL[0]) * (i + 0.5) / 4);
  for (let i = 0; i < 4; i++) centres.push(zoneR[0] + (zoneR[1] - zoneR[0]) * (i + 0.5) / 4);
  const ringR = 11.0, discR = 8.0, nL = 15;
  centres.forEach((cx, i) => {
    const k = cfg.knobs[i];
    if (k.held) {
      s += circ(cx, ky, ringR + 2.6, `fill="none" stroke="${k.col}" stroke-width="0.6" opacity="0.8"`);
      glow += circ(cx, ky, ringR + 2.6, `fill="none" stroke="${k.col}" stroke-width="1.0"`);
    }
    for (let j = 0; j < nL; j++) {
      const th = (225 - j * (270 / (nL - 1))) * Math.PI / 180;
      const lx = cx + ringR * Math.cos(th), ly = ky - ringR * Math.sin(th);
      const on = k.kind !== 'empty' && j <= Math.round(k.level * (nL - 1));
      let col = '#2a2a33', op = 1;
      if (on) { col = k.kind === 'muted' ? T.muted : k.col; op = k.kind === 'muted' ? 0.5 : 0.95; }
      s += circ(lx, ly, 0.95, `fill="${col}" opacity="${op}"`);
    }
    s += circ(cx, ky, discR, `fill="#23232b" stroke="${k.held ? k.col : T.metal}" stroke-width="${k.held ? 0.9 : 0.5}"`);
    s += circ(cx, ky, discR - 2.2, `fill="none" stroke="#3b3b46" stroke-width="0.4"`);
    s += circ(cx + 3.3, ky - 3.3, 1.4, `fill="#0f0f13" stroke="#3b3b46" stroke-width="0.3"`);
    s += `<text x="${f(ox + cx)}" y="${f(oy + ky + ringR + 6.2)}" text-anchor="middle" class="${k.held ? 'tinyb' : 'tiny'}" fill="${k.labCol || k.col}">${esc(k.label)}</text>`;
  });
  // compass
  const cR = 19;
  s += circ(cxC, ky, cR, `fill="#2a2a33" stroke="${T.metal}" stroke-width="0.6"`);
  for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * Math.PI; s += `<line x1="${f(ox + cxC + 16.8 * Math.sin(a))}" y1="${f(oy + ky - 16.8 * Math.cos(a))}" x2="${f(ox + cxC + 18.6 * Math.sin(a))}" y2="${f(oy + ky - 18.6 * Math.cos(a))}" stroke="#5a5a66" stroke-width="0.5"/>`; }
  s += circ(cxC, ky, 15.2, `fill="#050507" stroke="#000" stroke-width="0.4"`);
  for (let k = 0; k < 12; k++) {
    const pc = (k * 7) % 12, a0 = (k - 0.5) / 12 * 2 * Math.PI, a1 = (k + 0.5) / 12 * 2 * Math.PI, r0 = 9.6, r1 = 14.2, gap = 0.035;
    const p = (r, a) => `${f(ox + cxC + r * Math.sin(a))},${f(oy + ky - r * Math.cos(a))}`;
    const on = IN_KEY.has(pc);
    const d = `M ${p(r0, a0 + gap)} L ${p(r1, a0 + gap)} A ${r1} ${r1} 0 0 1 ${p(r1, a1 - gap)} L ${p(r0, a1 - gap)} A ${r0} ${r0} 0 0 0 ${p(r0, a0 + gap)} Z`;
    const base = pc === 0 ? 1 : on ? 0.55 : 0.16;
    s += `<path d="${d}" fill="${noteCol(pc, on ? 58 : 30)}" opacity="${f(base * cfg.wheelDim)}"/>`;
  }
  s += `<text x="${f(ox + cxC)}" y="${f(oy + ky + 1.6)}" text-anchor="middle" class="${cfg.screenBig ? 'cname' : 'cname2'}">${esc(cfg.screen)}</text>`;
  s += `<text x="${f(ox + cxC)}" y="${f(oy + ky + 6.4)}" text-anchor="middle" class="csub">${esc(cfg.screenSub)}</text>`;
  return { svg: s, glow, centres, ky };
}

const AR = H.knobs.at_rest, HT = H.knobs.hold_track, HM = H.knobs.hold_master;
const playing = (key, level) => ({ kind: 'playing', level, col: TR[key].col, label: TR[key].name });
const REST_LEVELS = { drums: 0.78, bass: 0.62, chords: 0.7, lead: 0.55, pad: 0, mic: 0.5, line: 0.66, master: 0.72 };
const REST_KIND = { pad: 'empty', line: 'muted' };     // the example scene: Pad empty, Line muted
function held(heldId, names, col, labCol, levels) {
  let n = 0;
  return KNOBS.map((id) => id === heldId
    ? { kind: 'playing', level: REST_LEVELS[id] || 1, col: TR[id].col, label: TR[id].name, held: true }
    : { kind: 'macro', level: levels[n], col, label: names[n++], labCol });
}
const CFG = [
  {
    title: 'At rest: the mix',
    note: [`Track knobs. Turn: ${AR.track_turn}. Click: ${AR.track_click}. Push and turn: ${AR.track_push_and_turn}. Master. Turn: ${AR.master_turn}. Click: ${AR.master_click}.`, `Rings: ${AR.ring_shows}.`],
    screen: 'C', screenSub: 'IV in G', screenBig: true, wheelDim: 1,
    knobs: KNOBS.map((id) => REST_KIND[id] ? { kind: REST_KIND[id], level: REST_LEVELS[id], col: TR[id].col, label: TR[id].name } : playing(id, REST_LEVELS[id])),
  },
  {
    title: 'Holding Chords: its sound',
    note: [`The other knobs shape the sound${HT.same_names_for_every_sound ? ', with the same names for every sound' : ''}. The wheel ${HT.wheel}. Touch a key and ${HT.touch_a_key}. Let go: ${HT.let_go}.`],
    screen: 'Glass Keys', screenSub: 'Chords', screenBig: false, wheelDim: 0.25,
    knobs: held('chords', HT.other_knobs, TR.chords.col, '#bfe9c8', [0.45, 0.6, 0.2, 0.7, 0.35, 0.5, 0.25]),
  },
  {
    title: 'Holding Master: the instrument',
    note: [`The other knobs become ${HM.other_knobs.join(', ')}. Let go: ${HM.let_go}.`],
    screen: '96 BPM', screenSub: 'Tempo', screenBig: false, wheelDim: 0.25,
    knobs: held('master', HM.other_knobs, '#ffffff', '#d9d9de', [0.3, 0.12, 1.0, 0.55, 0.5, 0.4, 0.7]),
  },
];

if (require.main === module) (async () => {
  const W = 300, ox = (W - BW) / 2;
  let y = 24, body = '', glow = '';
  for (const cfg of CFG) {
    body += `<text x="${f(ox)}" y="${f(y)}" class="sub">${esc(cfg.title)}</text>`;
    const st = strip(ox, y + 4, cfg);
    body += st.svg; glow += st.glow;
    const lines = cfg.note.flatMap((t) => wrap(t, 112));
    lines.forEach((line, i) => { body += `<text x="${f(ox)}" y="${f(y + 4 + HH + 7 + i * 6.4)}" class="lab">${esc(line)}</text>`; });
    y += 4 + HH + 7 + lines.length * 6.4 + 12;
  }
  const H_total = y + 6;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: ${T.ink}; }
    .head { font-size: 7.5px; font-weight: 600; letter-spacing: 0.2px; }
    .sub { font-size: 6px; font-weight: 600; }
    .lab { font-size: 4.9px; fill: ${T.dim}; }
    .tiny { font-size: 3.5px; font-weight: 600; }
    .tinyb { font-size: 3.7px; font-weight: 800; }
    .cname { font-size: 7.5px; font-weight: 700; }
    .cname2 { font-size: 4.6px; font-weight: 700; }
    .csub { font-size: 3.1px; fill: ${T.dim}; font-weight: 600; }
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="12" text-anchor="middle" class="head">The hood: one surface, two holds</text>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision} (${SPEC.updated}). Bar lights: option ${H.bar_indicator.current}, ${H.bar_indicator.status === 'owner' ? 'the owner\'s choice' : 'still ' + H.bar_indicator.status} (${H.bar_indicator.decision}).</text>
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  </svg>`;
  const out = path.join(__dirname, 'hood-states');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(300);
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', W * 4, 'x', Math.ceil(H_total * 4));
})();
