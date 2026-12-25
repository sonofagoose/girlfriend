// Renders drawings/screen-options.png from spec/instrument.toml: the options weighed for the screen (D-030),
// each at true size in the hood as it was then, all showing the same moment: key of G, C/E sounding. The owner
// chose D; drawings/screen.js draws the screen as it now stands.
// The room each option takes, its knob spacing, hood depth and staff size come from the spec.
// Usage: DSF=2 node drawings/screens.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const { barLights } = require('./hood.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const D = decision(SPEC, 'D-030'), D_BASE = D;
const D28 = decision(SPEC, 'D-028');
// The options were weighed against the hood as it was before the choice: 44 deep (revisions 1 to 3).
const BW = SPEC.body.width, CHEEK = SPEC.body.cheek, HOOD = D_BASE.baseline_hood_depth + SPEC.body.back_wall;
const KNOBS = SPEC.hood.knobs;
// The body's depth when the options were weighed: today's, less what the chosen option added.
const BASE_BODY = SPEC.body.depth - D.options.find((o) => o.id === D.decided).hood_extra;
const TR = {};
for (const t of SPEC.tracks.list) TR[t.id] = t.colour;
TR.master = SPEC.tracks.master.colour;
const LEVEL = { drums: 0.78, bass: 0.62, chords: 0.7, lead: 0.55, pad: 0, mic: 0.5, line: 0.66, master: 0.72 };
// Clock order from 12 o'clock: majors outside, their relative minors inside (D-031).
const MAJ = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯', 'D♭', 'A♭', 'E♭', 'B♭', 'F'];
const MIN = ['Am', 'Em', 'Bm', 'F♯m', 'C♯m', 'G♯m', 'D♯m', 'B♭m', 'Fm', 'Cm', 'Gm', 'Dm'];
// The moment drawn: key of G, its chords lit by function in colours like the owner's app; C/E sounding.
const LIT = { C: '#ff7f86', G: '#ff9e6b', D: '#ffd35c', Am: '#f8a9bd', Em: '#f9b59b', Bm: '#fde5a6' };
const NOW = 'C';
const NAME = 'C/E', INFO = 'IV6 in G · inv 1';
// Staff steps: 0 is the bottom line. Treble: G4 and C5 from the back row. Bass: E3 from the front row.
// One staff only (A, C): E4 G4 C5. The owner's app (S-20) shows E4 G4 B4.
const TREBLE = [2, 5], BASS = [5], ONE = [0, 2, 5], APP = [0, 2, 4];
const SHARP_T = [8], SHARP_B = [6];

// A staff whose middle line is at cy. sp is the distance between lines.
function staff(x, cy, width, sp, clef, notes, sharps) {
  let s = '';
  const yOf = (step) => cy + 2 * sp - step * sp / 2;
  for (let i = 0; i < 5; i++) s += `<line x1="${f(x)}" y1="${f(yOf(2 * i))}" x2="${f(x + width)}" y2="${f(yOf(2 * i))}" stroke="#cfcfd6" stroke-width="${f(sp * 0.08)}"/>`;
  // FreeSerif's ink, measured in ems from the baseline: treble clef -0.9 to +0.285, bass clef -0.755 to -0.175,
  // sharp -0.675 to +0.27. Sized and set so the treble clef runs from 1.5 spaces above the staff to 1.3 below,
  // the bass clef from just above the top line to near the second line, and each sharp centres on its step.
  const clefSvg = clef === 'treble'
    ? `<text x="${f(x + sp * 0.2)}" y="${f(cy + sp * 1.664)}" class="mus" font-size="${f(sp * 5.74)}" fill="#ececf2">\u{1D11E}</text>`
    : `<text x="${f(x + sp * 0.2)}" y="${f(cy + sp * 2.146)}" class="mus" font-size="${f(sp * 5.69)}" fill="#ececf2">\u{1D122}</text>`;
  s += clefSvg;
  let kx = x + sp * 4.3;
  for (const st of sharps) { s += `<text x="${f(kx)}" y="${f(yOf(st) + sp * 0.506)}" class="mus" font-size="${f(sp * 2.5)}" fill="#ececf2">♯</text>`; kx += sp * 1.0; }
  const nx = x + width * 0.62;
  for (const st of notes) {
    for (let l = -2; l >= st; l -= 2) s += `<line x1="${f(nx - sp * 1.0)}" y1="${f(yOf(l))}" x2="${f(nx + sp * 1.0)}" y2="${f(yOf(l))}" stroke="#cfcfd6" stroke-width="${f(sp * 0.08)}"/>`;
    s += `<ellipse cx="${f(nx)}" cy="${f(yOf(st))}" rx="${f(sp * 0.66)}" ry="${f(sp * 0.46)}" fill="none" stroke="#ffffff" stroke-width="${f(sp * 0.2)}" transform="rotate(-18 ${f(nx)} ${f(yOf(st))})"/>`;
  }
  return s;
}

