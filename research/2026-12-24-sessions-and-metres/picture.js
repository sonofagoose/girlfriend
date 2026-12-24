// "Session View, folded onto eight knobs and eight keys", and a strip that forms any metre.
// A picture of two proposals (D-093, D-094), not of anything decided.
// Run: node picture.js   (Node with Playwright)
const path = require('path');
const lib = '../2026-12-22-model/picture/';
const dv = require(lib + 'device.js'); const { shoot } = require(lib + 'lib.js');
const { middleBox, layoutFromSpec } = require('../../drawings/picture.js');
const { COL, Y, KX, KNOB_Y, WHEEL, EIGHT, f } = dv;
const TILT = Math.cos(18.5 * Math.PI / 180), MID = 131, RED = '#ff3b30', INK = '#f6f0e6';
const empty = { state: 'empty' }, quiet = () => null;
const slots = [{ kind: 'drums', state: 'play', gone: 5.3 }, { kind: 'bass', state: 'play', gone: 5.3 }, { kind: 'chords', state: 'play', gone: 5.3 },
  { kind: 'lead', state: 'play', gone: 10.6 }, empty, { kind: 'mic', state: 'muted' }, empty, empty];
const scene = { key: 'G', mode: 'major', sounding: 'C', dim: 0.35, middle: { kind: 'text', big: ' ', small: [] } };
const base = { bar: 5, beat: 1, light: quiet, slots, scene, types: [], wheel: { col: COL.chords, pos: 10 } };

// The eight, numbered as they are read: far row 1 to 4, near row 5 to 8.
const keyBox = (n) => { const c = (n - 1) % 4, far = n <= 4; return { x: EIGHT.x[c] - EIGHT.w / 2, y: Y(EIGHT.y[far ? 1 : 0] + EIGHT.h / 2), w: EIGHT.w, h: EIGHT.h }; };
const keys = (lit, now, col) => { let s = '', g = '';
  for (const n of lit) { const b = keyBox(n), on = n === now, box = `x="${f(b.x)}" y="${f(b.y)}" width="${b.w}" height="${b.h}" rx="1.2"`;
    s += `<rect ${box} fill="${col}" opacity="${on ? 1 : 0.62}"/>` + (on ? `<rect ${box} fill="none" stroke="#ffffff" stroke-width="0.7"/>` : '');
    g += `<rect ${box} fill="${col}" opacity="${on ? 0.9 : 0.3}"/>`; }
  return `${s}<g filter="url(#glow)">${g}</g>`; };
