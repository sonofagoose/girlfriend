// Both hands on the face: a chord by its outside, three players at once, keeping and muting a loop, and the four things that have no button.
// The chord here lies where a left hand can hold it and leave the wheel free. Everything else about the instrument comes from the spec.
const dv = require('./lib/device.js'); const { hands } = require('./lib/hand.js');
const { tag, turn, shoot, standing } = require('./lib/page.js');
const { SPEC, COL, Y, KX, KNOB_Y, KEYS, WHEEL, EIGHT, colX, keyLights, f } = dv, F = SPEC.face;
const MAJ = F.eight.near_row[0], MAJ7 = F.eight.far_row[0], [KEY, TEMPO] = F.eight.printed_on_the_lip, seam = (EIGHT.y[0] + EIGHT.y[1]) / 2;
const empty = { state: 'empty' }, play = (kind, lit = 6) => ({ kind, state: 'play', lit });
const slots = [play('drums'), play('bass'), { kind: 'chords', state: 'hand' }, empty, empty, { kind: 'mic', state: 'muted' }, empty, play('line', 11)];
const inG = { key: 'G', mode: 'major', sounding: 'C', middle: { kind: 'staff', name: 'Cmaj7', numeral: 'IV', figure: '7', notes: ['C3', 'G3', 'B3', 'E4'] } };
const base = { strip: { bar: 5, beat: 1 }, light: keyLights({ pressed: ['C3', 'E4'], sounding: ['G3', 'B3'], key: 'G' }), slots, scene: inG, eight: [MAJ, MAJ7], wheel: { col: COL.chords, pos: 10 } };
const K5 = KX[4], kx = (colX(0) + colX(1)) / 2, tx = (colX(2) + colX(3)) / 2;
const press = (x) => ({ side: 'right', wrist: [x + 43, KNOB_Y + 117], angle: -21, fade: [-60, 0], order: ['little', 'ring', 'thumb', 'middle', 'index'], tips: {
  index: { at: [x + 1, KNOB_Y + 2], bend: 4 }, middle: { at: [x + 21, KNOB_Y + 14], bend: 4 }, ring: { at: [x + 34, KNOB_Y + 22], bend: 4 }, little: { at: [x + 47, KNOB_Y + 34], bend: 3 }, thumb: { at: [x - 13, KNOB_Y + 42], bend: -8 } } });
const H = hands({
  left: { side: 'left', wrist: [54, Y(-97)], angle: 5, fade: [2, 46], tips: {
    little: { at: [KEYS.C3[0], Y(21)], bend: 3 }, ring: { at: [36, Y(43)], bend: 2 }, middle: { at: [57.5, Y(66)], bend: 0 }, index: { at: [78, Y(50)], bend: -3 }, thumb: { at: [101, Y(1)], bend: -3 } } },
  right: { side: 'right', wrist: [240, Y(-99)], angle: -9, fade: [2, 46], tips: {
    index: { at: [colX(0), Y(seam)], bend: 2 }, middle: { at: [colX(1) + 3, Y(39)], bend: 1 }, ring: { at: [colX(2) + 5, Y(35)], bend: 0 }, little: { at: [colX(3) + 6, Y(17)], bend: -1 }, thumb: { at: [WHEEL.x + 2, Y(14)], bend: -4 } } },
  band: { side: 'left', wrist: [54, Y(-85)], angle: 5, fade: [2, 46], tips: {
    little: { at: [KEYS.C3[0], Y(22)], bend: 3 }, ring: { at: [36.5, Y(59)], bend: 2 }, middle: { at: [57.5, Y(67)], bend: 0 }, index: { at: [99.5, Y(61)], bend: -3 }, thumb: { at: [118, Y(11)], bend: -3 } } },
  solo: { side: 'right', wrist: [226, Y(-71)], angle: -6, fade: [2, 46], tips: {
    index: { at: [183.5, Y(70)], bend: 2 }, middle: { at: [204.5, Y(72)], bend: 1 }, ring: { at: [225.5, Y(66)], bend: 0 }, little: { at: [246.5, Y(57)], bend: -1 }, thumb: { at: [172, Y(31)], bend: -4 } } },
  sound: { side: 'right', wrist: [K5 + 43, KNOB_Y + 117], angle: -21, fade: [-60, 0], order: ['little', 'ring', 'thumb', 'middle', 'index'], tips: {
    index: { at: [K5 + 5.5, KNOB_Y - 6], bend: 4 }, middle: { at: [K5 + 11.5, KNOB_Y + 2.5], bend: 4 }, ring: { at: [K5 + 27, KNOB_Y + 11], bend: 4 }, little: { at: [K5 + 43, KNOB_Y + 25], bend: 3 }, thumb: { at: [K5 - 8.2, KNOB_Y + 6.5], bend: -8 } } },
  keep: press(KX[2]), mute: press(KX[3]),
  key: { side: 'right', wrist: [kx + 32, Y(-101)], angle: -10, fade: [-40, 10], tips: {
    index: { at: [kx, Y(18.5)], bend: 2 }, middle: { at: [kx + 23, Y(1)], bend: 3 }, ring: { at: [kx + 38, Y(-8)], bend: 2 }, little: { at: [kx + 52, Y(-24)], bend: 1 }, thumb: { at: [180, Y(13)], bend: -4 } } },
  tempo: { side: 'right', wrist: [tx + 32, Y(-101)], angle: -8, fade: [-40, 10], tips: {
    index: { at: [tx, Y(18.5)], bend: 2 }, middle: { at: [tx + 21, Y(1)], bend: 3 }, ring: { at: [tx + 36, Y(-8)], bend: 2 }, little: { at: [tx + 50, Y(-24)], bend: 1 }, thumb: { at: [tx - 29, Y(-12)], bend: -4 } } },
  volume: { side: 'right', wrist: [WHEEL.x + 36, Y(-88)], angle: -14, fade: [-40, 10], tips: {
    index: { at: [WHEEL.x - 6, Y(37)], bend: 3 }, middle: { at: [WHEEL.x + 10, Y(39)], bend: 2 }, ring: { at: [WHEEL.x + 30, Y(12)], bend: 2 }, little: { at: [WHEEL.x + 48, Y(-9)], bend: 1 }, thumb: { at: [WHEEL.x - 14, Y(15)], bend: -5 } } },
}, { line: 0.85 });
if (process.env.REACH) for (const [n, h] of Object.entries(H)) console.log(n, JSON.stringify(h.reach));
const svg = (st, hs, box, w, extra = '') => `<svg viewBox="${box.map(f).join(' ')}" width="${w}" height="${f(w * box[3] / box[2])}">${dv.device(st)}${hs.map((h) => H[h].svg).join('')}${extra}</svg>`;