// Treble over bass, 3 spaces apart, with a line joining them, and the chord's name and numeral on a row
// above: the name just after the clef, the numeral at the right, both clear of the sharps and a G5.
// `top` is the top of that row. Returns where the bass staff's bottom line is.
function grandStaff(x, top, width, sp, nameSize, infoSize) {
  const nameBase = top + nameSize * 0.73, topLine = nameBase + 1.5 * sp;
  const tm = topLine + 2 * sp, bm = tm + 7 * sp;
  let s = `<text x="${f(x + 4.7 * sp)}" y="${f(nameBase)}" font-size="${f(nameSize)}" class="scr">${NAME}</text>`;
  s += `<text x="${f(x + width)}" y="${f(nameBase)}" text-anchor="end" font-size="${f(infoSize)}" class="scrs">${INFO}</text>`;
  s += staff(x, tm, width, sp, 'treble', TREBLE, SHARP_T) + staff(x, bm, width, sp, 'bass', BASS, SHARP_B);
  s += `<line x1="${f(x)}" y1="${f(tm - 2 * sp)}" x2="${f(x)}" y2="${f(bm + 2 * sp)}" stroke="#cfcfd6" stroke-width="${f(sp * 0.12)}"/>`;
  return { s, bottom: bm + 2 * sp };
}

// The hood strip with its crest lights and eight knobs; knobs 4 and 5 leave `opening` mm for the screen.
function hood(ox, oy, depth, opening) {
  let s = '', glow = '';
  s += `<rect x="${f(ox + CHEEK - 3)}" y="${f(oy)}" width="${f(BW - 2 * (CHEEK - 3))}" height="${f(depth)}" rx="3.5" fill="#1c1c23" stroke="#3a3a44" stroke-width="0.4"/>`;
  for (const el of barLights(SPEC.hood.bar_indicator.row === 'even' ? 'E' : SPEC.hood.bar_indicator.current, CHEEK + 1.5, BW - CHEEK - 1.5, { bar: 5, beat: 1 })) {
    const shape = el.kind === 'dot' ? `<circle cx="${f(ox + el.x)}" cy="${f(oy + 2.9)}" r="${f(el.r)}" fill="${el.col}" opacity="${el.op}"/>`
      : `<line x1="${f(ox + el.x0)}" y1="${f(oy + 2.9)}" x2="${f(ox + el.x1)}" y2="${f(oy + 2.9)}" stroke="${el.col}" stroke-width="${el.w}" opacity="${el.op}"/>`;
    s += shape; if (el.glow) glow += shape;
  }
  const pitch = Math.min(D.baseline_knob_pitch, (BW / 2 - opening / 2 - D.knob_clearance - CHEEK) / 4);
  const ky = oy + depth / 2 + 1.5;
  const centres = [0, 1, 2, 3].map((i) => CHEEK + pitch * (i + 0.5));
  centres.push(...[3, 2, 1, 0].map((i) => BW - CHEEK - pitch * (i + 0.5)));
  KNOBS.order.forEach((id, i) => {
    const cx = ox + centres[i];
    for (let j = 0; j < KNOBS.ring_leds; j++) {
      const th = (225 - j * (KNOBS.ring_arc_degrees / (KNOBS.ring_leds - 1))) * Math.PI / 180;
      const on = j <= Math.round(LEVEL[id] * (KNOBS.ring_leds - 1)) && LEVEL[id] > 0;
      s += `<circle cx="${f(cx + KNOBS.ring_radius * Math.cos(th))}" cy="${f(ky - KNOBS.ring_radius * Math.sin(th))}" r="${KNOBS.ring_light}" fill="${on ? TR[id] : '#2a2a33'}"/>`;
    }
    s += `<circle cx="${f(cx)}" cy="${f(ky)}" r="${f(KNOBS.diameter / 2)}" fill="#23232b" stroke="#8c8c96" stroke-width="0.5"/>`;
  });
  return { s, glow, cx: ox + BW / 2, cy: ky, pitch };
}

