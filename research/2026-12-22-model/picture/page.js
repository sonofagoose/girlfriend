// "You play the outside of the chord. It plays the inside.": the proposal for Q-23, D-079 to D-085, with both hands.
const dv = require('./device.js'); const { hands } = require('./hand.js'); const { tag, turn, light, shoot } = require('./lib.js');
const { COL, Y, KX, KNOB_Y, WHEEL, BW, colX, f } = dv;
const S20 = { I: '#fc966c', ii: '#fcaeba', iii: '#fceaa8', IV: '#fc7e84', V: '#fcd25a', vi: '#fcbaa2' };
const staff = { key: 'G', mode: 'major', sounding: 'C', middle: { kind: 'staff', name: 'Cmaj7', numeral: 'IV', figure: '7', notes: ['C3', 'G3', 'B3', 'E4'] } };
const slots = [
  { kind: 'drums', state: 'play', gone: 5.3 }, { kind: 'bass', state: 'play', gone: 5.3 },
  { kind: 'chords', state: 'hand' }, { state: 'empty' },
  { state: 'empty' }, { kind: 'mic', state: 'muted' }, { state: 'empty' }, { kind: 'line', state: 'play', gone: 10.6 }];
const base = { bar: 5, beat: 1, light: light(['front0_0', 'back0_4'], ['front0_7', 'front0_11']), slots, scene: staff, types: ['Maj', 'M7'], wheel: { col: COL.chords, pos: 10 } };
const K5 = KX[4], kx = (colX(0) + colX(1)) / 2, tx = (colX(2) + colX(3)) / 2;
const H = hands({
  left: { side: 'left', wrist: [54, Y(-97)], angle: 5, fade: [2, 46], tips: {
    little: { at: [15.5, Y(21)], bend: 3 }, ring: { at: [36, Y(43)], bend: 2 }, middle: { at: [57.5, Y(66)], bend: 0 }, index: { at: [78, Y(50)], bend: -3 }, thumb: { at: [101, Y(1)], bend: -3 } } },
  right: { side: 'right', wrist: [240, Y(-99)], angle: -9, fade: [2, 46], tips: {
    index: { at: [colX(0), Y(29)], bend: 2 }, middle: { at: [colX(1) + 3, Y(39)], bend: 1 }, ring: { at: [colX(2) + 5, Y(35)], bend: 0 }, little: { at: [colX(3) + 6, Y(17)], bend: -1 }, thumb: { at: [175.5, Y(14)], bend: -4 } } },
  sound: { side: 'right', wrist: [K5 + 43, KNOB_Y + 117], angle: -21, fade: [-60, 0], order: ['little', 'ring', 'thumb', 'middle', 'index'], tips: {
    index: { at: [K5 + 5.5, KNOB_Y - 6], bend: 4 }, middle: { at: [K5 + 11.5, KNOB_Y + 2.5], bend: 4 }, ring: { at: [K5 + 27, KNOB_Y + 11], bend: 4 }, little: { at: [K5 + 43, KNOB_Y + 25], bend: 3 }, thumb: { at: [K5 - 8.2, KNOB_Y + 6.5], bend: -8 } } },
  keep: { side: 'right', wrist: [KX[2] + 43, KNOB_Y + 117], angle: -21, fade: [-60, 0], order: ['little', 'ring', 'thumb', 'middle', 'index'], tips: {
    index: { at: [KX[2] + 1, KNOB_Y + 2], bend: 4 }, middle: { at: [KX[2] + 21, KNOB_Y + 14], bend: 4 }, ring: { at: [KX[2] + 34, KNOB_Y + 22], bend: 4 }, little: { at: [KX[2] + 47, KNOB_Y + 34], bend: 3 }, thumb: { at: [KX[2] - 13, KNOB_Y + 42], bend: -8 } } },
  verse: { side: 'right', wrist: [KX[3] + 43, KNOB_Y + 117], angle: -21, fade: [-60, 0], order: ['little', 'ring', 'thumb', 'middle', 'index'], tips: {
    index: { at: [KX[3] + 1, KNOB_Y + 2], bend: 4 }, middle: { at: [KX[3] + 21, KNOB_Y + 14], bend: 4 }, ring: { at: [KX[3] + 34, KNOB_Y + 22], bend: 4 }, little: { at: [KX[3] + 47, KNOB_Y + 34], bend: 3 }, thumb: { at: [KX[3] - 13, KNOB_Y + 42], bend: -8 } } },
  key: { side: 'right', wrist: [kx + 32, Y(-101)], angle: -10, fade: [-40, 10], tips: {
    index: { at: [kx, Y(18.5)], bend: 2 }, middle: { at: [kx + 23, Y(1)], bend: 3 }, ring: { at: [kx + 38, Y(-8)], bend: 2 }, little: { at: [kx + 52, Y(-24)], bend: 1 }, thumb: { at: [180, Y(13)], bend: -4 } } },
  tempo: { side: 'right', wrist: [tx + 32, Y(-101)], angle: -8, fade: [-40, 10], tips: {
    index: { at: [tx, Y(18.5)], bend: 2 }, middle: { at: [tx + 21, Y(1)], bend: 3 }, ring: { at: [tx + 36, Y(-8)], bend: 2 }, little: { at: [tx + 50, Y(-24)], bend: 1 }, thumb: { at: [tx - 29, Y(-12)], bend: -4 } } },
  volume: { side: 'right', wrist: [WHEEL.x + 36, Y(-88)], angle: -14, fade: [-40, 10], tips: {
    index: { at: [WHEEL.x - 6, Y(37)], bend: 3 }, middle: { at: [WHEEL.x + 10, Y(39)], bend: 2 }, ring: { at: [WHEEL.x + 30, Y(12)], bend: 2 }, little: { at: [WHEEL.x + 48, Y(-9)], bend: 1 }, thumb: { at: [WHEEL.x - 14, Y(15)], bend: -5 } } },
}, { line: 0.85 });
for (const [n, h] of Object.entries(H)) console.log(n, JSON.stringify(h.reach));
const svg = (st, hs, box, w, extra = '') => `<svg viewBox="${box.join(' ')}" width="${w}" height="${f(w * box[3] / box[2])}">${dv.device(st)}${hs.map((h) => H[h].svg).join('')}${extra}</svg>`;
// the wheel's ring while a finger lies across Maj and Min: the six chords of the key, in the colours the screen gives them (D-043)
const at = { 0: S20.IV, 1: S20.ii, 2: S20.I, 3: S20.vi, 4: S20.V, 5: S20.iii }, circleRing = (j) => (j in at ? { col: at[j], op: 1 } : { col: '#5a5a66', op: 0.8 });
const open = [149, Y(57), 107.4, 64], quiet = light([], []), VW = 440, wx = WHEEL.x, wy = Y(WHEEL.y);
const hero = svg(base, ['left', 'right'], [-18, -9, 306, 256], 1000, tag(H.left.at.little[5], 1) + tag(H.left.at.middle[5], 2) + tag(H.right.at.index[3], 3) + tag(H.right.at.thumb[7], 4));
const left3 = [KX[2] - 48, 1.2, 96, 57.2], kept = slots.map((s, i) => i === 2 ? { kind: 'chords', state: 'play', gone: 5.3 } : s);
const vKeep = svg({ ...base, light: quiet, types: [], slots: slots.map((s, i) => i === 2 ? { kind: 'chords', state: 'hand', red: true } : s) }, ['keep'], left3, VW);
const vVerse = svg({ ...base, light: quiet, types: [], slots: kept.map((s, i) => i === 2 ? { kind: 'chords', state: 'muted' } : i === 3 ? { kind: 'chords', state: 'play', gone: 5.3 } : s) }, ['verse'], [left3[0] + 9, 1.2, 96, 57.2], VW);
const vSound = svg({ ...base, slots: slots.map((s, i) => i === 2 ? { kind: 'chords', state: 'play', gone: 5.3 } : i === 4 ? { kind: 'lead', state: 'hand' } : s), light: quiet, types: [],
  scene: { ...staff, dim: 0.35, middle: { kind: 'text', big: 'Glass Lead', big_size: 4.4, small: ['12 of 40'], accent: COL.lead } } }, ['sound'], [102.6, 1.2, 96, 57.2], VW, turn(K5, KNOB_Y, 15, -62, 62));