// one: a chord by its outside
const chord = svg(base, ['left', 'right'], [-18, -9, 306, 256], 1000, tag(H.left.at.little[5], 1) + tag(H.left.at.middle[5], 2) + tag(H.right.at.index[3], 3) + tag(H.right.at.thumb[7], 4));
// two: a bass, chords and a solo, each on keys of its own
const zone = (note) => ({ 3: COL.bass, 4: COL.chords, 5: COL.lead })[note.at(-1)];
const three = svg({ ...base, light: keyLights({ pressed: ['C3', 'E4', 'G4', 'E5'], sounding: ['E3', 'G3', 'C4', 'C5', 'G5'], key: 'C', zone }), eight: [], wheel: { col: COL.lead, pos: 10 }, strip: { bar: 2, beat: 1 },
  slots: [empty, { kind: 'bass', state: 'hand' }, { kind: 'chords', state: 'hand' }, empty, { kind: 'lead', state: 'hand' }, empty, empty, empty],
  scene: { key: 'C', mode: 'major', sounding: 'C', middle: { kind: 'staff', name: 'C', numeral: 'I', notes: ['C3', 'E4', 'G4', 'E5'] } } }, ['band', 'solo'], [-18, -9, 306, 252], 1000,
  tag(H.band.at.little[4], 1) + tag(H.band.at.middle[5], 2) + tag([H.solo.at.middle[10][0] + 10.5, H.solo.at.middle[10][1] - 9], 3) + tag(H.solo.at.thumb[6], 4));
