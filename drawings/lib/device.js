// The instrument from above, in mm, y down: y = 0 is its back edge. Every place, size, colour and word comes from the spec, and so does the
// moment it is caught in. What is typed here is only shading.
const { SPEC, PANEL, SCENE, picture, PICTURE_CSS, checkFit } = require('./picture.js');
const f = (n) => (Math.round(n * 100) / 100).toString();
const { body: B, hood: O, inside: IN, face: F, keys: K, knobs: N, colours: C, moment: M, worked: NOW } = SPEC;
const BW = B.width, H = B.depth, MID = BW / 2, CHEEK = B.end_thickness, SLOPE = O.slope_degrees * Math.PI / 180, TILT = Math.cos(SLOPE);
const D = H - B.ends_reach[0], Y = (y) => D - y;                     // from the spec's y, counted from the front of the metal, to the picture's
const hoodAt = (l, n) => [O.origin[0] + l * TILT - n * Math.sin(SLOPE), O.origin[1] + l * Math.sin(SLOPE) + n * TILT];      // a place on the hood: up its slope, and square out of it
const KX = F.knobs.x.map((x) => MID + x), KNOB_R = F.knobs.diameter / 2, UP = F.knobs.up_the_slope;
const KNOB_Y = Y(hoodAt(UP, O.face_top)[0]), KNOB_TOP = Y(hoodAt(UP, F.knobs.rise)[0]);       // the hood leans back, so a knob's top stands nearer than its foot
const WHEEL = { x: MID + F.wheel.centre[0], y: F.wheel.centre[1], r: F.wheel.diameter / 2 };
const EIGHT = { x: F.eight.columns_x.map((x) => MID + x), y: F.eight.rows_y, w: F.eight.cap[0], h: F.eight.cap[1], names: [F.eight.near_row, F.eight.far_row] };
const colX = (c) => EIGHT.x[c];
const METRE = Object.fromEntries(SPEC.strip.metres.map((m) => [m.metre, m]));
const mix = (a, b, share) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - share) + parseInt(b.slice(i, i + 2), 16) * share).toString(16).padStart(2, '0')).join('');
const COL = Object.fromEntries(Object.entries(C).filter(([, v]) => /^#/.test(v))), made = (shape) => SPEC.shapes[shape].colour;
const dark = (c, share) => mix(c, '#000000', share), pale = (c, share) => mix(c, '#ffffff', share);
const BLACK = '#08080a', BOLD = 0.727;                               // an unlit line, and how high Inter's capitals stand in their size

// The strip's lights: one light a beat, and a light left dark is the bar line. Each is dark, waiting, accent, trail, now or keep.
function stripLights({ metre = '4/4', bar = 0, beat = 0, keep = null }) {
  const m = METRE[metre], n = F.strip.lights, out = [];
  for (let b = 0; b < m.bars; b++) {
    m.bar.forEach((v, k) => out.push({ on: keep && b >= keep[0] && b < keep[1] ? 'keep' : v === 2 ? 'accent' : 'waiting', beat: [b, k] }));
    out.push({ on: 'dark' });
  }
  while (out.length < n) out.push({ on: 'dark' });
  if (out.length !== n) throw new Error(`${metre}: ${out.length} lights where the strip has ${n}`);
  const beats = out.filter((l) => l.beat), at = beats.findIndex((l) => l.beat[0] === bar && l.beat[1] === beat), long = SPEC.strip.trail.length;
  beats.forEach((l, i) => { if (i === at) l.on = 'now'; else if (i < at && i >= at - long && l.on !== 'keep') { l.on = 'trail'; l.age = at - i; } });
  return out;
}
// one of them, as a colour
const stripLook = (l) => ({ dark: '#26262c', keep: COL.keep, now: COL.now, trail: dark(COL.now, 1 - SPEC.strip.trail[l.age - 1] / 100) }[l.on] || dark(COL.now, 1 - SPEC.strip.dim[l.on] / 100));

// The eight knobs' states, from the spec's tracks. A ring shows whole windows, because each has one light.
const slotsOf = (loops) => KX.map((_, i) => {
  const t = loops.find((q) => q.knob === i + 1); if (!t) return { state: 'empty' };
  return { kind: t.sound, state: t.muted ? 'muted' : t.in_hand ? 'hand' : 'play', lit: t.lit };
});

const [BODY, END, NAT, SHARP, KNOB] = ['body', 'cheek', 'white_key', 'black_key', 'knob'].map(made);
const stops = (...list) => list.map(([at, col, op]) => `<stop offset="${at}" stop-color="${col}"${op === undefined ? '' : ` stop-opacity="${op}"`}/>`).join('');
const DEFS = `
<linearGradient id="gBody" x1="0" y1="0" x2="0" y2="1">${stops([0, dark(BODY, 0.42)], [0.03, dark(BODY, 0.7)], [1, dark(BODY, 0.77)])}</linearGradient>
<linearGradient id="gFace" x1="0" y1="0" x2="0" y2="1">${stops([0, '#17161a'], [0.5, '#0d0d10'], [1, '#121216'])}</linearGradient>
<linearGradient id="gEnd" x1="0" y1="0" x2="1" y2="0">${stops([0, pale(END, 0.45)], [0.16, pale(END, 0.07)], [0.84, END], [1, pale(END, 0.4)])}</linearGradient>
<linearGradient id="gKey" x1="0" y1="0" x2="0" y2="1">${stops([0, dark(NAT, 0.62)], [0.86, dark(NAT, 0.47)], [1, dark(NAT, 0.3)])}</linearGradient>
<linearGradient id="gPale" x1="0" y1="0" x2="0" y2="1">${stops([0, dark(SHARP, 0.1)], [0.82, SHARP], [1, pale(SHARP, 0.55)])}</linearGradient>
<radialGradient id="gBrass" cx="0.38" cy="0.28" r="0.85">${stops([0, pale(KNOB, 0.5)], [0.35, KNOB], [0.8, dark(KNOB, 0.25)], [1, dark(KNOB, 0.4)])}</radialGradient>
<linearGradient id="gSkirt" x1="0" y1="0" x2="1" y2="0">${stops([0, dark(KNOB, 0.52)], [0.3, KNOB], [0.55, dark(KNOB, 0.32)], [1, dark(KNOB, 0.6)])}</linearGradient>
<radialGradient id="gWheel" cx="0.36" cy="0.26" r="0.95">${stops([0, '#5a6067', 0.95], [0.5, '#2c2f35', 0.95], [1, '#1a1b20', 0.95])}</radialGradient>
<radialGradient id="gDish" cx="0.62" cy="0.72" r="0.9">${stops([0, '#ffffff', 0.16], [0.6, '#ffffff', 0.03], [1, '#000000', 0.18])}</radialGradient>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="ends" x="-300%" y="-20%" width="700%" height="140%"><feGaussianBlur stdDeviation="3.2"/></filter>`;

const CSS = `${PICTURE_CSS}
  .leg { font-family: Inter, sans-serif; font-weight: 700; }
  .print { font-family: Inter, sans-serif; font-weight: 700; }`;

const arc = (cx, cy, r0, r1, a0, a1) => {      // a band from angle a0 to a1, clockwise from the top, in degrees
  const p = (r, a) => [cx + r * Math.sin(a * Math.PI / 180), cy - r * Math.cos(a * Math.PI / 180)];
  const big = a1 - a0 > 180 ? 1 : 0, [x0, y0] = p(r1, a0), [x1, y1] = p(r1, a1), [x2, y2] = p(r0, a1), [x3, y3] = p(r0, a0);
  return `M${f(x0)} ${f(y0)}A${r1} ${r1} 0 ${big} 1 ${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}A${r0} ${r0} 0 ${big} 0 ${f(x3)} ${f(y3)}Z`;
};

// A ring's windows, with a thin wall between two and a thicker one at each quarter.
const [RING0, RING1] = N.ring_from_centre, [THIN, THICK] = N.walls, ONE = 360 / N.windows;
const half = (i) => (i % (N.windows / 4) ? THIN : THICK) / (RING0 + RING1) * 180 / Math.PI;
const WINDOWS = Array.from({ length: N.windows }, (_, i) => arc(0, 0, RING0, RING1, i * ONE + half(i), (i + 1) * ONE - half(i + 1)));

// One knob's ring, flat on the hood's face. slot: { kind, state: 'play' | 'muted' | 'empty' | 'hand', lit (how many windows have gone by), red: true when a click will keep }
function ring(cx, slot) {
  const col = COL[slot.kind], [r0, r1] = N.rim; let s = '', glow = '';
  const window = (d, fill, bright) => { const w = `<path d="${d}" fill="${fill}" transform="translate(${f(cx)},0)"/>`; s += w; if (bright) glow += w; };
  if (slot.state === 'hand' || slot.state === 'muted') { const c = `<circle cx="${f(cx)}" cy="0" r="${f((r0 + r1) / 2)}" fill="none" stroke="${col}" stroke-width="${f(r1 - r0)}"/>`; s += c; glow += c; }
  WINDOWS.forEach((d, i) => {
    if (slot.red) window(d, COL.keep, true);
    else if (slot.state === 'empty' || slot.state === 'hand') window(d, '#1b1b20');
    else if (slot.state === 'muted') window(d, dark(col, 1 - N.dim.muted / 100));
    else window(d, i < slot.lit ? col : dark(col, 1 - N.dim.to_come / 100), i === slot.lit - 1);
  });
  return { s, glow };
}
function brass(cx) {
  const R = KNOB_R, ry = f(R * TILT), y0 = KNOB_Y, y1 = KNOB_TOP, edge = R * 0.956, top = R * 0.86, groove = f(Math.PI * edge / N.grooves);
  let s = `<ellipse cx="${f(cx)}" cy="${f(y1 + 1.5)}" rx="${f(R * 1.075)}" ry="${f(R * 1.025)}" fill="#000" opacity="0.5"/>`;
  s += `<path d="M${f(cx - R)} ${f(y0)}A${R} ${ry} 0 0 1 ${f(cx + R)} ${f(y0)}L${f(cx + R)} ${f(y1)}A${R} ${ry} 0 0 1 ${f(cx - R)} ${f(y1)}Z" fill="url(#gSkirt)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="${R}" ry="${ry}" fill="url(#gBrass)"/>`;
  s += `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="${f(edge)}" ry="${f(edge * TILT)}" fill="none" stroke="${dark(KNOB, 0.6)}" stroke-width="0.7" stroke-dasharray="${groove} ${groove}" opacity="0.8"/>`;
  return s + `<ellipse cx="${f(cx)}" cy="${f(y1)}" rx="${f(top)}" ry="${f(top * TILT)}" fill="url(#gBrass)" stroke="${pale(KNOB, 0.6)}" stroke-width="0.18" stroke-opacity="0.8"/>`;
}

// A line of light: black, or lit in its colour. l: { col, op (how bright, 0 to 1), glow } or null
function lightLine(x, y, w, h, l) {
  const box = (p, fill, op) => `<rect x="${f(x - p)}" y="${f(y - p)}" width="${f(w + 2 * p)}" height="${f(h + 2 * p)}" rx="0.35" fill="${fill}"${op ? ` opacity="${f(op)}"` : ''}/>`;
  return { s: box(0, l ? dark(l.col, 1 - l.op) : BLACK), glow: l && l.glow ? box(0.6, l.col, l.glow) : '' };
}

// Every key by its note: 'C3', 'F♯4'.
const LETTERS = 'CDEFGAB', octaveOf = (row) => +/^C(\d)/.exec(row.notes)[1];
const whiteNote = (row, i) => `${LETTERS[i % 7]}${octaveOf(row) + Math.floor(i / 7)}`;
const sharpNote = (row, i) => { const w = K.sharp_after_white[i]; return `${LETTERS[w % 7]}♯${octaveOf(row) + Math.floor(w / 7)}`; };
const KEYS = Object.fromEntries([F.front_row, F.back_row].flatMap((row) => [...row.naturals.map(([x, y], i) => [whiteNote(row, i), [MID + x, y]]), ...row.sharps.map(([x, y], i) => [sharpNote(row, i), [MID + x, y]])]));

// One row of keys. light(note) says how its line is lit, or gives null
function keyRow(row, light) {
  let s = '', glow = ''; const [y0, y1] = row.cap_y, [w, long] = K.light_line, [sw, sl] = K.sharp, add = (o) => { s += o.s; glow += o.glow; };
  row.naturals_x.forEach((nx, i) => {
    const x = MID + nx, [cw] = K.white_cap;
    s += `<rect x="${f(x - cw / 2)}" y="${f(Y(y1))}" width="${cw}" height="${f(y1 - y0)}" rx="0.9" fill="url(#gKey)" stroke="#0a0a0c" stroke-width="0.35"/>`;
    add(lightLine(x - w / 2, Y(y0 + long), w, long, light(whiteNote(row, i))));
  });
  row.sharps_x.forEach((sx, i) => {
    const x = MID + sx, near = Y(y1 - sl);
    s += `<rect x="${f(x - K.sharp_skirt / 2)}" y="${f(Y(y1))}" width="${K.sharp_skirt}" height="${sl}" rx="0.6" fill="#0b0b0e"/>`;
    s += `<rect x="${f(x - sw / 2)}" y="${f(Y(y1))}" width="${sw}" height="${sl}" rx="1.2" fill="url(#gPale)" stroke="#0a0a0c" stroke-width="0.25"/>`;
    s += `<rect x="${f(x - sw / 2 + 1.15)}" y="${f(Y(y1 - 0.8))}" width="${f(sw - 2.3)}" height="${f(sl - 2.3)}" rx="1" fill="#fff" opacity="0.16"/>`;
    add(lightLine(x - w / 2, near - K.sharp_line, w, K.sharp_line, light(sharpNote(row, i))));
  });
  return { s, glow };
}

function curls(cx, cy, { lines, starts_at: from, long, wide, turn_degrees: twist }, op) {     // the gold lines printed on the deck, and under the wheel
  let d = '';
  for (let k = 0; k < lines; k++) for (let j = 0; j <= 11; j++) {
    const i = j / 11, a = (k * 360 / lines + twist * i * (1.3 - 0.3 * i)) * Math.PI / 180, r = from + long * i;
    d += `${j ? 'L' : 'M'}${f(cx + r * Math.cos(a))} ${f(cy - r * Math.sin(a))}`;
  }
  return `<path d="${d}" fill="none" stroke="${COL.gold}" stroke-width="${wide}" opacity="${op}"/>`;
}
const words = (x, y, high, says, col, fit = '') => `<text x="${f(x)}" y="${f(y)}" text-anchor="middle" font-size="${f(high / BOLD)}" class="print" style="fill:${col}"${fit}>${says}</text>`;
function wheel(st) {
  const W = F.wheel, cx = WHEEL.x, cy = Y(WHEEL.y), R = WHEEL.r, col = st.col || COL.chords, [dw, dh] = W.deck, [mx, my] = W.deck_middle; let s = '', glow = '';
  s += `<rect x="${f(MID + mx - dw / 2)}" y="${f(Y(my + dh / 2))}" width="${dw}" height="${dh}" rx="2.5" fill="#15151a" stroke="#33333c" stroke-width="0.35"/>`;
  s += `<circle cx="${cx}" cy="${f(cy + 0.9)}" r="${R + 0.4}" fill="#000" opacity="0.6"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="url(#gWheel)" stroke="#9aa1a9" stroke-width="0.4" stroke-opacity="0.75"/>`;
  s += curls(cx, cy, W.deck_gold, 0.35) + curls(cx, cy, W.wheel_gold, 0.75);
  const n = SPEC.wheel.lights, from = SPEC.wheel.lights_from_centre;
  for (let j = 0; j < n; j++) {
    const a = (j * 360 / n) * Math.PI / 180, on = st.light ? st.light(j) : j < (st.pos ?? M.wheel) ? { col, op: 1 } : null, x = cx + from * Math.sin(a), y = cy - from * Math.cos(a);
    s += `<circle cx="${f(x)}" cy="${f(y)}" r="1.15" fill="${on ? dark(on.col, 1 - on.op) : dark(st.light ? COL.now : col, 1 - SPEC.wheel.dim / 100)}"/>`;
    if (on) glow += `<circle cx="${f(x)}" cy="${f(y)}" r="1.5" fill="${on.col}" opacity="0.8"/>`;
  }
  s += `<circle cx="${cx}" cy="${cy}" r="${W.dish / 2}" fill="url(#gDish)"/><circle cx="${cx}" cy="${cy}" r="${SPEC.wheel.hub / 2}" fill="url(#gBrass)" stroke="${dark(KNOB, 0.5)}" stroke-width="0.3"/>`;
  W.printed.forEach((says, i) => { s += words(MID + mx, Y(my + W.words_at[i]), W.words_high, says, COL.gold); });
  return { s, glow };
}

// The eight. lit: names lit in the chords' colour, or a function of a key's number, 1 to 8 as they are read, far row first
function eight(lit) {
  const E = F.eight, [lw, lh] = E.line; let s = '', glow = '';
  EIGHT.names.forEach((row, r) => row.forEach((name, c) => {
    const l = typeof lit === 'function' ? lit(c + (r ? 1 : row.length + 1)) : lit.includes(name) ? { col: COL.chords, op: 1, glow: 0.9 } : null, x = colX(c), y = EIGHT.y[r];
    s += `<rect x="${f(x - EIGHT.w / 2)}" y="${f(Y(y + EIGHT.h / 2))}" width="${EIGHT.w}" height="${EIGHT.h}" rx="1.2" fill="url(#gPale)" stroke="#0a0a0c" stroke-width="0.25"/>`;
    const at = lightLine(x - lw / 2, Y(y + (r ? -1 : 1) * SPEC.key_switch.light_at) - lh / 2, lw, lh, l); s += at.s; glow += at.glow;      // the far row is the same cap, turned round
    s += words(x, Y(y + E.words_at[r]), E.words_high[r], name, made('tab_word'));
  }));
  const [back, long, thick] = E.lip_bracket, wide = EIGHT.w + K.gap;
  for (const { word, under } of E.printed_on_the_lip) {                                    // marked by laser on the metal's front lip
    const x = under.map((n) => colX(E.near_row.indexOf(n))).reduce((a, b) => a + b) / under.length, far = back, near = back + thick / 2 - long;
    s += `<path d="M${f(x - wide / 2 + thick / 2)} ${f(Y(near))}V${f(Y(far))}H${f(x + wide / 2 - thick / 2)}V${f(Y(near))}" fill="none" stroke="${COL.marks}" stroke-width="${thick}"/>` + words(x, Y(E.lip_words[0]), E.lip_words[1], word, COL.marks);
  }
  return { s, glow };
}

// The keys' lights, by the spec's rule: a key pressed is white, the notes that sound wear the sound's colour, the key's other notes glow
// dimly, and the rest stay black. zone(note) gives a key's sound where several share the keys.
const HALF = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }, step = (name) => (HALF[name[0]] + (name.includes('♯') ? 1 : 0) - (name.includes('♭') ? 1 : 0) + 12) % 12;
const SCALE = { major: [0, 2, 4, 5, 7, 9, 11], minor: [0, 2, 3, 5, 7, 8, 10] };
function keyLights({ pressed = [], sounding = [], key = M.key, mode = M.mode, zone = () => COL.chords }) {
  const fits = new Set(SCALE[mode].map((n) => (n + step(key)) % 12)); for (const n of [...pressed, ...sounding]) if (!KEYS[n]) throw new Error(`no key plays ${n}`);
  return (note) => (pressed.includes(note) ? { col: COL.now, op: 1, glow: 0.8 } : sounding.includes(note) ? { col: zone(note), op: 1, glow: 0.95 } : fits.has(step(note)) ? { col: zone(note), op: C.key_dim / 100 } : null);
}

// The moment that every picture is caught in, unless a drawing says otherwise.
const inHand = M.tracks.find((t) => t.in_hand).sound;
const MOMENT = { slots: slotsOf(NOW.loops), strip: { metre: `${M.beats_in_a_bar}/4`, bar: M.bar - 1, beat: M.beat - 1 }, light: keyLights({ pressed: NOW.played, sounding: NOW.filled_in }), scene: SCENE, eight: M.eight, wheel: { col: COL[inHand], pos: M.wheel } };

let uid = 0;
// The whole face. st: { slots (the eight knobs), strip: { metre, bar, beat, keep }, light, wheel, eight (names, or a function), scene }
function device(st) {
  let s = '', glow = '', hood = '', hglow = ''; const id = 'd' + (++uid), back = Y(B.metal_depth);
  const add = (o) => { s += o.s; glow += o.glow; };
  s += `<rect x="-1" y="4" width="${BW + 2}" height="${H + 1}" rx="6" fill="#000" opacity="0.7" filter="url(#soft)"/>`;
  for (const x of [1, BW - 4]) s += `<rect x="${x}" y="1" width="3" height="${H - 2}" fill="${END}" opacity="0.6" filter="url(#ends)"/>`;
  s += `<rect x="${CHEEK}" y="${f(back)}" width="${B.metal_width}" height="${B.metal_depth}" fill="url(#gBody)"/>`;
  // the hood, lying back: x from the middle, y down its slope from the knobs' line. The metal's two lips cover the sheets' edges
  const up = (l) => UP - l, box = (wide, high, middle) => [-wide / 2, up(middle + high / 2), wide, high], far = B.metal_width / 2, [near, top] = [O.lips[0], O.length - O.lips[1]];
  hood += `<rect x="${-far}" y="${f(up(top))}" width="${2 * far}" height="${f(top - near)}" fill="url(#gFace)" stroke="#2d2d34" stroke-width="0.3"/>`;
  const [gx, gy, gw, gh] = box(...O.gold, O.gold_middle), [sw, sh] = F.screen.window, sx = F.screen.centre_x, sy = up(F.screen.up_the_slope), g = O.gold_from_screen, r = O.gold_from_knobs;
  const low = Math.min(gy + gh, up(near)), rect = (x0, y0, x1, y1) => `M${f(x0)} ${f(y0)}H${f(x1)}V${f(y1)}H${f(x0)}Z`;
  hood += `<clipPath id="${id}r"><path clip-rule="evenodd" d="${rect(gx, gy, gx + gw, low)} ${rect(sx - sw / 2 - g, sy - sh / 2 - g, sx + sw / 2 + g, sy + sh / 2 + g)} ${F.knobs.x.map((x) => `M${f(x - r)} 0A${r} ${r} 0 1 0 ${f(x + r)} 0A${r} ${r} 0 1 0 ${f(x - r)} 0Z`).join('')}"/></clipPath>`;
  hood += `<g clip-path="url(#${id}r)"><path d="${NOW.rays}" transform="translate(${sx},${f(sy)})" fill="${COL.gold}" opacity="0.85"/></g>`;
  stripLights(st.strip || {}).forEach((l, i) => {
    const [x, y] = F.strip.places[i], c = `<circle cx="${f(x)}" cy="${f(up(y))}" r="${l.on === 'now' ? 1.1 : 0.9}" fill="${stripLook(l)}"/>`;
    hood += c; if (/now|trail|keep/.test(l.on)) hglow += c;
  });
  st.slots.forEach((slot, i) => { const o = ring(F.knobs.x[i], slot); hood += o.s; hglow += o.glow; });
  hood += `<rect x="${f(sx - sw / 2)}" y="${f(sy - sh / 2)}" width="${sw}" height="${sh}" rx="0.4" fill="#050507"/>` + picture(sx, sy, st.scene);
  // the sockets' names, on the metal along the crest
  const [at, high] = SPEC.back.top_names, crest = Y(hoodAt(at, O.strip)[0]);
  const names = `<g transform="translate(${MID},${f(crest)}) scale(1,${TILT.toFixed(4)})">${SPEC.back.sockets.map((q) => words(q.x, 0, high, q.label, COL.marks)).join('')}</g>`;
  const lay = (what) => `<g transform="translate(${MID},${f(KNOB_Y)}) scale(1,${TILT.toFixed(4)})">${what}</g>`;
  s += `${lay(hood)}${names}<g filter="url(#glow)" opacity="0.85">${lay(hglow)}</g>` + KX.map(brass).join('');
  add(keyRow(F.front_row, st.light)); add(keyRow(F.back_row, st.light)); add(wheel(st.wheel || {})); add(eight(st.eight || []));
  for (const x of [0, BW - CHEEK]) s += `<rect x="${x}" y="0" width="${CHEEK}" height="${H}" rx="1.2" fill="url(#gEnd)"/>`;
  return `${s}<g filter="url(#glow)" opacity="0.85">${glow}</g>`;
}

module.exports = { SPEC, MOMENT, KEYS, device, keyLights, arc, stripLights, stripLook, hoodAt, mix, made, DEFS, CSS, COL, D, H, BW, MID, CHEEK, Y, KX, KNOB_Y, KNOB_TOP, TILT, SLOPE, PANEL, WHEEL, EIGHT, METRE, colX, f, checkFit };
