// The face from above, to scale, in the middle of a song, with a number on each thing.
const dv = require('./lib/device.js'); const { tag, shoot } = require('./lib/page.js'); const { cap } = require('../tools/spec.js');
const { SPEC, MOMENT, MID, Y, KNOB_Y, KNOB_TOP, WHEEL, EIGHT, BW, H, f } = dv, { face: F, body: B, back: K, counts: N, tracks: T } = SPEC;
const eightMid = (EIGHT.x[1] + EIGHT.x[2]) / 2, top = -6.6, left = -6.6, below = H + 6.8, row = (r) => (r.cap_y[0] + r.cap_y[1]) / 2;
const things = [
  [[left, KNOB_TOP], `${N.knobs} knobs`, 'One track each. The ring round a knob is its loop.'],
  [[MID, top], 'Screen', 'The circle of fifths, and the notes you play.'],
  [[MID + F.strip.places[F.strip.lights - 5][0], top], `${N.strip} lights`, 'One a beat, in any metre.'],
  [[MID + K.sockets.find((s) => s.id === 'mic').x, top], 'Names of the sockets', 'Read them from the front, plug in at the back.'],
  [[left, Y(row(F.back_row))], 'Back row', `${N.back} keys, ${F.back_row.notes}. Each has a thin line that stays black until it lights.`],
  [[left, Y(row(F.front_row))], 'Front row', `${N.front} keys, ${F.front_row.notes}, with the same line.`],
  [[WHEEL.x, below], 'Wheel', 'Morphs the sound. Pushed in: volume, stop, sections.'],
  [[eightMid, below], 'The eight', `Kinds of chord. Hold a knob and they are its ${T.clips.each_track} clips.`],
];
const vb = [-14, -14, BW + 28, H + 29];
const lead = (x, y0, y1) => `<path d="M${f(x)} ${f(y0)}V${f(y1)}" stroke="#f6f0e6" stroke-width="0.45" opacity="0.7"/>`;
const leads = things.filter(([[, y]]) => y === below || y === top).map(([[x, y]]) => (y === top ? lead(x, top + 4, 0.6) : lead(x, H - 1.6, H + 2.2))).join('');
shoot('face', `
  <div class="pic"><svg viewBox="${vb.join(' ')}" width="1000" height="${f(1000 * vb[3] / vb[2])}">${dv.device(MOMENT)}${leads}${things.map(([at], i) => tag(at, i + 1)).join('')}</svg></div>
  <ol>${things.map(([, name, says], i) => `<li><span class="n">${i + 1}</span><span><b>${cap(name)}.</b> ${says}</span></li>`).join('')}</ol>
  <p class="size">${B.width} × ${B.depth} × ${B.height} mm, ${(B.weight / 1000).toFixed(2)} kg. Nothing else on the face.</p>`, `
  .pic { padding-top: 14px; } ol { list-style: none; margin: 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 30px; line-height: 1.32; padding: 10px 0; color: #cfc9bd; } li b { color: #f6f0e6; }
  .n { flex: 0 0 42px; height: 42px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 26px/42px Inter; text-align: center; }
  .size { font-size: 28px; color: #a8a297; padding: 22px 48px 50px; }`);