// three: loops
const VW = 440, onHood = (x) => [x - 48, 1.2, 96, 57.2], still = { ...base, light: () => null, eight: [] };
const with2 = (o) => slots.map((s, i) => (i in o ? o[i] : s));
const vKeep = svg({ ...still, strip: { bar: 8, beat: 1, keep: [4, 8] }, slots: with2({ 2: { kind: 'chords', state: 'hand', red: true } }) }, ['keep'], onHood(KX[2]), VW);
const vMute = svg({ ...still, slots: with2({ 2: play('chords'), 3: { kind: 'pad', state: 'muted' } }) }, ['mute'], onHood(KX[3] + 9), VW);
// four: sound, key, tempo, volume. While the wheel changes something other than the sound, its lights show how far along that is, in white
const open = [149, Y(57), 107.4, 64], wx = WHEEL.x, wy = Y(WHEEL.y), white = (on) => (j) => (on(j) ? { col: COL.now, op: 1 } : null);
const vSound = svg({ ...still, slots: with2({ 2: play('chords'), 4: { kind: 'lead', state: 'hand' } }), scene: { ...inG, dim: 0.35, middle: { kind: 'text', big: 'Glass Lead', small: ['12 of 40'], accent: COL.lead } } }, ['sound'], onHood(K5), VW, turn(K5, KNOB_Y, 15, -62, 62));
const vKey = svg({ ...still, eight: KEY.under, wheel: { light: white((j) => j === 2) } }, ['key'], open, VW, turn(wx, wy, 12, -70, 70));
const vTempo = svg({ ...still, eight: TEMPO.under, wheel: { light: white((j) => j < 11) } }, ['tempo'], open, VW, turn(wx, wy, 12, -70, 70));
const vVolume = svg({ ...still, wheel: { light: white((j) => j < 16) } }, ['volume'], open, VW);
const vig = (pic, name, says) => `<div class="vig">${pic}<h3>${name}</h3><p>${says}</p></div>`;
const li = (n, name, says) => `<li><span class="${n ? 'n' : 'g'}">${n || ''}</span><span><b>${name}</b> ${says}</span></li>`;
shoot('how-it-plays', `<h1>You play the outside of the chord.<br><span>It plays the inside.</span></h1>
  <div>${chord}</div>
  <ol>${li(1, 'The root,', 'on the front row.')}${li(2, 'The top note,', 'on the back row, with the same hand.')}${li(0, 'The green lines', 'are the notes it fills in. They stay close under your top note, so they hardly move from chord to chord.')}
  ${li(3, 'The kind of chord.', `One finger across ${MAJ} and ${MAJ7} gives you both.`)}${li(4, 'The wheel,', 'under your thumb, morphs the sound while the chord holds.')}</ol>
  <h2>Or be three players at once</h2>
  <div>${three}</div>
  <ol>${li(1, 'A bass,', 'under your little finger on the front row.')}${li(2, 'Chords,', 'just as you play them.')}${li(3, 'A solo,', 'in your right hand. The notes of the chord are the bright ones.')}${li(4, 'The wheel', 'sits under your right thumb.')}</ol>
  <p class="sum">Hold a knob and touch a key. That sound takes the keys from there up.</p>
  <h2>Loops: one click</h2>
  <div class="grid">${vig(vKeep, 'Keep', 'Red shows the bars a click will keep. Click at any time in the next round.')}${vig(vMute, 'Take away', 'Click a playing knob and it falls silent. Click again and it comes back where it would have been.')}</div>
  <h2 class="next">Sound, key, tempo and volume<br>need no buttons</h2>
  <div class="grid">
  ${vig(vSound, 'Sound', 'Turn an empty knob and sounds go by under your other hand. Hold it and roll the wheel for another kind.')}
  ${vig(vKey, 'Key', `Lay a finger across ${KEY.under[0]} and ${KEY.under[1]} and roll the wheel. The whole band goes round the circle of fifths.`)}
  ${vig(vTempo, 'Tempo', `Tap four times across ${TEMPO.under[0]} and ${TEMPO.under[1]}, or hold there and roll. Push the wheel in and roll for the metre.`)}
  ${vig(vVolume, 'Volume', 'Push the wheel in and turn. Push without turning, and the band stops together on the next downbeat.')}</div>
  <p class="foot">${standing('D-093', 'D-079', 'D-081', 'D-082', 'D-083', 'D-084', 'D-102')} Drawn to scale from the spec.</p>`, `
  ol { list-style: none; margin: -6px 0 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 34px; line-height: 1.32; padding: 13px 0; color: #cfc9bd; } li b { color: #f6f0e6; font-weight: 700; }
  .n { flex: 0 0 44px; height: 44px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 27px/44px Inter; text-align: center; } .g { flex: 0 0 11px; height: 44px; margin: 0 16.5px; border-radius: 6px; background: ${COL.chords}; box-shadow: 0 0 18px ${COL.chords}; }
  .grid { display: grid; grid-template-columns: ${VW}px ${VW}px; gap: 48px 24px; padding: 0 48px 40px; justify-content: space-between; } .vig svg { border-radius: 14px; background: #121216; } .vig h3 { margin: 22px 0 8px; } .vig p { font-size: 30px; line-height: 1.34; }
  .sum { font-size: 34px; line-height: 1.32; color: #f6f0e6; padding: 18px 48px 0; } .next { padding-top: 34px; } .foot { font-size: 24px; line-height: 1.4; color: #8f8a80; padding: 0 48px 52px; }`);
