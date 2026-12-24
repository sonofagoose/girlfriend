// "Play it like a piano. It hears a band.": the owner's hands as they described them on 2026-12-24 (R-36),
// and the direction proposed in answer. A direction under discussion, not a decision.
// Run: node three-players.js   (Node with Playwright; Python with shapely, or PYTHON=path/to/python)
const path = require('path');
const lib = '../2026-12-22-model/picture/';
const dv = require(lib + 'device.js'); const { hands } = require(lib + 'hand.js'); const { shoot } = require(lib + 'lib.js');
const { COL, Y, KX, KNOB_Y, WHEEL, f } = dv;

// Key of C, a C chord. Left hand: little finger on C3 (front row), middle and index on E4 and G4 (back row).
// Right hand: a tune on the right of the back row, E5 down; its thumb floats over the wheel.
const IN_C = new Set([0, 2, 4, 5, 7, 9, 11]), CHORD = new Set([0, 4, 7]);
const zone = (row, oct) => (row === 'front' ? COL.bass : oct === 0 ? COL.chords : COL.lead);
const down = new Set(['front0_0', 'back0_4', 'back0_7', 'back1_4']);
const light = (row, oct, pc) => {
  const col = zone(row, oct);
  if (down.has(`${row}${oct}_${pc}`)) return { col, op: 1, glow: 0.95 };
  if (!IN_C.has(pc)) return null;
  return { col, op: row === 'back' && oct === 1 && CHORD.has(pc) ? 0.8 : 0.3 };   // chord tones under the right hand
};
const empty = { state: 'empty' };
const st = {
  bar: 2, beat: 1, light, types: [],
  slots: [empty, { kind: 'bass', state: 'hand' }, { kind: 'chords', state: 'hand' }, empty, { kind: 'lead', state: 'hand' }, empty, empty, empty],
  scene: { key: 'C', mode: 'major', sounding: 'C', middle: { kind: 'staff', name: 'C', numeral: 'I', notes: ['C3', 'E4', 'G4', 'E5'] } },
  wheel: { col: COL.lead, pos: 10 },
};
const H = hands({
  left: { side: 'left', wrist: [54, Y(-85)], angle: 5, fade: [2, 46], tips: {
    little: { at: [15.5, Y(22)], bend: 3 }, ring: { at: [36.5, Y(59)], bend: 2 }, middle: { at: [57.5, Y(67)], bend: 0 }, index: { at: [99.5, Y(61)], bend: -3 }, thumb: { at: [118, Y(11)], bend: -3 } } },
  right: { side: 'right', wrist: [226, Y(-71)], angle: -6, fade: [2, 46], tips: {
    index: { at: [183.5, Y(70)], bend: 2 }, middle: { at: [204.5, Y(72)], bend: 1 }, ring: { at: [225.5, Y(66)], bend: 0 }, little: { at: [246.5, Y(57)], bend: -1 }, thumb: { at: [172, Y(31)], bend: -4 } } },
}, { line: 0.85 });
for (const [n, h] of Object.entries(H)) console.log(n, JSON.stringify(h.reach));
const tag = (p, n, col) => `<g><circle cx="${f(p[0])}" cy="${f(p[1])}" r="4.7" fill="${col}"/><text x="${f(p[0])}" y="${f(p[1] + 2.05)}" text-anchor="middle" font-size="5.8" font-weight="800" style="font-family:Inter;fill:#0b0b0d">${n}</text></g>`;
const tags = tag(H.left.at.little[4], 1, COL.bass) + tag(H.left.at.middle[5], 2, COL.chords) + tag([H.right.at.middle[10][0] + 10.5, H.right.at.middle[10][1] - 9], 3, COL.lead) + tag(H.right.at.thumb[6], 4, '#f6f0e6');
const hero = `<svg viewBox="-18 -9 306 252" width="1000" height="${f(1000 * 252 / 306)}">${dv.device(st)}${H.left.svg}${H.right.svg}${tags}</svg>`;
const chip = (n, col) => `<span class="n" style="background:${col}">${n}</span>`;
shoot(path.join(__dirname, 'three-players'), `<h1>Play it like a piano.<br><span>It hears a band.</span></h1>
  <div>${hero}</div>
  <ol><li>${chip(1, COL.bass)}<span><b>Bass.</b> Your little finger, on the front row, in a bass sound.</span></li>
  <li>${chip(2, COL.chords)}<span><b>Chords.</b> The third and fifth, just as you play them.</span></li>
  <li>${chip(3, COL.lead)}<span><b>Lead.</b> Everything right of your left hand. The chord's notes glow brighter.</span></li>
  <li>${chip(4, '#f6f0e6')}<span><b>The wheel</b> sits under your right thumb while you solo.</span></li></ol>
  <p class="sum">Three sounds on three knobs. When it sits, all three stay as three loops.</p>
  <p class="foot">A direction under discussion, not decided. Drawn at the sizes of the 3D model.</p>`, `
  ol { list-style: none; margin: -6px 0 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 34px; line-height: 1.32; padding: 13px 0; color: #cfc9bd; } li b { color: #f6f0e6; font-weight: 700; }
  .n { flex: 0 0 44px; height: 44px; border-radius: 50%; color: #0b0b0d; font: 800 27px/44px Inter; text-align: center; }
  .sum { font-size: 34px; line-height: 1.32; color: #f6f0e6; padding: 22px 48px 34px; } .foot { font-size: 24px; color: #8f8a80; padding: 0 48px 52px; }`);
