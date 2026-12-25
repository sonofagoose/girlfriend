// Renders drawings/hood-states.png from spec/instrument.toml: the hood's eight slots at rest (D-060), while a slot
// is held (Chords, as the example) and while Song is held (D-072, refused; kept as a record). To scale (mm). Edit the spec, not this drawing.
// Usage: DSF=2 node drawings/hood.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const { picture, knobCentres, checkFit, PICTURE_CSS, SCENE_FACE } = require('./picture.js');
const { SLOTS, pie } = require('./slots.js');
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

// The bar indicator's options (spec decision for hood.bar_indicator), as in drawings/face.js.
function barLights(option, x0, x1, st) {
  const out = [], bars = SPEC.tracks.loop_length_bars, now = st.bar * 4 + st.beat, pitch = (x1 - x0) / bars;
  if (option === 'E') {   // D-094, the owner's: one even row. A light is a beat and a light left dark is the bar line. Drawn in 4/4.
    const n = SPEC.hood.bar_indicator.lights, step = (x1 - x0) / n;
    for (let i = 0; i < n; i++) {
      const bar = Math.floor(i / 5), beat = i % 5, x = x0 + (i + 0.5) * step;
      if (beat === 4) { out.push({ kind: 'dot', x, r: 0.66, col: '#23232a', op: 1, glow: false }); continue; }
      const k = bar * 4 + beat, isNow = k === now, trail = k < now && k >= now - 3;
      let col = '#5a5a64', r = 0.66, op = 1;
      if (trail) { col = '#ffffff'; op = 0.25 + 0.15 * (k - now + 3); }
      if (isNow) { col = '#ffffff'; r = 0.95; }
      out.push({ kind: 'dot', x, r, col, op, glow: isNow });
    }
    return out;
  }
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
  for (const el of barLights(H.bar_indicator.row === 'even' ? 'E' : H.bar_indicator.current, cx0, cx1, { bar: 5, beat: 1 })) {
    const shape = el.kind === 'dot' ? `<circle cx="${f(ox + el.x)}" cy="${f(oy + cy)}" r="${f(el.r)}" fill="${el.col}" opacity="${el.op}"/>`
      : `<line x1="${f(ox + el.x0)}" y1="${f(oy + cy)}" x2="${f(ox + el.x1)}" y2="${f(oy + cy)}" stroke="${el.col}" stroke-width="${el.w}" stroke-linecap="round" opacity="${el.op}"/>`;
    s += shape; if (el.glow) glow += shape;
  }
  // knobs
  const ky = HH / 2 + 1.5, cxC = BW / 2;
  const centres = knobCentres();
  const ringR = H.knobs.ring_radius, discR = H.knobs.diameter / 2, nL = H.knobs.ring_leds;
  centres.forEach((cx, i) => {
    const k = cfg.knobs[i];
    if (k.held) {
      s += circ(cx, ky, ringR + 2.6, `fill="none" stroke="${k.col}" stroke-width="0.6" opacity="0.8"`);
      glow += circ(cx, ky, ringR + 2.6, `fill="none" stroke="${k.col}" stroke-width="1.0"`);
    }
    for (let j = 0; j < nL; j++) {
      const th = (225 - j * (270 / (nL - 1))) * Math.PI / 180;
      const lx = cx + ringR * Math.cos(th), ly = ky - ringR * Math.sin(th);
      // a slot's ring is its pie (D-060); a knob turned to a sound's setting shows the setting as a level
      const pl = k.pie ? k.pie[j] : null;
      const on = k.kind !== 'empty' && (pl ? pl.on : j <= Math.round(k.level * (nL - 1)));
      let col = '#2a2a33', op = 1, r = H.knobs.ring_light;
      if (on) { col = k.kind === 'muted' ? T.muted : k.col; op = k.kind === 'muted' ? 0.5 : pl && !pl.head ? 0.7 : 0.95; }
      if (on && pl && pl.head) r *= 1.25;
      const el = circ(lx, ly, r, `fill="${col}" opacity="${op}"`);
      s += el; if (on && pl && pl.head && k.kind === 'playing') glow += el;
    }
    s += circ(cx, ky, discR, `fill="#23232b" stroke="${k.held ? k.col : T.metal}" stroke-width="${k.held ? 0.9 : 0.5}"`);
    s += circ(cx, ky, discR - 2.2, `fill="none" stroke="#3b3b46" stroke-width="0.4"`);
    s += circ(cx + 3.3, ky - 3.3, 1.4, `fill="#0f0f13" stroke="#3b3b46" stroke-width="0.3"`);
    s += `<text x="${f(ox + cx)}" y="${f(oy + ky + ringR + 6.2)}" text-anchor="middle" class="${k.held ? 'tinyb' : 'tiny'}" fill="${k.labCol || k.col}">${esc(k.label)}</text>`;
  });
  // the screen (D-030, D-032), at true size
  s += picture(ox + cxC, oy + ky, cfg.scene);
  return { svg: s, glow, centres, ky };
}