// Names set along a circle, reading round it (flipped on the lower half so none is upside down).
function ringNames(cx, cy, r, names, fz) {
  let s = '';
  names.forEach((k, i) => {
    const deg = i * 30, a = deg * Math.PI / 180;
    const x = cx + r * Math.sin(a), y = cy - r * Math.cos(a);
    const rot = deg > 90 && deg < 270 ? deg - 180 : deg;
    const w = k.length * fz * 0.62 + fz * 0.8;
    let g = '';
    if (LIT[k]) g += `<rect x="${f(x - w / 2)}" y="${f(y - fz * 0.58)}" width="${f(w)}" height="${f(fz * 1.16)}" rx="${f(fz * 0.58)}" fill="${LIT[k]}"${k === NOW ? ' stroke="#ffffff" stroke-width="0.22"' : ''}/>`;
    g += `<text x="${f(x)}" y="${f(y + fz * 0.36)}" text-anchor="middle" font-size="${f(fz)}" class="ring" style="fill:${LIT[k] ? '#1b1b20' : '#a2a2ac'}">${esc(k)}</text>`;
    s += `<g transform="rotate(${f(rot)} ${f(x)} ${f(y)})">${g}</g>`;
  });
  return s;
}

// A and C: a round screen inside a turning ring that carries both rings of names.
function roundScreen(cx, cy, rRing, rScreen, sp) {
  let s = `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(rRing)}" fill="#2a2a33" stroke="#8c8c96" stroke-width="0.6"/>`;
  const band = rRing - rScreen, fz = band * 0.34;
  s += ringNames(cx, cy, rScreen + band * 0.73, MAJ, fz) + ringNames(cx, cy, rScreen + band * 0.27, MIN, fz);
  s += `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(rScreen)}" fill="#050507"/>`;
  const w = rScreen * 1.5;
  s += `<text x="${f(cx)}" y="${f(cy - sp * 3.6)}" text-anchor="middle" font-size="${f(sp * 2.5)}" class="scr">${NAME}</text>`;
  s += staff(cx - w / 2, cy + sp * 0.5, w, sp, 'treble', ONE, SHARP_T);
  s += `<text x="${f(cx)}" y="${f(cy + sp * 5.4)}" text-anchor="middle" font-size="${f(sp * 1.1)}" class="scrs">${INFO}</text>`;
  return s;
}

// B: the rectangle showing only the chord and the double staff, as large as they fit.
function staffScreen(cx, cy, w, h, sp) {
  let s = `<rect x="${f(cx - w / 2)}" y="${f(cy - h / 2)}" width="${f(w)}" height="${f(h)}" rx="1.2" fill="#050507" stroke="#8c8c96" stroke-width="0.6"/>`;
  const L = cx - w / 2, T = cy - h / 2;
  const gs = grandStaff(L + 1.6, T + 0.8, w - 3.2, sp, 4.6, 2.3);
  if (gs.bottom > T + h - 0.5) throw new Error(`B's staff does not fit: ${f(gs.bottom - (T + h - 0.5))} mm over`);
  return s + gs.s;
}

