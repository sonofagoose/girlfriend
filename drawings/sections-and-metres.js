// Clips under a held knob, sections under the held wheel, how a second section is made, and the strip in every metre the spec lists.
const dv = require('./lib/device.js'); const { tag, shoot, standing } = require('./lib/page.js'); const { SCENE, PANEL, picture } = require('./lib/picture.js'); const { cap, inWords } = require('../tools/spec.js');
const { SPEC, COL, MID, Y, KX, KNOB_Y, WHEEL, EIGHT, METRE, f } = dv, INK = '#f6f0e6';
const { count: TRACKS, clips: CLIPS, sections: SECTIONS } = SPEC.tracks;
const empty = { state: 'empty' }, play = (kind, lit = 6) => ({ kind, state: 'play', lit });
const slots = [play('drums'), play('bass'), play('chords'), play('lead', 11), empty, { kind: 'mic', state: 'muted' }, empty, empty];
const base = { strip: { bar: 5, beat: 1 }, light: () => null, slots, scene: SCENE, wheel: { col: COL.chords, pos: 10 } };
const held = (x, y, r) => `<circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="none" stroke="${INK}" stroke-width="0.9" stroke-dasharray="2.2 1.4"/>`;
const pressed = (n) => { const e = EIGHT, far = n <= 4, c = (n - 1) % 4; return `<rect x="${f(e.x[c] - e.w / 2 - 1.1)}" y="${f(Y(e.y[far ? 1 : 0] + e.h / 2) - 1.1)}" width="${f(e.w + 2.2)}" height="${f(e.h + 2.2)}" rx="2" fill="none" stroke="${INK}" stroke-width="0.9" stroke-dasharray="2.2 1.4"/>`; };
// lit: the eight's lit keys; now: the one that plays
const keysLit = (lit, now, col) => (n) => (n === now ? { col, op: 1, glow: 0.9 } : lit.includes(n) ? { col, op: CLIPS.dim / 100 } : null);
const scene = (title, cells) => ({ ...SCENE, dim: 0.35, middle: { kind: 'eight', title, cells } });

// a knob held: its eight clips, on the eight and on the screen. The second is playing
const G = COL.chords, bars = { 1: '4', 2: '4', 3: '8', 5: '16' }, clips = Object.keys(bars).map(Number);
const cells = Array.from({ length: CLIPS.each_track }, (_, i) => (bars[i + 1] ? { col: G, text: bars[i + 1], now: i + 1 === 2 } : null));
const A = `<svg viewBox="-6 -8 274 175" width="1000" height="${f(1000 * 175 / 274)}">${dv.device({ ...base, eight: keysLit(clips, 2, G), scene: scene('Chords', cells) })}${held(KX[2], KNOB_Y + 1.4, 14.6)}`
  + `${tag([KX[2] - 13, KNOB_Y - 15], 1)}${tag([(EIGHT.x[1] + EIGHT.x[2]) / 2, 160.5], 2)}${tag([MID + 31, KNOB_Y - 15], 3)}</svg>`;

// the wheel held: the eight are the sections; each cell shows which of the eight tracks play there
const KINDS = ['drums', 'bass', 'chords', 'lead', null, 'mic', null, null];
if (KINDS.length !== TRACKS) throw new Error('a dot for each track');
const dots = (...on) => KINDS.map((k, i) => (on.includes(i) ? COL[k] : null));
const sections = (has, now) => scene('Sections', Array.from({ length: SECTIONS.count }, (_, i) => (has[i + 1] ? { col: COL.marks, dots: has[i + 1], now: i + 1 === now } : null)));
const VW = 440, inWhite = { light: () => ({ col: COL.now, op: 1 }) };
const show = (st, view, extra) => `<svg viewBox="${view.map(f).join(' ')}" width="${VW}" height="${f(VW * view[3] / view[2])}">${dv.device(st)}${extra}</svg>`;
const onScreen = (sc) => `<svg class="scrn" viewBox="${f(-PANEL[0] / 2 - 1)} ${f(-PANEL[1] / 2 - 1)} ${f(PANEL[0] + 2)} ${f(PANEL[1] + 2)}" width="${VW}" height="${f(VW * (PANEL[1] + 2) / (PANEL[0] + 2))}">${picture(0, 0, sc)}</svg>`;
const eightView = [149, Y(57), 107.4, 60], knobView = [5, 1.2, 107.4, 60];
const wheelHeld = held(WHEEL.x, Y(WHEEL.y), 22.4), verse = dots(0, 1, 2, 3), thin = dots(0, 2);
const copy = show({ ...base, wheel: inWhite, eight: keysLit([1, 2], 2, COL.now) }, eightView, wheelHeld + pressed(2)) + onScreen(sections({ 1: verse, 2: verse }, 2));
const off = (kind) => ({ kind, state: 'muted' }), muted = [play('drums'), off('bass'), play('chords'), off('lead'), empty, off('mic'), empty, empty];
const away = show({ ...base, slots: muted }, knobView, held(KX[1], KNOB_Y + 1.4, 14.6) + held(KX[3], KNOB_Y + 1.4, 14.6)) + onScreen(sections({ 1: verse, 2: thin }, 2));

