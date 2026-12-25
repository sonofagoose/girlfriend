// The face from above, to scale, in the middle of a song, with a number on each thing. Everything on it is where [face] in the spec puts it.
const dv = require('./lib/device.js'); const { tag, light, shoot } = require('./lib/page.js');
const { SCENE } = require('./lib/picture.js');
const { SPEC, COL, MID, Y, KX, KNOB_Y, WHEEL, EIGHT, BW, H, f } = dv, { face: F, body: B, tracks: T } = SPEC;
const slots = [
  { kind: 'drums', state: 'play', gone: 5.3 }, { kind: 'bass', state: 'play', gone: 5.3 }, { kind: 'chords', state: 'hand' }, { kind: 'pad', state: 'play', gone: 10.6 },
  { kind: 'lead', state: 'muted' }, { kind: 'mic', state: 'play', gone: 5.3 }, { state: 'empty' }, { kind: 'line', state: 'play', gone: 10.6 }];
const state = { slots, strip: { bar: 5, beat: 1 }, light: light(['front0_0', 'back0_4'], ['front0_7', 'front0_11']), scene: SCENE, eight: ['Maj', 'M7'], wheel: { col: COL.chords, pos: 10 } };
const n = (row) => row.naturals_x.length + row.sharps_x.length, eightMid = (EIGHT.x[1] + EIGHT.x[2]) / 2;
const things = [
  [[-6.6, KNOB_Y], `${F.knobs.x.length} knobs`, 'One track each. The ring round it is its loop.'],
  [[MID, KNOB_Y - 27.6], 'Screen', 'The circle of fifths, and the notes you play.'],
  [[KX[7], KNOB_Y - 27.6], `${F.strip.lights} lights`, 'One a beat, in any metre.'],
  [[-6.6, Y(79)], 'Back row', `${n(F.back_row)} keys, ${F.back_row.notes}.`],
  [[-6.6, Y(29)], 'Front row', `${n(F.front_row)} keys, ${F.front_row.notes}.`],
  [[WHEEL.x, H + 6.8], 'Wheel', 'Morphs the sound. Pushed in: volume, stop, sections.'],
  [[eightMid, H + 6.8], 'The eight', `Kinds of chord. With a knob held, its ${T.clips.each_track} clips.`],
];
const vb = [-14, -15, BW + 28, H + 30];
const lead = (x, y0, y1) => `<path d="M${f(x)} ${f(y0)}V${f(y1)}" stroke="#f6f0e6" stroke-width="0.45" opacity="0.7"/>`;
const leads = lead(WHEEL.x, H - 1.6, H + 2.2) + lead(eightMid, H - 1.6, H + 2.2);
shoot('face', `
  <div class="pic"><svg viewBox="${vb.join(' ')}" width="1000" height="${f(1000 * vb[3] / vb[2])}">${dv.device(state)}${leads}${things.map(([at], i) => tag(at, i + 1)).join('')}</svg></div>
  <ol>${things.map(([, name, says], i) => `<li><span class="n">${i + 1}</span><span><b>${name}.</b> ${says}</span></li>`).join('')}</ol>
  <p class="size">${B.width} × ${B.depth} × ${B.height} mm, ${(B.weight / 1000).toFixed(2)} kg. Nothing else on the face.</p>`, `
  .pic { padding-top: 14px; } ol { list-style: none; margin: 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 30px; line-height: 1.32; padding: 10px 0; color: #cfc9bd; } li b { color: #f6f0e6; }
  .n { flex: 0 0 42px; height: 42px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 26px/42px Inter; text-align: center; }
  .size { font-size: 28px; color: #a8a297; padding: 22px 48px 50px; }`);