const vKey = svg({ ...base, light: quiet, types: ['Maj', 'Min'], wheel: { light: circleRing } }, ['key'], open, VW, turn(wx, wy, 12, -70, 70));
const vTempo = svg({ ...base, light: quiet, types: ['Sus', 'Dim'], wheel: { light: () => ({ col: '#ffffff', op: 0.95 }) } }, ['tempo'], open, VW, turn(wx, wy, 12, -70, 70));
const vVolume = svg({ ...base, light: quiet, types: [], wheel: { light: (j) => (j < 16 ? { col: '#ffffff', op: 0.95 } : null) } }, ['volume'], open, VW);
shoot(process.argv[2] || 'how-it-plays', `<h1>You play the outside of the chord.<br><span>It plays the inside.</span></h1>
  <div>${hero}</div>
  <ol><li><span class="n">1</span><span><b>The root,</b> on the front row.</span></li>
  <li><span class="n">2</span><span><b>The top note,</b> on the back row, same hand.</span></li>
  <li><span class="g"></span><span><b>The green keys fill themselves in,</b> close under the top note, so they hardly move.</span></li>
  <li><span class="n">3</span><span><b>The kind of chord.</b> One finger across Maj and M7 gives you both.</span></li>
  <li><span class="n">4</span><span><b>The wheel,</b> under your thumb, bends the sound while the chord holds.</span></li></ol>
  <h2>Loops: one click</h2>
  <div class="grid">
  <div class="vig">${vKeep}<h3>Keep</h3><p>Red on a ring means a click keeps what you just played. A beat late is fine.</p></div>
  <div class="vig">${vVerse}<h3>Verse, chorus</h3><p>New chords make a new section. One click on either set moves the whole band there.</p></div></div>
  <h2 class="next">Sound, key, tempo, volume:<br>no buttons</h2>
  <div class="grid">
  <div class="vig">${vSound}<h3>Sound</h3><p>Turn any empty knob. Sounds go by under your other hand.</p></div>
  <div class="vig">${vKey}<h3>Key</h3><p>Your first loop sets it. To take the whole band round the circle of fifths, lay a finger across Maj and Min and roll the wheel.</p></div>
  <div class="vig">${vTempo}<h3>Tempo</h3><p>Your first loop sets it. To change it, tap across Sus and Dim, or hold there and roll the wheel.</p></div>
  <div class="vig">${vVolume}<h3>Volume</h3><p>Push the wheel in and turn. Push without turning, and the band ends together on the next downbeat.</p></div></div>
  <p class="foot">A proposal, not decided. Drawn at the sizes of the 3D model.</p>`, `
  ol { list-style: none; margin: -6px 0 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 34px; line-height: 1.32; padding: 13px 0; color: #cfc9bd; } li b { color: #f6f0e6; font-weight: 700; }
  .n { flex: 0 0 44px; height: 44px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 27px/44px Inter; text-align: center; } .g { flex: 0 0 11px; height: 44px; margin: 0 16.5px; border-radius: 6px; background: ${COL.chords}; box-shadow: 0 0 18px ${COL.chords}; }
  .grid { display: grid; grid-template-columns: ${VW}px ${VW}px; gap: 48px 24px; padding: 0 48px 40px; justify-content: space-between; } .vig svg { border-radius: 14px; background: #121216; } .vig h3 { margin: 22px 0 8px; } .vig p { font-size: 30px; line-height: 1.34; }
  .next { padding-top: 34px; }
  .foot { font-size: 24px; color: #8f8a80; padding: 0 48px 52px; }`);