// the strip in a metre: one light a beat, and a dark light is the bar line
function strip(metre, at, keep) {
  const m = METRE[metre], X = (i) => 132 + i * 10.3;
  const s = dv.stripLights({ metre, ...at, keep }).map((l, i) => (l.on === 'dark' ? `<circle cx="${X(i)}" cy="22" r="3.3" fill="none" stroke="#2c2c34" stroke-width="1"/>`
    : `<circle cx="${X(i)}" cy="22" r="${l.on === 'now' ? 4.4 : 3.3}" fill="${dv.stripLook(l)}"/>` + (l.on === 'now' ? `<circle cx="${X(i)}" cy="22" r="7" fill="#ffffff" opacity="0.25"/>` : ''))).join('');
  return `<svg viewBox="0 0 1000 44" width="1000" height="44"><text x="48" y="31" font-size="26" font-weight="700" style="font-family:Inter;fill:${INK}">${metre}</text>${s}</svg><p class="sn">${cap(m.shows)}.${keep ? ` In red, the ${inWords(keep[1] - keep[0])} bars a click will keep.` : ''}</p>`;
}
const AT = { '4/4': [{ bar: 11, beat: 2 }, [4, 8]], '3/4': [{ bar: 7, beat: 0 }], '5/4': [{ bar: 4, beat: 0 }], '6/8': [{ bar: 4, beat: 0 }], '7/8': [{ bar: 2, beat: 4 }] };
const strips = Object.keys(METRE).map((m) => strip(m, ...(AT[m] || [{ bar: 1, beat: 0 }]))).join('');
const li = (n, name, says) => `<li><span class="n">${n}</span><span><b>${name}</b> ${says}</span></li>`;
shoot('sections-and-metres', `<h1>Session View, folded onto<br><span>eight knobs and eight keys.</span></h1>
  <div>${A}</div>
  <ol>${li(1, 'Hold a knob.', "It is one track, and its ring is Ableton's pie timer.")}
  ${li(2, `The eight are its ${inWords(CLIPS.each_track)} clips.`, 'A lit one holds a loop. Press it and it takes over on the next bar. Press a dark one, and the next loop you keep goes there.')}
  ${li(3, 'The screen shows the same eight,', 'with the length of each loop in bars.')}</ol>
  <h2>Hold the wheel in, and the<br>eight are ${inWords(SECTIONS.count)} sections</h2>
  <div class="grid"><div class="vig">${copy}<h3>Copy</h3><p>Press a dark one. Everything playing is copied there, and nobody hears a change. The dots are the tracks that play.</p></div>
  <div class="vig">${away}<h3>Take away</h3><p>Let go and click knobs off. That is your second section, and it remembers. Press a lit one to go back.</p></div></div>
  <h2>One strip of lights<br>for any time signature</h2>
  <div>${strips}</div>
  <p class="sum">One light a beat. A dark light is the bar line.</p>
  <p class="foot">${standing('D-093', 'D-094', 'D-095')} Drawn to scale from the spec.</p>`, `
  ol { list-style: none; margin: -6px 0 0; padding: 0 48px; } li { display: flex; gap: 20px; font-size: 32px; line-height: 1.32; padding: 12px 0; color: #cfc9bd; } li b { color: #f6f0e6; font-weight: 700; }
  .n { flex: 0 0 44px; height: 44px; border-radius: 50%; background: #f6f0e6; color: #0b0b0d; font: 800 27px/44px Inter; text-align: center; }
  .grid { display: grid; grid-template-columns: 440px 440px; gap: 48px 24px; padding: 0 48px 10px; justify-content: space-between; } .vig svg { border-radius: 14px; background: #121216; } .vig svg.scrn { margin-top: 14px; } .vig h3 { margin: 22px 0 8px; } .vig p { font-size: 30px; line-height: 1.34; }
  .sn { font-size: 25px; color: #a8a297; padding: 0 48px 18px 128px; } .sum { font-size: 32px; line-height: 1.32; color: #f6f0e6; padding: 14px 48px 30px; } .foot { font-size: 24px; line-height: 1.4; color: #8f8a80; padding: 0 48px 52px; }`);
