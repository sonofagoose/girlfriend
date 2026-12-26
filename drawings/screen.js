// The screen, five times its size: at rest, and while each thing is held or turned. Its layout, sizes and colours are [screen] in the spec.
const { SPEC, SCENE, PANEL, picture } = require('./lib/picture.js'); const { shoot, standing } = require('./lib/page.js'); const { COL, f } = require('./lib/device.js');
const VW = 440, m = 1.2, G = COL.chords;
const at = (middle, o = {}) => ({ ...SCENE, dim: 0.35, ...o, middle });
const one = (scene, name, says, w = VW) => `<div class="vig"><svg viewBox="${f(-PANEL[0] / 2 - m)} ${f(-PANEL[1] / 2 - m)} ${f(PANEL[0] + 2 * m)} ${f(PANEL[1] + 2 * m)}" width="${w}" height="${f(w * (PANEL[1] + 2 * m) / (PANEL[0] + 2 * m))}">${picture(0, 0, scene)}</svg><h3>${name}</h3><p>${says}</p></div>`;
const bars = ['4', '4', '8', null, '16', null, null, null], playing = 1;
const all = [COL.drums, COL.bass, COL.chords, COL.lead, null, COL.mic, null, null], few = all.map((c, i) => (i === 0 || i === 2 ? c : null));
const section = (dots, now) => ({ col: COL.marks, dots, now });
shoot('screen', `<h1>The screen</h1>
  <div class="big">${one(SCENE, 'At rest', 'The six chords of your key are lit in the circle of fifths, and the chord you play is white. In the middle stand its name, its number in the key, and every note on the staff.', 904)}</div>
  <div class="grid">
  ${one({ key: 'D', mode: 'major', sounding: 'Em', middle: { kind: 'staff', name: 'Em7', numeral: 'ii', figure: '7', notes: ['E3', 'G4', 'B4', 'D5'] } }, 'Another key', 'The six lit chords walk round the circle with it, and the staff changes its sharps.')}
  ${one({ key: 'Am', mode: 'minor', sounding: 'Am', middle: { kind: 'staff', name: 'Am11', numeral: 'i', ext: '11', notes: ['A3', 'C4', 'G4', 'D5'] } }, 'A minor key', 'The same six chords as its major. A rich chord gets its full name.')}
  ${one(at({ kind: 'eight', title: 'Chords', cells: bars.map((t, i) => (t ? { col: G, text: t, now: i === playing } : null)) }), 'A knob held', 'The eight clips of that track, laid out like the eight keys, with the length of each loop in bars.')}
  ${one(at({ kind: 'eight', title: 'Sections', cells: [section(all), section(few, true), null, null, null, null, null, null] }), 'The wheel held', 'The eight sections, with a dot for each track that plays in it.')}
  ${one(at({ kind: 'text', big: 'Glass Lead', small: ['12 of 40'], accent: COL.lead }), 'A sound being tried', 'Its name and its place in the list, in the colour of its kind.')}
  ${one(at({ kind: 'text', big: 'Space', small: ['62%'], bar: 0.62, accent: G }), 'A knob turned', 'Its name and its value.')}
  ${one({ key: 'D', mode: 'major', sounding: '', middle: { kind: 'text', big: 'D major', small: ['chords in the key'] } }, 'KEY held', 'The new key, with the circle at full light.')}
  ${one(at({ kind: 'text', big: '92', big_size: SPEC.screen.layout.fonts.held_number, small: ['4/4, straight'] }), 'TEMPO held', 'Beats a minute, the metre and the feel.')}</div>
  <p class="foot">${PANEL[0]} × ${PANEL[1]} mm in life. ${standing('D-032', 'D-038', 'D-033', 'D-036')} Drawn from the spec.</p>`, `
  .big { padding: 26px 48px 0; } .big p { max-width: 860px; } .grid { display: grid; grid-template-columns: ${VW}px ${VW}px; gap: 44px 24px; padding: 44px 48px 40px; justify-content: space-between; } .vig svg { border-radius: 14px; background: #000; } .vig h3 { margin: 20px 0 8px; } .vig p { font-size: 30px; line-height: 1.34; }
  .foot { font-size: 24px; line-height: 1.4; color: #8f8a80; padding: 0 48px 52px; }`);