// The screen's middle mirrors the eight: two rows of four cells.
const onScreen = (cells) => { const m = middleBox(0, 0, layoutFromSpec()), cw = m.w / 4, ch = (m.h - 5.2) / 2; let s = `<rect x="${f(m.x)}" y="${f(m.y)}" width="${f(m.w)}" height="${f(m.h)}" fill="#050507"/>`;
  s += `<text x="0" y="${f(m.y + 3.5)}" text-anchor="middle" font-size="2.9" class="scr">${cells.title}</text>`;
  cells.each.forEach((c, i) => { const x = m.x + (i % 4) * cw + 0.5, y = m.y + 5.0 + Math.floor(i / 4) * ch + 0.4, w = cw - 1, h = ch - 0.8;
    s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="0.7" fill="${c ? c.col : 'none'}" fill-opacity="${c ? (c.now ? 1 : 0.4) : 0}" stroke="${c ? (c.now ? '#ffffff' : c.col) : '#3c3c46'}" stroke-width="${c && c.now ? 0.45 : 0.25}"/>`;
    if (c && c.text) s += `<text x="${f(x + w / 2)}" y="${f(y + h / 2 + 1.25)}" text-anchor="middle" font-size="3.4" class="scr" style="fill:${c.now ? '#0b0b0d' : '#ffffff'}">${c.text}</text>`;
    if (c && c.dots) c.dots.forEach((d, k) => { s += `<circle cx="${f(x + w / 2 + ((k % 4) - 1.5) * 1.25)}" cy="${f(y + h / 2 + (k < 4 ? -0.75 : 0.75))}" r="0.42" fill="${d || '#2e2e36'}"/>`; }); });
  return `<g transform="translate(${MID},${f(KNOB_Y)}) scale(1,${TILT.toFixed(4)})">${s}</g>`; };
const tag = (x, y, n) => `<g><circle cx="${f(x)}" cy="${f(y)}" r="4.7" fill="${INK}"/><text x="${f(x)}" y="${f(y + 2.05)}" text-anchor="middle" font-size="5.8" font-weight="800" style="font-family:Inter;fill:#0b0b0d">${n}</text></g>`;
const held = (x, y, r) => `<circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="none" stroke="${INK}" stroke-width="0.9" stroke-dasharray="2.2 1.4"/>`;

// A: a knob held. Its eight clips are on the eight, and on the screen. Clip 2 is playing.
const G = COL.chords, clip = (bars, now) => ({ col: G, text: bars, now });
const A = `<svg viewBox="-6 -8 274 175" width="1000" height="${f(1000 * 175 / 274)}">${dv.device(base)}${held(KX[2], KNOB_Y + 1.4, 14.6)}${keys([1, 2, 3, 5], 2, G)}`
  + onScreen({ title: 'Chords', each: [clip('4'), clip('4', true), clip('8'), null, clip('16'), null, null, null] })
  + tag(KX[2] - 13, KNOB_Y - 15, 1) + tag(MID + 95, 160.5, 2) + tag(MID + 31, KNOB_Y - 15, 3) + '</svg>';
// B: the wheel held. The eight are the scenes; each cell shows which of the eight tracks play there.
const d = (...k) => [COL.drums, COL.bass, COL.chords, COL.lead, null, COL.mic, null, null].map((c, i) => (k.includes(i) ? c : null));
const sc = (dots, now) => ({ col: '#d9d7cf', dots, now });
const B = `<svg viewBox="96 -8 172 170" width="470" height="${f(470 * 170 / 172)}">${dv.device({ ...base, wheel: { light: () => ({ col: '#ffffff', op: 0.95 }) } })}${held(WHEEL.x, Y(WHEEL.y), 22.4)}${keys([1, 2, 3], 2, '#f1ede4')}`
  + onScreen({ title: 'Sections', each: [sc(d(0, 1, 2)), sc(d(0, 1, 2, 3), true), sc(d(0, 2, 5)), null, null, null, null, null] }) + '</svg>';

// The strip: 80 even lights. One light a beat; a dark light is the bar line. accents: lights that start a beat group.
function strip(name, note, bar, bars, o = {}) {
  const X = (i) => 168 + i * 10.2; let s = '', i = 0;
  for (let b = 0; b < bars; b++) { bar.forEach((v, k) => { const now = o.now === i, red = o.red && b >= o.red[0] && b < o.red[1];
    s += `<circle cx="${X(i)}" cy="22" r="${now ? 4.4 : 3.3}" fill="${now ? '#ffffff' : red ? RED : v === 2 ? '#c9c9d2' : '#6f6f7a'}"/>` + (now ? `<circle cx="${X(i)}" cy="22" r="7" fill="#ffffff" opacity="0.25"/>` : ''); i++; });
    s += `<circle cx="${X(i)}" cy="22" r="3.3" fill="none" stroke="#2c2c34" stroke-width="1"/>`; i++; }
  for (; i < 80; i++) s += `<circle cx="${X(i)}" cy="22" r="3.3" fill="none" stroke="#2c2c34" stroke-width="1"/>`;
  return `<svg viewBox="0 0 1000 44" width="1000" height="44"><text x="48" y="29" font-size="26" font-weight="700" style="font-family:Inter;fill:${INK}">${name}</text><text x="168" y="29" font-size="0"> </text>${s}</svg><p class="sn">${note}</p>`;
}
const strips = strip('4/4', '16 bars, as now. In red: the four bars a click will keep.', [1, 1, 1, 1], 16, { now: 46, red: [4, 8] })
  + strip('3/4', '16 bars of three.', [1, 1, 1], 16, { now: 21 })
  + strip('6/8', 'Two beats of three: 8 bars at a time.', [2, 1, 1, 2, 1, 1], 8, { now: 24 })
  + strip('5/4', '8 bars of five.', [1, 1, 1, 1, 1], 8, { now: 20 })
  + strip('7/8', 'Two, two and three: 8 bars at a time.', [2, 1, 2, 1, 2, 1, 1], 8, { now: 18 });

shoot(path.join(__dirname, 'session-and-metres'), `<h1>Session View, folded onto<br><span>eight knobs and eight keys.</span></h1>
  <div>${A}</div>
  <ol><li><span class="n">1</span><span><b>Hold a knob.</b> It is one track, and its ring is Ableton's pie timer.</span></li>
  <li><span class="n">2</span><span><b>The eight are its eight clips.</b> Lit ones hold a loop. Press one and it starts on the next bar. Press a dark one and the next loop you keep goes there.</span></li>
  <li><span class="n">3</span><span><b>The screen shows the same eight,</b> with each loop's length in bars.</span></li></ol>
  <div class="row"><div>${B}</div><div class="side"><h3>Hold the wheel in</h3><p>Now the eight are eight sections, like Ableton's scenes. Press a lit one and the whole band goes there on the next bar. Press a dark one and everything playing is copied there, ready for a new part.</p></div></div>
  <h2>A strip that forms<br>any time signature</h2>
  <div class="strips">${strips}</div>
  <p class="sum">One light a beat. A dark light is the bar line. 80 lights in an even row, in place of 64 in fixed groups of four.</p>
  <p class="foot">Two proposals, not decided. Drawn at the sizes of the 3D model.</p>`, `
  ol { list-style: none; margin: -6px 0 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 32px; line-height: 1.32; padding: 12px 0; color: #cfc9bd; } li b { color: #f6f0e6; font-weight: 700; }
  .n { flex: 0 0 44px; height: 44px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 27px/44px Inter; text-align: center; }
  .row { display: flex; gap: 30px; padding: 30px 48px 0; align-items: center; } .row svg { border-radius: 14px; background: #121216; } .side p { font-size: 30px; line-height: 1.34; margin-top: 12px; }
  .strips { padding: 0 0 0 0; } .sn { font-size: 25px; color: #a8a297; padding: 0 48px 18px 168px; }
  .sum { font-size: 32px; line-height: 1.32; color: #f6f0e6; padding: 14px 48px 30px; } .foot { font-size: 24px; color: #8f8a80; padding: 0 48px 52px; }`);
