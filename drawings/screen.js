// Renders drawings/screen.png from spec/instrument.toml: the screen's one picture (D-032, owner) divided and
// sized as D-033 proposes, at four times size, at true size and as its real 320 x 240 pixels; beside D-033's
// first alternative; what its middle shows while something is held and the open area with the Key and Voicing
// keys (D-034, proposed); and how the panel's glass fits between knobs 4 and 5 (D-037, proposed).
// Usage: DSF=2 node drawings/screen.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap, cap } = require('../tools/spec.js');
const { picture, checkFit, frame, bandCells, knobCentres, literalLayout, PANEL, PICTURE_CSS, SCENE_AT_REST } = require('./picture.js');
const { openArea } = require('./openarea.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const [D29, D30, D31, D32, D33, D34, D35, D36, D37] = ['D-029', 'D-030', 'D-031', 'D-032', 'D-033', 'D-034', 'D-035', 'D-036', 'D-037'].map((id) => decision(SPEC, id));
const L = D33.layout, F = L.fonts, LL = literalLayout();
const T = { bg: '#0b0b0d', ink: '#ece9e2', dim: '#9a988f', faint: '#4a4a54', metal: '#8c8c96', rec: SPEC.tracks.capturing_colour, accent: '#7fd1ff' };
const TRACK = Object.fromEntries(SPEC.tracks.list.map((t) => [t.id, t]));
const status = (d) => (d.status === 'owner' ? "the owner's" : d.status);
const tag = (d) => `${d.id}, ${status(d)}`;                 // what each mark says about who decided it
const capMm = (size) => f(size * 0.73);                         // Inter's capitals are 0.73 of the font size
const arcmin = (size, cm) => size * 0.73 / (cm * 10 * Math.tan(Math.PI / 180 / 60));

// What the middle shows during each hold (D-034). The loop plays on in every one of them.
const HELD = [
  { who: 'Holding Key, one step clockwise from G', rule: D34.holds[3], scene: {
    key: 'D', mode: 'major', sounding: null, middle: { kind: 'staff', name: 'D major' } } },
  { who: 'Holding Voicing, one step up from root position', rule: D34.holds[4], scene: {
    key: 'G', mode: 'major', sounding: 'C',
    middle: { kind: 'staff', name: 'C/E', strip: { items: ['R', '1', '2'], at: 1 }, notes: ['E3', 'G4', 'C5'] } } },
  { who: 'Holding Master', rule: D34.holds[2], scene: {
    key: 'G', mode: 'major', sounding: 'C', dim: 0.35, middle: { kind: 'text', big: '96 BPM', big_size: F.held_number, small: ['Tempo'] } } },
  { who: `Holding the ${TRACK.chords.name} knob`, rule: D34.holds[1], scene: {
    key: 'G', mode: 'major', sounding: 'C', dim: 0.35, middle: { kind: 'text', big: 'Glass Keys', small: [TRACK.chords.name], accent: TRACK.chords.colour } } },
];

// Geometry of the division, worked out from the spec: how far the corner lines miss the centre, and how much
// larger the side cells are than the top ones in each band.
function division(layout) {
  const { rects } = frame(layout), [W2, H2] = rects[0], [mw, mh] = rects[2];
  const miss = Math.abs(W2 * mh - H2 * mw) / Math.hypot(W2 - mw, H2 - mh);
  const area = (pts) => Math.abs(pts.reduce((a, p, i) => { const q = pts[(i + 1) % pts.length]; return a + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
  // per band: the side cells' areas against the top cells', as [least, most] percent larger
  const larger = [0, 1].map((band) => {
    const cells = bandCells(layout, band), top = cells.filter((c) => c.side === 0).map((c) => area(c.pts)), side = cells.filter((c) => c.side === 1).map((c) => area(c.pts));
    return [Math.min(...side) / Math.max(...top) - 1, Math.max(...side) / Math.min(...top) - 1].map((r) => Math.round(r * 100));
  });
  return { miss, larger };
}

// Numbered marks on the large picture, in the picture's mm from its centre: [n, mark x, y, pointed-at x, y].
// Marks 1 to 4 sit outside the picture with a line to what they name; 5 to 7 sit in clear space in the middle,
// 6 with a line to the figure and 7 with a line to the bass note.
const { rects: R0 } = frame(L);
const MITRE = (t) => [R0[0][0] + t * (R0[2][0] - R0[0][0]), R0[0][1] + t * (R0[2][1] - R0[0][1])];   // the bottom-right corner line
const MARKS = [[1, 21.0, -20.6, 21.0, -17.3], [2, -6.0, -20.6, -6.0, -17.3], [3, -29.2, -3.6, -21.7, -3.6], [4, ...MITRE(-0.22), ...MITRE(0.15)],
  [5, 7.2, -9.8], [6, 6.4, 2.04, -0.1, 2.04], [7, 10.0, 2.04, 3.5, 6.4]];
const MARK_TEXT = [
  `The key's six chords, each lit in its function's colour from the owner's app (${tag(D33)}). Key of G: G is I, C is IV, D is V.`,
  `The chord sounding lights white, as a pressed key does: C (${tag(D33)}).`,
  `Majors outside, their relative minors inside (${tag(D31)}). Every key keeps its place, C at the top (${tag(D33)}).`,
  `At each corner one line runs from the screen's corner to the middle's corner, like a picture frame's mitre (${tag(D33)}).`,
  `The chord's name over the staves, as in D-030's option D (the owner's), alone on the top row (${tag(D33)}).`,
  `Its numeral and figure between the staves: IV6, the IV chord in first inversion (${tag(D29)}; placed by ${D33.id}).`,
  `Each note on the staff of its pitch (${tag(D36)}): G4 and C5 on the treble staff, E3 on the bass. The staves carry the key's signature, where the owner's app shows each chord's own (${tag(D33)}).`,
];

(async () => {
  const W = 300, M = 16;
  const browser = await chromium.launch();
  // the real pixels: the picture at 320 x 240, one CSS pixel each
  const px = await browser.newPage({ viewport: { width: 320, height: 240 }, deviceScaleFactor: 1 });
  await px.setContent(`<html><body style="margin:0;background:#000"><svg xmlns="http://www.w3.org/2000/svg" viewBox="${f(-PANEL[0] / 2)} ${f(-PANEL[1] / 2)} ${PANEL[0]} ${PANEL[1]}" width="320" height="240"><style>${PICTURE_CSS}</style>${picture(0, 0, SCENE_AT_REST)}</svg></body></html>`);
  await px.waitForTimeout(300);
  const pixels = (await px.screenshot({ type: 'png' })).toString('base64');
  await px.close();

  const named = [[D30, 'the panel'], [D32, 'its one view'], [D33, 'how it is laid out and coloured'], [D34, 'the holds'], [D36, 'notes on the staff of their pitch'], [D37, 'the glass under the light board']];
  const list = (xs) => xs.map(([d, what]) => `${what} (${d.id})`).join(', ').replace(/, ([^,]*)$/, ' and $1');
  const owned = named.filter(([d]) => d.status === 'owner'), rest = named.filter(([d]) => d.status !== 'owner');
  const subtitle = [owned.length ? `${cap(list(owned))} ${owned.length > 1 ? 'are' : 'is'} the owner's` : '', rest.length ? `${owned.length ? '' : 'All '}${list(rest)} ${rest.length > 1 ? 'are' : 'is'} proposed` : ''].filter(Boolean).join('; ') + '.';
  // a line of 4.7 px Inter averages about 2.3 mm a character; wrap to the room there is, at 2.45 to be safe
  const fitWrap = (s, width, x) => wrap(s, Math.min(width, Math.floor((W - M - x) / 2.45)));
  let body = '', y = 19.5 + fitWrap(subtitle, 120, M).length * 5.4 + 6;
  // maxw: the room a label has, which checkFit() measures in the browser
  const text = (x, yy, s, cls = 'lab', anchor = 'start', maxw) => `<text x="${f(x)}" y="${f(yy)}" text-anchor="${anchor}" class="${cls}"${maxw ? ` data-maxw="${f(maxw)}"` : ''}>${esc(s)}</text>`;
  const para = (s, x, yy, width, cls = 'lab', lh = 6.0) => { let out = ''; const lines = fitWrap(s, width, x); lines.forEach((line, i) => { out += text(x, yy + i * lh, line, cls, 'start', W - M - x); }); return { svg: out, h: lines.length * lh }; };
  const mark = (cx, cy, n) => `<circle cx="${f(cx)}" cy="${f(cy)}" r="3.4" fill="${T.bg}" stroke="${T.ink}" stroke-width="0.5"/><text x="${f(cx)}" y="${f(cy + 1.55)}" text-anchor="middle" class="tagn">${n}</text>`;

  // 1. at rest, four times size
  body += text(M, y, 'At rest, four times size', 'sub');
  y += 13;                                         // room for the marks above the picture
  const K = 4, bw = PANEL[0] * K, bh = PANEL[1] * K, bx = (W - bw) / 2;
  body += `<g transform="translate(${f(bx + bw / 2)} ${f(y + bh / 2)}) scale(${K})">${picture(0, 0, SCENE_AT_REST)}</g>`;
  for (const [n, mx, my, tx, ty] of MARKS) {
    const cx = bx + bw / 2 + mx * K, cy = y + bh / 2 + my * K;
    if (tx !== undefined) {
      const px2 = bx + bw / 2 + tx * K, py2 = y + bh / 2 + ty * K, d = Math.hypot(px2 - cx, py2 - cy);
      body += `<line x1="${f(cx + (px2 - cx) * 3.4 / d)}" y1="${f(cy + (py2 - cy) * 3.4 / d)}" x2="${f(px2)}" y2="${f(py2)}" stroke="${T.ink}" stroke-width="0.4"/><circle cx="${f(px2)}" cy="${f(py2)}" r="1.0" fill="${T.ink}" stroke="${T.bg}" stroke-width="0.45"/>`;
    }
    body += mark(cx, cy, n);
  }
  y += bh + 14;
  MARK_TEXT.forEach((s, i) => {
    body += `<circle cx="${f(M + 3.2)}" cy="${f(y - 1.8)}" r="2.9" fill="none" stroke="${T.dim}" stroke-width="0.45"/><text x="${f(M + 3.2)}" y="${f(y - 0.25)}" text-anchor="middle" class="tagn" style="fill:${T.dim}">${i + 1}</text>`;
    const p = para(s, M + 9, y, 116, 'labw', 5.6);
    body += p.svg;
    y += p.h + 1.0;
  });
  y += 8;

  // 2. true size and the real pixels
  body += text(M, y, 'True size, and its real pixels (320 x 240) at twice size', 'sub');
  y += 6;
  body += `<g transform="translate(${f(M + PANEL[0] / 2)} ${f(y + PANEL[1] / 2)})">${picture(0, 0, SCENE_AT_REST)}</g>`;
  const pxX = M + PANEL[0] + 10;
  body += `<image href="data:image/png;base64,${pixels}" x="${f(pxX)}" y="${f(y)}" width="${f(PANEL[0] * 2)}" height="${f(PANEL[1] * 2)}" style="image-rendering: pixelated"/>`;
  const noteX = pxX + PANEL[0] * 2 + 8, noteW = W - M - noteX;
  const pxTall = (size) => Math.round(size * 0.73 / SPEC.hood.compass.pixel);
  const sizes = `Capitals: the chord's name ${capMm(F.name)} mm (${pxTall(F.name)} pixels), its numeral ${capMm(F.numeral)}, the border's names ${capMm(F.major)} for majors and ${capMm(F.minor)} for minors. `
    + `At 60 cm that is ${f(arcmin(F.name, 60))}, ${f(arcmin(F.numeral, 60))}, ${f(arcmin(F.major, 60))} and ${f(arcmin(F.minor, 60))} minutes of arc; standards ask for 16 where reading matters and accept 10 where it is not time-critical (S-23). `
    + `Staff lines ${L.staff_space} mm apart, ${Math.round(L.staff_space / SPEC.hood.compass.pixel)} pixels (the owner's app: ${decision(SPEC, 'D-028').app_staff_space} mm).`;
  const sz = para(sizes, noteX, y + 4, Math.floor(noteW / 2.25), 'lab', 5.6);
  body += sz.svg;
  y += Math.max(PANEL[1] * 2, sz.h) + 12;

  // 3. D-033 beside its first alternative, every line at the centre
  body += text(M, y, `The division (${D33.id}, ${status(D33)}) beside its first alternative, at twice size`, 'sub');
  y += 7;
  const K1 = 2, w1 = PANEL[0] * K1, h1 = PANEL[1] * K1, gap1 = 14, x1a = (W - 2 * w1 - gap1) / 2, x1b = x1a + w1 + gap1;
  const dv = division(L), dl = division(LL);
  body += `<g transform="translate(${f(x1a + w1 / 2)} ${f(y + h1 / 2)}) scale(${K1})">${picture(0, 0, SCENE_AT_REST)}</g>`;
  body += `<g transform="translate(${f(x1b + w1 / 2)} ${f(y + h1 / 2)}) scale(${K1})">${picture(0, 0, SCENE_AT_REST, LL)}</g>`;
  const capA = `${D33.id}: side bands ${L.side_ratio} times as thick as the top ones, so the side names fit as large as the top ones. The corner lines miss the centre by ${f(dv.miss)} mm, and side cells come out ${dv.larger[0][0]} to ${dv.larger[0][1]}% larger than top ones in the outer band, ${dv.larger[1][0]} to ${dv.larger[1][1]}% in the inner. Capitals ${capMm(F.major)} and ${capMm(F.minor)} mm.`;
  const midW = (lay) => 2 * frame(lay).rects[2][0];
  const capB = `Taken literally: every line through the centre, every cell in a band the same size. Capitals ${capMm(LL.fonts.major)} and ${capMm(LL.fonts.minor)} mm (${f(arcmin(LL.fonts.major, 60))} and ${f(arcmin(LL.fonts.minor, 60))} minutes of arc at 60 cm). Its middle is ${f(midW(LL))} mm wide against ${f(midW(L))}, more room along the staves.`;
  const pa = para(capA, x1a, y + h1 + 6, 44, 'lab', 5.4), pb = para(capB, x1b, y + h1 + 6, 44, 'lab', 5.4);
  body += pa.svg + pb.svg;
  if (dl.miss > 0.01) throw new Error(`the literal alternative's corner lines miss the centre by ${dl.miss} mm`);
  y += h1 + 6 + Math.max(pa.h, pb.h) + 8;

  // 4. the holds
  body += text(M, y, `While something is held (${D34.id}, ${status(D34)})`, 'sub');
  y += 4;
  const holdsText = `${D34.grammar} ${D34.screen}`;
  const hp = para(holdsText, M, y + 4, 118, 'lab', 5.6);
  body += hp.svg;
  y += 4 + hp.h + 4;
  const K2 = 2, cw2 = PANEL[0] * K2, ch2 = PANEL[1] * K2, colX = [M + 6, W - M - 6 - cw2];
  for (let r = 0; r < 2; r++) {
    let rowH = 0;
    for (let c = 0; c < 2; c++) {
      const h = HELD[r * 2 + c], x = colX[c];
      body += text(x, y + 4, h.who, 'labw');
      body += `<g transform="translate(${f(x + cw2 / 2)} ${f(y + 7 + ch2 / 2)}) scale(${K2})">${picture(0, 0, h.scene)}</g>`;
      const p = para(cap(h.rule) + '.', x, y + 7 + ch2 + 6, 44, 'lab', 5.4);
      body += p.svg;
      rowH = Math.max(rowH, 7 + ch2 + 6 + p.h);
    }
    y += rowH + 6;
  }
  y += 4;

  // 5. the open area, as it stands and with D-034
  body += text(M, y, `The open area: as it stands (D-023), and with ${D34.id}`, 'sub');
  y += 8;
  const K3 = 1.25, wheelCol = TRACK.mic.colour;
  let areaH = 0, glow = '';
  for (const [i, variant] of [[0, 'roller'], [1, 'holds']]) {
    const probe = openArea(SPEC, (x) => x, (yy) => yy, 1, variant, T, wheelCol).bounds;
    const ox = i === 0 ? M : W / 2 + 4, oy = y + 4;
    const X = (x) => ox + (x - probe.x0) * K3, Y = (yy) => oy + (probe.y1 - yy) * K3;
    const oa = openArea(SPEC, X, Y, K3, variant, T, wheelCol);
    body += text(ox, y, variant === 'roller' ? 'As it stands: the voicing roller' : `${D34.id} (${status(D34)}): Key above Voicing, in the roller's place`, 'labw');
    body += oa.svg; glow += oa.glow;
    areaH = Math.max(areaH, (probe.y1 - probe.y0) * K3 + 8);
  }
  y += areaH + 4;
  const extra = [
    ['Taps', D34.taps.map((t) => cap(t)).join('. ') + '.'],
    ['Feel', `${D34.steps} (${D35.id}, ${status(D35)}: ${D35.title.toLowerCase()}.)`],
    ['Removes', D34.removes.join('; ') + '.'],
    ['Tempo', D34.tempo_key],
    ['For the hand', D34.human],
    ['Placement', D34.placement],
    ['Cost', D34.cost],
    ['Rules', `${D34.rules.length} more in the spec: one hold at a time, what counts as a tap, a 40 ms grace either side of a hold, the wheel's press, notes while Key is held, when a new key lands and what loops do, what chords in the key means, and what a touched knob shows.`],
  ];
  for (const [label, s] of extra) { const p = para(`${label}: ${s}`, M, y, 118, 'lab', 5.6); body += p.svg; y += p.h + 1.5; }
  y += 8;

  // 6. how the glass fits between knobs 4 and 5 (D-037)
  body += text(M, y, `How the panel's glass fits between knobs 4 and 5 (${D37.id}, ${status(D37)}), plan at ${f(2.2)} times size`, 'sub');
  y += 6;
  const KN = SPEC.hood.knobs, CO = SPEC.hood.compass, cs = knobCentres(), k4 = cs[3], k5 = cs[4], mid = SPEC.body.width / 2;
  const K4 = 2.2, x0 = k4 - 14, x1 = k5 + 14, gx = (W - (x1 - x0) * K4) / 2, gh = SPEC.hood.depth, gy = y + 4;
  const GX = (x) => gx + (x - x0) * K4, GY = (v) => gy + (gh / 2 + v) * K4;     // v: mm from the knobs' centre line
  const ringOuter = KN.ring_radius + KN.ring_light, [pw, ph] = CO.picture_size, [gw, ghh] = CO.panel_glass;
  const farBorder = 1.5, glassX0 = mid - pw / 2 - farBorder;                     // the ledge at the right-hand end
  let g = `<rect x="${f(GX(x0))}" y="${f(GY(-gh / 2))}" width="${f((x1 - x0) * K4)}" height="${f(gh * K4)}" fill="#1c1c23"/>`;
  g += `<rect x="${f(GX(glassX0))}" y="${f(GY(-ghh / 2))}" width="${f(gw * K4)}" height="${f(ghh * K4)}" fill="${T.accent}" fill-opacity="0.08" stroke="${T.accent}" stroke-width="0.5" stroke-dasharray="2 1.4"/>`;
  const [wmS, wmF] = CO.window_margin || CO.proposed.window_margin;            // sides and back; front edge
  const wx0 = mid - pw / 2 - wmS, ww = pw + 2 * wmS, wy0 = -ph / 2 - wmS, wh = ph + wmS + wmF;
  g += `<rect x="${f(GX(wx0))}" y="${f(GY(wy0))}" width="${f(ww * K4)}" height="${f(wh * K4)}" fill="#0d0d10" stroke="${T.ink}" stroke-width="0.4"/>`;
  g += `<rect x="${f(GX(mid - pw / 2))}" y="${f(GY(-ph / 2))}" width="${f(pw * K4)}" height="${f(ph * K4)}" fill="#16161c" stroke="${T.dim}" stroke-width="0.3" stroke-dasharray="1 0.8"/>`;
  g += text(GX(mid), GY(-7) + 1.6, 'picture (dashed) in the window (solid)', 'labw', 'middle', pw * K4 - 4);
  g += text(GX(glassX0 + gw) - 1.5, GY(-ghh / 2) - 1.3, 'glass, ledge at this end', 'lab', 'end');   // in the board, just behind the glass
  // where the glass runs under knob 5's ring, shaded
  g += `<clipPath id="ring5"><circle cx="${f(GX(k5))}" cy="${f(GY(0))}" r="${f(ringOuter * K4)}"/></clipPath>`;
  g += `<rect x="${f(GX(glassX0))}" y="${f(GY(-ghh / 2))}" width="${f(gw * K4)}" height="${f(ghh * K4)}" fill="${T.accent}" fill-opacity="0.3" clip-path="url(#ring5)"/>`;
  for (const cx of [k4, k5]) {
    for (let j = 0; j < KN.ring_leds; j++) {
      const th = (225 - j * (KN.ring_arc_degrees / (KN.ring_leds - 1))) * Math.PI / 180;
      g += `<circle cx="${f(GX(cx + KN.ring_radius * Math.cos(th)))}" cy="${f(GY(-KN.ring_radius * Math.sin(th)))}" r="${f(KN.ring_light * K4)}" fill="#55555f"/>`;
    }
    g += `<circle cx="${f(GX(cx))}" cy="${f(GY(0))}" r="${f(KN.diameter / 2 * K4)}" fill="#23232b" stroke="${T.metal}" stroke-width="0.5"/>`;
    g += `<circle cx="${f(GX(cx))}" cy="${f(GY(0))}" r="${f(ringOuter * K4)}" fill="none" stroke="${T.faint}" stroke-width="0.4" stroke-dasharray="1 1"/>`;
  }
  // the clearance between knob 4's lights and the picture, on the knobs' centre line, named inside the picture
  const clear = mid - pw / 2 - (k4 + ringOuter), reach = glassX0 + gw - (k5 - ringOuter);
  const tick = (x) => `<line x1="${f(GX(x))}" y1="${f(GY(0) - 1.3)}" x2="${f(GX(x))}" y2="${f(GY(0) + 1.3)}" stroke="${T.ink}" stroke-width="0.4"/>`;
  g += `<line x1="${f(GX(k4 + ringOuter))}" y1="${f(GY(0))}" x2="${f(GX(mid - pw / 2))}" y2="${f(GY(0))}" stroke="${T.ink}" stroke-width="0.4"/>` + tick(k4 + ringOuter) + tick(wx0) + tick(mid - pw / 2);
  g += text(GX(mid - pw / 2) + 2.2, GY(0) + 1.6, `${f(clear - wmS)} mm to the window, ${f(clear)} to the picture,`, 'labw', 'start', pw * K4 - 4.4);
  g += text(GX(mid - pw / 2) + 2.2, GY(0) + 7.2, "from knob 4's lights", 'labw', 'start', pw * K4 - 4.4);
  // how far the glass reaches under knob 5's ring, named below the board with a line up to the shading
  const footX = glassX0 + gw - 1.8, tipV = Math.sqrt(ringOuter ** 2 - (k5 - footX) ** 2) - 1.2;
  g += `<line x1="${f(GX(footX))}" y1="${f(GY(gh / 2) + 6)}" x2="${f(GX(footX))}" y2="${f(GY(tipV))}" stroke="${T.ink}" stroke-width="0.4"/><circle cx="${f(GX(footX))}" cy="${f(GY(tipV))}" r="1.0" fill="${T.ink}" stroke="${T.bg}" stroke-width="0.45"/>`;
  g += text(GX(footX) - 1.6, GY(gh / 2) + 7.6, `the glass reaches ${f(reach)} mm under knob 5's ring (shaded)`, 'labw', 'end');
  body += g;
  y = gy + gh * K4 + 16;
  for (const s of [D37.what, `Fit: ${D37.fit}`, `Cost: ${D37.cost}`]) { const p = para(s, M, y, 118, 'lab', 5.6); body += p.svg; y += p.h + 1.5; }
  y += 6;

  const H_total = y + 10;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: ${T.ink}; }
    .head { font-size: 7.5px; font-weight: 600; }
    .sub { font-size: 6px; font-weight: 700; }
    .lab { font-size: 4.7px; fill: ${T.dim}; }
    .labw { font-size: 4.7px; fill: ${T.ink}; }
    .tagn { font-size: 4.2px; font-weight: 700; }
    ${PICTURE_CSS}
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="12" text-anchor="middle" class="head">The screen: one picture</text>
  ${para(subtitle, M, 19.5, 120, 'lab', 5.4).svg}
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision}. Key of G, C/E sounding, unless a panel says otherwise.</text>
  </svg>`;
  const out = path.join(__dirname, 'screen');
  fs.writeFileSync(out + '.svg', svg);
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(400);
  const over = await checkFit(page);
  if (over.length) throw new Error('text overflows its room: ' + over.join('; '));
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', W * 4, 'x', Math.ceil(H_total * 4));
})();