// D, most of the time: the rectangle of fifths. Five keys along the top (10, 11, 12, 1 and 2 o'clock), one at
// the right (3), five along the bottom (4 to 8) and one at the left (9); majors in the outer band, their
// relative minors in the inner band, the double staff in the middle.
function rectOfFifths(cx, cy, w, h, sp) {
  const L = cx - w / 2, T = cy - h / 2, R = cx + w / 2, B = cy + h / 2;
  const g = 0.35, hMaj = 2.9, hMin = 2.6, fMaj = 2.0, fMin = 1.75, wSideMaj = 3.9, wSideMin = 4.6, dx = 9.45, wCell = 8.6;
  const b1 = { l: L + g + wSideMaj + g / 2, r: R - g - wSideMaj - g / 2, t: T + g + hMaj + g / 2, b: B - g - hMaj - g / 2 };
  const b2 = { l: b1.l + wSideMin + g, r: b1.r - wSideMin - g, t: b1.t + hMin + g, b: b1.b - hMin - g };
  let s = `<rect x="${f(L)}" y="${f(T)}" width="${f(w)}" height="${f(h)}" rx="1.2" fill="#1b1b21" stroke="#8c8c96" stroke-width="0.6"/>`;
  s += `<rect x="${f(b1.l)}" y="${f(b1.t)}" width="${f(b1.r - b1.l)}" height="${f(b1.b - b1.t)}" rx="1.0" fill="#111116"/>`;
  s += `<rect x="${f(b2.l)}" y="${f(b2.t)}" width="${f(b2.r - b2.l)}" height="${f(b2.b - b2.t)}" rx="0.8" fill="#050507"/>`;
  const top = [10, 11, 0, 1, 2], bottom = [8, 7, 6, 5, 4];
  const slot = (i, inner) => {
    if (top.includes(i)) return [cx + (top.indexOf(i) - 2) * dx, inner ? b1.t + hMin / 2 + g / 2 : T + g + hMaj / 2, wCell];
    if (bottom.includes(i)) return [cx + (bottom.indexOf(i) - 2) * dx, inner ? b1.b - hMin / 2 - g / 2 : B - g - hMaj / 2, wCell];
    if (i === 3) return [inner ? b1.r - g / 2 - wSideMin / 2 : R - g - wSideMaj / 2, cy, inner ? wSideMin : wSideMaj];
    return [inner ? b1.l + g / 2 + wSideMin / 2 : L + g + wSideMaj / 2, cy, inner ? wSideMin : wSideMaj];
  };
  for (const [names, inner] of [[MAJ, false], [MIN, true]]) names.forEach((k, i) => {
    const [x, y, cw] = slot(i, inner), ch = inner ? hMin : hMaj, fz = inner ? fMin : fMaj;
    if (LIT[k]) s += `<rect x="${f(x - cw / 2)}" y="${f(y - ch / 2)}" width="${f(cw)}" height="${f(ch)}" rx="${f(ch / 2)}" fill="${LIT[k]}"${k === NOW ? ' stroke="#ffffff" stroke-width="0.3"' : ''}/>`;
    s += `<text x="${f(x)}" y="${f(y + fz * 0.36)}" text-anchor="middle" font-size="${f(fz)}" class="ring" style="fill:${LIT[k] ? '#1b1b20' : '#a2a2ac'}">${esc(k)}</text>`;
  });
  const gs = grandStaff(b2.l + 0.6, b2.t + 0.5, b2.r - b2.l - 1.2, sp, 2.8, 1.55);
  if (gs.bottom > b2.b - 0.4) throw new Error(`D's staff does not fit: ${f(gs.bottom - (b2.b - 0.4))} mm over`);
  return s + gs.s;
}