const AR = H.knobs.at_rest, HT = H.knobs.hold_track;
const D72 = decision(SPEC, 'D-072');
// The border dims while a knob or a hold key is held only if D-034 is approved; until then it stays as it is.
const D34 = decision(SPEC, 'D-034'), HOLD_DIM = D34.status === 'owner' ? 0.35 : 1;
const NOW = { bar: 5, beat: 1 };
const slotKnob = (sl) => ({
  kind: sl.state, col: sl.kind ? TR[sl.kind].col : T.faint, pie: pie(sl, H.knobs.ring_leds, NOW.bar, NOW.beat),
  label: sl.state === 'empty' ? `${sl.n}` : `${sl.n} ${sl.what}`, labCol: sl.state === 'empty' ? T.dim : undefined,
});
function heldSlot(n, names, labCol, levels) {
  let m = 0;
  return SLOTS.map((sl) => sl.n === n ? { ...slotKnob(sl), held: true }
    : { kind: 'macro', level: levels[m], col: slotKnob(SLOTS[n - 1]).col, label: names[m++], labCol });
}
const CFG = [
  {
    title: 'At rest: eight slots (D-060, the owner\'s)',
    note: [`Any part in any knob, in any order, each loop its own length, all on one clock. Each ring times its loop as it goes round, as Ableton's pie timers do; the brightest light is where it is now. Shown: drums 4 bars, bass and chords 16, guitar 8, a voice loop muted, three slots empty. Turn: ${AR.track_turn}. Click: ${AR.track_click}. How the ring shows the level as well as the pie is not decided.`],
    scene: SCENE_FACE,
    knobs: SLOTS.map(slotKnob),
  },
  {
    title: 'Holding slot 3, the chords: its sound',
    note: [`The other knobs shape the sound${HT.same_names_for_every_sound ? ', with the same names for every sound' : ''} (D-017, proposed), and the wheel changes its patch. What the eight keys do meanwhile is open (Q-23). Let go: ${HT.let_go}.`],
    scene: { ...SCENE_FACE, dim: HOLD_DIM, middle: { kind: 'text', big: 'Glass Keys', small: ['Slot 3'], accent: TR.chords.col } },
    knobs: heldSlot(3, HT.other_knobs, '#bfe9c8', [0.45, 0.6, 0.2, 0.7, 0.35, 0.5, 0.25]),
  },
  {
    title: `Holding Song (${D72.id}, refused by the owner on 2026-12-22)`,
    note: [`Kept as a record: tempo, volume, start and stop and moving between sections have no home (Q-23), and no knob is Master now (D-060).`],
    scene: { ...SCENE_FACE, dim: HOLD_DIM, middle: { kind: 'text', big: '96 BPM', big_size: decision(SPEC, 'D-033').layout.fonts.held_number, small: ['Tempo'] } },
    knobs: SLOTS.map(slotKnob),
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
  // the footer, wrapped to the page and checked like every other label
  const footer = `Rendered from spec/instrument.toml, revision ${SPEC.revision} (${SPEC.updated}). Bar lights: ${H.bar_indicator.row === 'even' ? H.bar_indicator.lights + ' in one even row, the owner\'s (' + H.bar_indicator.amended_by + ')' : 'option ' + H.bar_indicator.current + ', ' + (H.bar_indicator.status === 'owner' ? 'the owner\'s choice' : 'still ' + H.bar_indicator.status) + ' (' + H.bar_indicator.decision + ')'}. Screen: the owner's one view (D-032), laid out and coloured as D-033 ${decision(SPEC, 'D-033').status === 'owner' ? 'decides (the owner\'s)' : 'proposes'}.`;
  const footLines = wrap(footer, 112);
  const H_total = y + footLines.length * 6.4 + 4;
  const foot = footLines.map((line, i) => `<text x="${W / 2}" y="${f(y + i * 6.4)}" text-anchor="middle" class="lab" data-maxw="${f(W - 2 * 8)}">${esc(line)}</text>`).join('');
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: ${T.ink}; }
    .head { font-size: 7.5px; font-weight: 600; letter-spacing: 0.2px; }
    .sub { font-size: 6px; font-weight: 600; }
    .lab { font-size: 4.9px; fill: ${T.dim}; }
    .tiny { font-size: 3.5px; font-weight: 600; }
    .tinyb { font-size: 3.7px; font-weight: 800; }
    ${PICTURE_CSS}
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="12" text-anchor="middle" class="head">The hood: eight slots, and two holds</text>
  ${foot}
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  </svg>`;
  const out = path.join(__dirname, 'hood-states');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(300);
  const over = await checkFit(page);
  if (over.length) throw new Error('text overflows its cell: ' + over.join('; '));
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', W * 4, 'x', Math.ceil(H_total * 4));
})();