// D, while you hold the screen: the whole two-ring circle, to set the key.
function circleOfFifths(cx, cy, w, h) {
  const r = h / 2 - 0.4;
  let s = `<rect x="${f(cx - w / 2)}" y="${f(cy - h / 2)}" width="${f(w)}" height="${f(h)}" rx="1.2" fill="#050507" stroke="#8c8c96" stroke-width="0.6"/>`;
  s += `<circle cx="${f(cx)}" cy="${f(cy)}" r="${f(r)}" fill="#1b1b21"/><circle cx="${f(cx)}" cy="${f(cy)}" r="${f(r * 0.665)}" fill="#111116"/><circle cx="${f(cx)}" cy="${f(cy)}" r="${f(r * 0.42)}" fill="#050507"/>`;
  for (const [names, rr, fz] of [[MAJ, r * 0.83, r * 0.13], [MIN, r * 0.543, r * 0.097]]) names.forEach((k, i) => {
    const a = i / 12 * 2 * Math.PI, x = cx + rr * Math.sin(a), y = cy - rr * Math.cos(a);
    if (LIT[k]) s += `<circle cx="${f(x)}" cy="${f(y)}" r="${f(fz * 0.98)}" fill="${LIT[k]}"${k === 'G' ? ' stroke="#ffffff" stroke-width="0.3"' : ''}/>`;
    s += `<text x="${f(x)}" y="${f(y + fz * 0.36)}" text-anchor="middle" font-size="${f(fz)}" class="ring" style="fill:${LIT[k] ? '#1b1b20' : '#a2a2ac'}">${esc(k)}</text>`;
  });
  s += `<text x="${f(cx)}" y="${f(cy + r * 0.02)}" text-anchor="middle" font-size="${f(r * 0.15)}" class="scr">G major</text>`;
  s += `<text x="${f(cx)}" y="${f(cy + r * 0.17)}" text-anchor="middle" font-size="${f(r * 0.068)}" class="scrs">touch a note;</text>`;
  s += `<text x="${f(cx)}" y="${f(cy + r * 0.26)}" text-anchor="middle" font-size="${f(r * 0.068)}" class="scrs">twice for minor</text>`;
  return s;
}

(async () => {
  const W = 300, ox = (W - BW) / 2;
  const PANEL = [48.96, 36.72];          // the 2.4-inch panel's picture (S-21)
  let y = 36, body = '', glow = '';
  // the owner's app, for scale (D-028, S-20)
  const appR = D28.app_staff_circle / 2, appSp = D28.app_staff_space, acx = ox + appR + 1, acy = y + 2;
  body += `<circle cx="${f(acx)}" cy="${f(acy)}" r="${f(appR)}" fill="#050507" stroke="#9a988f" stroke-width="0.4" stroke-dasharray="1.2 1"/>`;
  body += staff(acx - appR * 0.87, acy + appSp * 0.3, appR * 1.74, appSp, 'treble', APP, SHARP_T);
  body += `<text x="${f(acx + appR + 5)}" y="${f(acy - 1.5)}" class="lab">For scale: the owner's app's staff circle, about ${D28.app_staff_circle} mm across with lines ${D28.app_staff_space} mm apart</text>`;
  body += `<text x="${f(acx + appR + 5)}" y="${f(acy + 4.1)}" class="lab">(measured from the screenshots, D-028), drawn at true size like everything below.</text>`;
  y += 22;
  for (const o of D.options) {
    const depth = HOOD + o.hood_extra;
    const who = [o.proposed_by === 'owner' ? "the owner's idea" : '', o.id === D.recommendation ? `${D.recommendation_by}'s pick` : ''].filter(Boolean).join('; ');
    const states = o.id === 'D' ? ['most of the time', 'while you hold the screen to set the key'] : [''];
    let pitch = 0;
    for (const state of states) {
      body += `<text x="${f(ox)}" y="${f(y)}" class="sub">${esc(o.id)}${who ? ` <tspan class="dim2">(${esc(who)})</tspan>` : ''}${state ? `<tspan class="dim2">: ${esc(state)}</tspan>` : ''}</text>`;
      const hd = hood(ox, y + 3, depth, o.opening);
      pitch = hd.pitch;
      body += hd.s; glow += hd.glow;
      if (o.id === 'A' || o.id === 'C') body += roundScreen(hd.cx, hd.cy, o.opening / 2, o.opening / 2 - (o.id === 'A' ? 3.8 : 4), o.staff_space);
      if (o.id === 'B') body += staffScreen(hd.cx, hd.cy, PANEL[0], PANEL[1], o.staff_space);
      if (o.id === 'D' && state === states[0]) body += rectOfFifths(hd.cx, hd.cy, PANEL[0], PANEL[1], o.staff_space);
      if (o.id === 'D' && state === states[1]) body += circleOfFifths(hd.cx, hd.cy, PANEL[0], PANEL[1]);
      y += 3 + depth + 9;
    }
    if (Math.abs(pitch - o.knob_pitch) > 0.05) throw new Error(`option ${o.id}: drawn knob pitch ${pitch} vs spec ${o.knob_pitch}`);
    const numbers = `${o.staves === 2 ? 'a staff for each row' : 'one staff'}, lines ${o.staff_space} mm apart (the owner's app: ${D28.app_staff_space}); `
      + `knobs ${o.knob_pitch} mm apart; ${o.hood_extra ? `hood ${o.hood_extra} mm deeper, body ${BASE_BODY + o.hood_extra} mm deep` : `hood and body as they were, ${D.baseline_hood_depth} and ${BASE_BODY} mm deep`}.`;
    let ly = y - 2;
    const rows = [['', o.what], ['Numbers', numbers], ...(o.panel ? [['Panel', o.panel]] : []), ...(o.size ? [['Size', o.size]] : []),
      ['For the hand and eye', o.human], ['Cost', o.cost], ['Elegance', o.elegance]];
    for (const [label, text] of rows) {
      for (const line of wrap(label ? `${label}: ${text}` : text, 110)) { body += `<text x="${f(ox)}" y="${f(ly)}" class="${label ? 'lab' : 'labw'}">${esc(line)}</text>`; ly += 6.0; }
    }
    y = ly + 9;
  }
  const H_total = y + 6;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: #ece9e2; }
    .head { font-size: 7.5px; font-weight: 600; }
    .sub { font-size: 6px; font-weight: 700; }
    .dim2 { fill: #9a988f; font-weight: 500; }
    .lab { font-size: 4.7px; fill: #9a988f; }
    .labw { font-size: 4.7px; fill: #ece9e2; }
    .mus { font-family: FreeSerif, serif; }
    .ring { font-weight: 700; }
    .scr { font-weight: 700; fill: #ffffff; }
    .scrs { font-weight: 600; fill: #b8b8c2; }
  </style>
  <rect width="100%" height="100%" fill="#0b0b0d"/>
  <text x="${W / 2}" y="13" text-anchor="middle" class="head">${esc(D.title)}: the options (${esc(D.id)}${D.status === 'owner' ? `, the owner chose ${esc(D.decided)}` : `, ${esc(D.status)}`})</text>
  ${D.status === 'owner' ? wrap(D.amendment_note, 120).map((line, i) => `<text x="${W / 2}" y="${f(19.5 + i * 5.6)}" text-anchor="middle" class="lab">${esc(line)}</text>`).join('') : ''}
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision}. Every screen shows the same moment: key of G, C/E sounding (IV, first inversion).</text>
  </svg>`;
  const out = path.join(__dirname, 'screen-options');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:#0b0b0d">${svg}</body></html>`);
  await page.waitForTimeout(400);
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png');
})();
