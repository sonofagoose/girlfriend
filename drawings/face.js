// Renders drawings/face.png from spec/instrument.toml: the face (top view), the side (1:1) and one key cut
// through (3:1). Every dimension, colour, control and legend comes from the spec; edit the spec, not this drawing.
// Usage: DSF=2 node drawings/face.js   (needs Playwright; Python 3.11+ for the spec loader)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap, cap } = require('../tools/spec.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

// ---------- parameters (mm), from the spec ----------
const K = SPEC.keys, B = SPEC.body, H = SPEC.hood;
const P = {
  w: K.white_pitch, cheek: B.cheek, lip: B.front_lip,
  Ln: K.key_length, headN: K.white_front,
  Lf: K.key_length, headF: K.white_front,
  hood: H.depth, back: B.back_wall,
  step: K.step_between_rows, travel: K.travel, bh: K.black_height,
  hN: B.height_at_front_edge,
  hoodTop: B.height_at_hood,
  blackW: K.black_width,
  orchid: { w: B.reference_orchid.width, d: B.reference_orchid.depth, h: B.reference_orchid.height },
};
P.bodyW = 2 * P.cheek + 12 * P.w;                       // 266
P.bodyD = P.lip + P.Ln + P.Lf + P.hood + P.back;        // 174
P.yFar = P.lip + P.Ln;                                  // 56
P.yHood = P.yFar + P.Lf;                                // 128
P.hF = P.hN + P.step;                                   // 23

const T = {
  bg: '#0b0b0d', body: '#15151a', bodyStroke: '#3a3a44', deck: '#101014', hoodFill: '#1c1c23',
  keyW: '#24242b', keyWStroke: '#0b0b0d', keyB: '#0c0c0f', keyBStroke: '#4a4a55',
  ink: '#ece9e2', dim: '#9a988f', faint: '#4a4a54', metal: '#8c8c96', rec: '#ff3b30', muted: '#8a8a94',
};
const TR = {};
for (const t of SPEC.tracks.list) TR[t.id] = { name: t.name, col: t.colour };
TR.master = { name: SPEC.tracks.master.name, col: SPEC.tracks.master.colour };
const KNOBS = SPEC.hood.knobs.order;
T.rec = SPEC.tracks.capturing_colour; T.muted = SPEC.tracks.muted_colour;
const hueOf = (pc) => ((pc * 7) % 12) * 30;
const noteCol = (pc, l = 62) => `hsl(${hueOf(pc)}, 92%, ${l}%)`;

const NAT_PC = [0, 2, 4, 5, 7, 9, 11];

// The bar indicator's options (spec decision for hood.bar_indicator). x runs from x0 to x1; st.bar and st.beat give "now".
function barLights(option, x0, x1, st) {
  const out = [], bars = SPEC.tracks.loop_length_bars, now = st.bar * 4 + st.beat, pitch = (x1 - x0) / bars;
  if (option === 'C') {
    for (let k = 0; k < bars; k++) {
      const isNow = k === st.bar, past = k < st.bar;
      out.push({ kind: 'seg', x0: x0 + k * pitch + 1.6, x1: x0 + (k + 1) * pitch - 1.6, w: isNow ? 1.5 : 1.1, col: isNow ? '#ffffff' : past ? '#8d8d98' : '#34343e', op: isNow ? 1 : past ? 0.6 : 1, glow: isNow });
    }
    return out;
  }
  for (let k = 0; k < bars * 4; k++) {
    const bar = Math.floor(k / 4), beat = k % 4;
    const x = option === 'B' ? x0 + bar * pitch + pitch / 2 + (beat - 1.5) * 3.1 : x0 + (x1 - x0) * (k + 0.5) / (bars * 4);
    const isNow = k === now, trail = k < now && k >= now - 3, down = beat === 0 && option === 'A';
    let col = option === 'B' ? '#5a5a64' : down ? '#8d8d98' : '#3a3a44', r = down ? 0.78 : 0.66, op = 1;
    if (trail) { col = '#ffffff'; op = 0.25 + 0.15 * (k - now + 3); }
    if (isNow) { col = '#ffffff'; r = 0.95; }
    out.push({ kind: 'dot', x, r, col, op, glow: isNow });
  }
  return out;
}
function blackCentres(w) { const o1 = 0.07 * w, o2 = 0.11 * w; return [[1 * w - o1, 1], [2 * w + o1, 3], [4 * w - o2, 6], [5 * w, 8], [6 * w + o2, 10]]; }

// ---------- top view ----------
function topView(ox, oy, st) {
  const X = (x) => ox + x, Y = (y) => oy + (P.bodyD - y);
  const rect = (x, y, w, h, extra) => `<rect x="${f(X(x))}" y="${f(Y(y + h))}" width="${f(w)}" height="${f(h)}" ${extra}/>`;
  const circ = (x, y, r, extra) => `<circle cx="${f(X(x))}" cy="${f(Y(y))}" r="${f(r)}" ${extra}/>`;
  const seg = (x1, y1, x2, y2, extra) => `<line x1="${f(X(x1))}" y1="${f(Y(y1))}" x2="${f(X(x2))}" y2="${f(Y(y2))}" ${extra}/>`;
  let s = '', glow = '';

  // Orchid ghost, body, hood, deck
  const gx = (P.bodyW - P.orchid.w) / 2;
  s += rect(gx, 0, P.orchid.w, P.orchid.d, `rx="6" fill="none" stroke="${T.faint}" stroke-width="0.6" stroke-dasharray="3 2.5"`);
  s += `<text x="${f(X(gx + P.orchid.w - 3))}" y="${f(Y(P.orchid.d - 4))}" text-anchor="end" class="lab dimc">Orchid 305 × 190</text>`;
  s += rect(0, 0, P.bodyW, P.bodyD, `rx="6" fill="${T.body}" stroke="${T.bodyStroke}" stroke-width="0.6"`);
  s += rect(P.cheek - 3, P.yHood + 0.6, P.bodyW - 2 * (P.cheek - 3), P.hood, `rx="3.5" fill="${T.hoodFill}" stroke="${T.bodyStroke}" stroke-width="0.4"`);
  const px = P.cheek + 7 * P.w;
  s += rect(px + 1.2, P.lip, 5 * P.w - 1.2, P.Ln - 1.2, `rx="3" fill="${T.deck}" stroke="${T.bodyStroke}" stroke-width="0.4"`);

  // ---- keys: black caps, a line of light in each ----
  const zoneOf = (row, natIdx) => row === 'n' ? 'chords' : (natIdx < 7 ? 'bass' : 'lead');
  const stateOf = (row, natIdx, pc, id) => {
    if (st.pressed[id]) return 'press';
    const z = zoneOf(row, natIdx);
    const land = z === 'chords' ? (pc === st.chordRoot) : st.chordTones.has(pc);
    if (land) return 'land';
    if (st.inKey.has(pc)) return 'dim';
    return 'off';
  };
  const lightLine = (x, y1, y2, state, zone) => {
    if (state === 'off') return '';
    const col = state === 'press' ? '#ffffff' : TR[zone].col;
    const op = state === 'dim' ? 0.42 : state === 'land' ? 0.95 : 1;
    const wd = state === 'press' ? 2.6 : state === 'land' ? 2.1 : 1.5;
    const el = seg(x, y1, x, y2, `stroke="${col}" stroke-width="${wd}" stroke-linecap="round" opacity="${op}"`);
    if (state === 'press') glow += el;
    return el;
  };
  const frontTick = (x, y, state, zone, half) => {
    if (state === 'off') return '';
    const col = state === 'press' ? '#ffffff' : TR[zone].col;
    const op = state === 'dim' ? 0.42 : 0.95;
    return rect(x - half, y + 0.15, 2 * half, 0.9, `rx="0.45" fill="${col}" opacity="${op}"`);
  };
  function row(x0, y0, L, head, nat, name) {
    let out = '';
    for (let i = 0; i < nat; i++) {
      const pc = NAT_PC[i % 7], id = name + 'w' + i, stt = stateOf(name, i, pc, id), z = zoneOf(name, i);
      out += rect(x0 + i * P.w + 0.35, y0, P.w - 0.7, L, `rx="1.6" fill="${T.keyW}" stroke="${T.keyWStroke}" stroke-width="0.35"`);
      const lx = x0 + (i + 0.5) * P.w;
      out += lightLine(lx, y0 + 4.5, y0 + head - 3.5, stt, z) + frontTick(lx, y0, stt, z, 4.5);
    }
    for (let oct = 0; oct * 7 < nat; oct++) for (const [cx0, pc] of blackCentres(P.w)) {
      const cx = oct * 7 * P.w + cx0; const natRight = Math.floor((cx + 0.01) / P.w); if (natRight >= nat) continue;
      const id = name + 'b' + oct + '_' + pc, stt = stateOf(name, oct * 7, pc, id), z = zoneOf(name, oct * 7);
      out += rect(x0 + cx - P.blackW / 2, y0 + head, P.blackW, L - head, `rx="1.6" fill="${T.keyB}" stroke="${T.keyBStroke}" stroke-width="0.4"`);
      out += lightLine(x0 + cx, y0 + head + 4.5, y0 + L - 5.5, stt, z) + frontTick(x0 + cx, y0 + head, stt, z, 2.6);
    }
    return out;
  }
  s += row(P.cheek, P.lip, P.Ln, P.headN, 7, 'n');
  s += row(P.cheek, P.yFar, P.Lf, P.headF, 12, 'f');
  // ---- hood: 16 bars along the crest ----
  const crestY = P.yHood + P.hood - 2.7;
  const cx0 = P.cheek + 1.5, cx1 = P.bodyW - P.cheek - 1.5;
  for (const el of barLights(H.bar_indicator.current, cx0, cx1, st)) {
    const shape = el.kind === 'dot' ? circ(el.x, crestY, el.r, `fill="${el.col}" opacity="${el.op}"`)
      : seg(el.x0, crestY, el.x1, crestY, `stroke="${el.col}" stroke-width="${el.w}" stroke-linecap="round" opacity="${el.op}"`);
    s += shape; if (el.glow) glow += shape;
  }

  // ---- hood: 4 knobs, compass, 4 knobs ----
  const hy = P.yHood + P.hood / 2 - 1.5;
  const cxC = P.bodyW / 2;
  const zoneL = [P.cheek, cxC - 21.5], zoneR = [cxC + 21.5, P.bodyW - P.cheek];
  const centres = [];
  for (let i = 0; i < 4; i++) centres.push(zoneL[0] + (zoneL[1] - zoneL[0]) * (i + 0.5) / 4);
  for (let i = 0; i < 4; i++) centres.push(zoneR[0] + (zoneR[1] - zoneR[0]) * (i + 0.5) / 4);
  const ringR = 11.0, discR = 8.0, nL = 15;
  centres.forEach((cx, i) => {
    const key = KNOBS[i], t = TR[key], ks = st.knobs[key];
    for (let k = 0; k < nL; k++) {
      const th = (225 - k * (270 / (nL - 1))) * Math.PI / 180;
      const lx = cx + ringR * Math.cos(th), ly = hy + ringR * Math.sin(th);
      let col = '#2a2a33', op = 1, r = 0.95;
      const on = ks.kind !== 'empty' && k <= Math.round(ks.level * (nL - 1));
      if (on) {
        col = ks.kind === 'muted' ? T.muted : ks.kind === 'capturing' ? T.rec : t.col;
        op = ks.kind === 'muted' ? 0.5 : 0.95;
      }
      s += circ(lx, ly, r, `fill="${col}" opacity="${op}"`);
    }
    s += circ(cx, hy, discR, `fill="#23232b" stroke="${T.metal}" stroke-width="0.5"`);
    s += circ(cx, hy, discR - 2.2, `fill="none" stroke="#3b3b46" stroke-width="0.4"`);
    s += circ(cx + 3.3, hy + 3.3, 1.4, `fill="#0f0f13" stroke="#3b3b46" stroke-width="0.3"`);
    s += `<text x="${f(X(cx))}" y="${f(Y(hy - ringR - 6.2))}" text-anchor="middle" class="tiny" fill="${t.col}">${t.name}</text>`;
  });
  // compass: round screen inside a turning ring
  const cR = 19;
  s += circ(cxC, hy, cR, `fill="#2a2a33" stroke="${T.metal}" stroke-width="0.6"`);
  for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * Math.PI; s += `<line x1="${f(X(cxC + 16.8 * Math.sin(a)))}" y1="${f(Y(hy + 16.8 * Math.cos(a)))}" x2="${f(X(cxC + 18.6 * Math.sin(a)))}" y2="${f(Y(hy + 18.6 * Math.cos(a)))}" stroke="#5a5a66" stroke-width="0.5"/>`; }
  s += circ(cxC, hy, 15.2, `fill="#050507" stroke="#000" stroke-width="0.4"`);
  for (let k = 0; k < 12; k++) {
    const pc = (k * 7) % 12, a0 = (k - 0.5) / 12 * 2 * Math.PI, a1 = (k + 0.5) / 12 * 2 * Math.PI;
    const r0 = 9.6, r1 = 14.2, gap = 0.035;
    const p = (r, a) => `${f(X(cxC + r * Math.sin(a)))},${f(Y(hy + r * Math.cos(a)))}`;
    const on = st.inKey.has(pc);
    const d = `M ${p(r0, a0 + gap)} L ${p(r1, a0 + gap)} A ${r1} ${r1} 0 0 1 ${p(r1, a1 - gap)} L ${p(r0, a1 - gap)} A ${r0} ${r0} 0 0 0 ${p(r0, a0 + gap)} Z`;
    s += `<path d="${d}" fill="${noteCol(pc, on ? 58 : 30)}" opacity="${pc === st.chordRoot ? 1 : on ? 0.55 : 0.16}"/>`;
  }
  s += `<text x="${f(X(cxC))}" y="${f(Y(hy) + 1.3)}" text-anchor="middle" class="cname">${st.chordName}</text>`;
  s += `<text x="${f(X(cxC))}" y="${f(Y(hy) + 6.2)}" text-anchor="middle" class="csub">${st.chordSub}</text>`;

  // ---- front-right area ----
  const pk = { x: px + 2.5, y: P.lip + 0.2 };
  s += rect(pk.x, pk.y + 1.2, 12.5, 33.5, `rx="3.5" fill="#1b1b22" stroke="${T.rec}" stroke-width="0.8"`);
  s += rect(pk.x + 4.4, pk.y + 5.7, 3.7, 24.5, `rx="1.8" fill="${T.rec}" opacity="0.85"`);
  s += rect(pk.x, pk.y + 37.6, 12.5, 9.4, `rx="3" fill="#1b1b22" stroke="${T.faint}" stroke-width="0.6"`);
  s += `<path d="M ${f(X(pk.x + 8.6))} ${f(Y(pk.y + 42.9))} a 2.4 2.4 0 1 0 -2.2 2.6" fill="none" stroke="${T.dim}" stroke-width="0.6"/><path d="M ${f(X(pk.x + 5.6))} ${f(Y(pk.y + 44.7))} l 0.9 -1.6 l 1.0 1.5 z" fill="${T.dim}"/>`;
  const ckx = pk.x + 15.5, cky = pk.y + 1.0, cp = 12.0, cw = 11.0;
  const CH = [['Maj', '6'], ['Min', '7'], ['Sus', 'M7'], ['Dim', '9']];
  CH.forEach((pair, r) => pair.forEach((lab, c) => {
    const x = ckx + c * cp, y = cky + (3 - r) * cp;
    s += rect(x, y, cw, cw - 0.3, `rx="2.2" fill="#1b1b22" stroke="${T.faint}" stroke-width="0.5"`);
    s += `<text x="${f(X(x + cw / 2))}" y="${f(Y(y + cw / 2) + 1.3)}" text-anchor="middle" class="tiny" fill="${T.dim}">${lab}</text>`;
  }));
  // voicing roller (detented, seen from above)
  const vx = ckx + 2 * cp + 2.2, vy0 = pk.y + 1.0, vh = 46.8;
  s += rect(vx, vy0, 8, vh, `rx="2.2" fill="#121217" stroke="${T.faint}" stroke-width="0.5"`);
  s += rect(vx + 1.2, vy0 + 8, 5.6, vh - 16, `rx="1.4" fill="#2c2c35" stroke="${T.metal}" stroke-width="0.4"`);
  for (let k = 0; k < 13; k++) { const yy = vy0 + 9.2 + k * 2.4; s += seg(vx + 1.6, yy, vx + 6.4, yy, `stroke="#55555f" stroke-width="0.45"`); }
  // morph wheel
  const wx = vx + 8 + 3.2 + 22, wy = pk.y + 24.2, wr = 22;
  s += circ(wx, wy, wr, `fill="#1a1a21" stroke="${T.metal}" stroke-width="0.6"`);
  for (let k = 0; k < 24; k++) { const a = (k + 0.5) / 24 * 2 * Math.PI; const on = k < 9; const el = circ(wx + (wr - 3) * Math.sin(a), wy + (wr - 3) * Math.cos(a), on ? 1.15 : 0.8, `fill="${on ? TR.mic.col : '#33333d'}" opacity="${on ? 0.95 : 1}"`); s += el; if (k === 8) glow += el; }
  s += circ(wx, wy, wr - 7, `fill="#111116" stroke="#3b3b46" stroke-width="0.4"`);
  s += circ(wx + 7.5, wy + 7.5, 2.2, `fill="#0b0b0f" stroke="#3b3b46" stroke-width="0.35"`);

  const marks = {
    knob: [centres[0], hy], master: [centres[7], hy], compass: [cxC, hy], crest: [(centres[1] + centres[2]) / 2, crestY],
    capture: [pk.x + 6.2, pk.y + 18], chord: [ckx + cp - 0.5, cky + 2 * cp - 0.6], roller: [vx + 4, vy0 + vh / 2], wheel: [wx, wy],
  };
  return { svg: s, glow, X, Y, marks };
}

// ---------- side profile (1:1) ----------
function sideView(ox, oy) {
  const X = (d) => ox + d, Y = (z) => oy - z;
  const poly = (pts, extra) => `<polygon points="${pts.map(([d, z]) => `${f(X(d))},${f(Y(z))}`).join(' ')}" ${extra}/>`;
  const line = (a, b, extra) => `<line x1="${f(X(a[0]))}" y1="${f(Y(a[1]))}" x2="${f(X(b[0]))}" y2="${f(Y(b[1]))}" ${extra}/>`;
  const D = P.bodyD, hN = P.hN, hF = P.hF, yF = P.yFar, yH = P.yHood;
  let s = '', glow = '';
  s += line([-16, 0], [D + 16, 0], `stroke="${T.faint}" stroke-width="0.5"`);
  s += line([-16, P.orchid.h], [D + 16, P.orchid.h], `stroke="${T.faint}" stroke-width="0.5" stroke-dasharray="3 2.5"`);
  const hoodFront = hF + P.bh + 0.5;
  const sil = [[0, 0], [0, hN - 2.2], [P.lip, hN - 2.2], [P.lip, hN - P.travel - 3], [yF, hN - P.travel - 3], [yF, hF - P.travel - 3], [yH, hF - P.travel - 3], [yH, hoodFront], [D - 3, P.hoodTop], [D, P.hoodTop - 2.5], [D, 0]];
  s += poly(sil, `fill="#1d1d24" stroke="${T.bodyStroke}" stroke-width="0.6" stroke-linejoin="round"`);
  const capW = (d0, L, h) => poly([[d0, h], [d0 + L, h], [d0 + L, h - 2.5], [d0 + 2, h - 2.5], [d0 + 2, h - 6], [d0, h - 6]], `fill="#26262d" stroke="#5a5a64" stroke-width="0.35"`);
  const capB = (d0, L, h) => poly([[d0, h], [d0 + 2, h + P.bh], [d0 + L, h + P.bh], [d0 + L, h]], `fill="#0e0e11" stroke="${T.dim}" stroke-width="0.45"`);
  s += capW(P.lip, P.Ln, hN) + capB(P.lip + P.headN, P.Ln - P.headN, hN);
  s += capW(yF, P.Lf, hF) + capB(yF + P.headF, P.Lf - P.headF, hF);
  // light: along the key top and down its front face
  const lit = (d0, h, len) => { const a = line([d0 + 2.5, h + 0.15], [d0 + len, h + 0.15], `stroke="${TR.chords.col}" stroke-width="0.9" stroke-linecap="round"`) + line([d0 - 0.15, h - 0.6], [d0 - 0.15, h - 5.4], `stroke="${TR.chords.col}" stroke-width="0.9" stroke-linecap="round"`); glow += a; return a; };
  s += lit(P.lip, hN, P.headN - 3);
  s += lit(yF, hF, P.headF - 3).replace(new RegExp(TR.chords.col, 'g'), TR.bass.col);
  // knob in a well on the hood face, top below the crest
  const fa = Math.atan2(P.hoodTop - hoodFront, (D - 3) - yH);
  const at = (t, n = 0) => [yH + t * Math.cos(fa) - n * Math.sin(fa), hoodFront + t * Math.sin(fa) + n * Math.cos(fa)];
  s += poly([at(12, 0), at(12, -3.2), at(30, -3.2), at(30, 0)], `fill="#0d0d11" stroke="#3b3b46" stroke-width="0.4"`);
  s += poly([at(13, -2.6), at(13, 0.4), at(29, 0.4), at(29, -2.6)], `fill="#2b2b34" stroke="${T.metal}" stroke-width="0.45" stroke-linejoin="round"`);
  // crest light
  const cr = line([D - 6, P.hoodTop + 0.2], [D - 1.5, P.hoodTop - 1.2], `stroke="#ffffff" stroke-width="1.1" stroke-linecap="round"`);
  s += cr; glow += cr;
  return { svg: s, glow, X, Y, hoodFront };
}

// ---------- one key, cut front to back (3:1) ----------
function keySection(ox, oy, k) {
  const X = (d) => ox + d * k, Y = (z) => oy - z * k;
  const rect = (d, z, w, h, extra) => `<rect x="${f(X(d))}" y="${f(Y(z + h))}" width="${f(w * k)}" height="${f(h * k)}" ${extra}/>`;
  const line = (a, b, extra) => `<line x1="${f(X(a[0]))}" y1="${f(Y(a[1]))}" x2="${f(X(b[0]))}" y2="${f(Y(b[1]))}" ${extra}/>`;
  const L = P.Ln, top = P.hN, tr = P.travel;
  const capU = top - 2.5, plate0 = capU - 1.0;           // cap underside, carrier plate bottom
  const pU = 5.4, pL = 3.2, pre = tr / 2;                // post hinges; arms pre-bent by half the travel
  let s = '', glow = '';
  // spring (behind the arms, centred in the key)
  const sz0 = 2.8, sz1 = plate0, n = 9;
  for (let i = 0; i < n; i++) { const z0 = sz0 + (sz1 - sz0) * i / n, z1 = sz0 + (sz1 - sz0) * (i + 1) / n; s += line([i % 2 ? 34.5 : 30, z0], [i % 2 ? 30 : 34.5, z1], `stroke="${T.ink}" stroke-width="0.8" opacity="0.55"`); }
  // base plate, board, slot, coil, LED, soft floor
  s += rect(-3, 0, L + 6, 1.2, `fill="#3a3a44"`);
  s += rect(-3, 1.2, L + 6, 1.6, `fill="#0f3d2e" stroke="#0b0b0d" stroke-width="0.3"`);
  s += rect(5.5, 1.2, 5, 1.6, `fill="#0b0b0d"`);
  for (let i = 0; i < 3; i++) s += rect(19.2 + i * 0.9, 2.8, 8.6 - i * 1.8, 0.22, `fill="none" stroke="#d08a4a" stroke-width="0.35"`);
  s += rect(2.2, 2.8, 2.4, 0.8, `fill="#ffd27a"`);
  s += rect(13, 2.8, 4, 1.0, `rx="0.4" fill="#6b6b76" stroke="#0b0b0d" stroke-width="0.3"`);
  // post with the click magnet
  s += rect(42, 2.8, 4, pU + 0.6 - 2.8, `fill="#4a4a56" stroke="#0b0b0d" stroke-width="0.3"`);
  const clickZ = plate0 - 3.7 - tr * 0.68;               // where the finger magnet meets it, about two thirds down
  s += rect(41.3, clickZ, 0.9, 1.0, `fill="#d94b4b"`);
  // light from the LED to the line on top and the front face
  s += `<path d="M ${f(X(2.4))} ${f(Y(3.6))} L ${f(X(0.6))} ${f(Y(top - 1.2))} L ${f(X(7.5))} ${f(Y(capU + 0.1))} L ${f(X(4.4))} ${f(Y(3.6))} Z" fill="#ffd27a" opacity="0.16"/>`;
  // carrier (rest): plate, front leg, stop foot, target tab, click finger
  const steel = `fill="#8c8c96" stroke="#0b0b0d" stroke-width="0.3"`;
  const fU = pU + pre, fL = pL + pre;                    // front hinges at rest
  s += rect(4, plate0, 34, 1.0, steel);
  s += rect(6, fL - 0.2, 4, plate0 - (fL - 0.2), steel);
  s += rect(13.5, 3.8 + tr, 3, plate0 - (3.8 + tr), steel);
  s += rect(20, 3.9 + tr, 7, plate0 - (3.9 + tr), steel);
  s += rect(39.2, plate0 - 3.7, 1.8, 3.7, steel);
  s += rect(40.0, plate0 - 3.7, 1.0, 1.0, `fill="#d94b4b"`);
  // two parallel arms with spring-steel hinges
  const arm = (a, b) => line(a, b, `stroke="#ff5a3c" stroke-width="${f(0.5 * k)}" stroke-linecap="round"`);
  s += arm([8, fU], [44, pU]) + arm([8, fL], [44, pL]);
  for (const p of [[8, fU], [8, fL], [44, pU], [44, pL]]) s += `<circle cx="${f(X(p[0]))}" cy="${f(Y(p[1]))}" r="${f(0.42 * k)}" fill="${T.bg}" stroke="#ff5a3c" stroke-width="0.7"/>`;
  // cap (smoked), its light, and the pressed position
  const capPath = (dz) => { const z = top - dz; return `M ${f(X(0))} ${f(Y(z))} L ${f(X(L))} ${f(Y(z))} L ${f(X(L))} ${f(Y(z - 2.5))} L ${f(X(2))} ${f(Y(z - 2.5))} L ${f(X(2))} ${f(Y(z - 6))} L ${f(X(0))} ${f(Y(z - 6))} Z`; };
  s += `<path d="${capPath(0)}" fill="rgba(40,40,48,0.92)" stroke="${T.ink}" stroke-width="0.75"/>`;
  const l1 = line([3, top - 0.25], [P.headN - 1, top - 0.25], `stroke="${TR.chords.col}" stroke-width="${f(0.45 * k)}" stroke-linecap="round"`);
  const l2 = line([0.25, top - 1.0], [0.25, top - 5.6], `stroke="${TR.chords.col}" stroke-width="${f(0.45 * k)}" stroke-linecap="round"`);
  s += l1 + l2; glow += l1 + l2;
  s += `<path d="${capPath(tr)}" fill="none" stroke="${T.ink}" stroke-width="0.5" stroke-dasharray="2.5 2" opacity="0.7"/>`;
  // dimensions
  s += line([L + 4, top], [L + 4, top - tr], `stroke="${T.dim}" stroke-width="0.5"`);
  s += line([L + 2.8, top], [L + 5.2, top], `stroke="${T.dim}" stroke-width="0.5"`) + line([L + 2.8, top - tr], [L + 5.2, top - tr], `stroke="${T.dim}" stroke-width="0.5"`);
  s += line([-6, 0], [-6, top], `stroke="${T.dim}" stroke-width="0.5"`) + line([-7.2, 0], [-4.8, 0], `stroke="${T.dim}" stroke-width="0.5"`) + line([-7.2, top], [-4.8, top], `stroke="${T.dim}" stroke-width="0.5"`);
  s += `<text x="${f(X(-7.4))}" y="${f(Y(top / 2) + 2)}" text-anchor="end" class="lab dimc">${top}</text>`;
  s += `<text x="${f(X(L + 6.2))}" y="${f(Y(top - tr / 2) + 2)}" class="lab dimc">${tr}</text>`;
  const marks = { arms: [37.3, (pU + pL) / 2 + pre * 0.2], travel: [L + 4, top - tr / 2], spring: [32.2, plate0 - 1.3], click: [41.2, plate0 - 1.6], floor: [15, 3.3], carrier: [23.5, plate0 - 1.3], light: [3.4, 6] };
  return { svg: s, glow, X, Y, marks };
}

function hdim(x1, x2, y, label, off = 8.5) {
  return `<g class="dim"><line x1="${f(x1)}" y1="${f(y)}" x2="${f(x2)}" y2="${f(y)}"/><line x1="${f(x1)}" y1="${f(y - 2)}" x2="${f(x1)}" y2="${f(y + 2)}"/><line x1="${f(x2)}" y1="${f(y - 2)}" x2="${f(x2)}" y2="${f(y + 2)}"/><text x="${f((x1 + x2) / 2)}" y="${f(y + off)}" text-anchor="middle">${esc(label)}</text></g>`;
}
function vdim(x, y1, y2, label, side = 1) {
  return `<g class="dim"><line x1="${f(x)}" y1="${f(y1)}" x2="${f(x)}" y2="${f(y2)}"/><line x1="${f(x - 2)}" y1="${f(y1)}" x2="${f(x + 2)}" y2="${f(y1)}"/><line x1="${f(x - 2)}" y1="${f(y2)}" x2="${f(x + 2)}" y2="${f(y2)}"/><text x="${f(x + side * 3)}" y="${f((y1 + y2) / 2 + 2)}" text-anchor="${side > 0 ? 'start' : 'end'}">${esc(label)}</text></g>`;
}

(async () => {
  const W = 330;
  // the scene: key of G, a C chord (IV) playing; front row = Chords, back row = Bass to B4 and Lead from C5;
  // left ring finger on front-row C3, right hand on back-row E5; bar 6 of 16.
  const st = {
    inKey: new Set([7, 9, 11, 0, 2, 4, 6]), chordTones: new Set([0, 4, 7]), chordRoot: 0,
    chordName: 'C', chordSub: 'IV in G',
    pressed: { nw0: 1, fw9: 1 },
    bar: 5, beat: 1,
    knobs: {
      drums: { kind: 'playing', level: 0.78 }, bass: { kind: 'playing', level: 0.62 }, chords: { kind: 'playing', level: 0.7 },
      lead: { kind: 'playing', level: 0.55 }, pad: { kind: 'empty', level: 0 }, mic: { kind: 'playing', level: 0.5 },
      line: { kind: 'muted', level: 0.66 }, master: { kind: 'playing', level: 0.72 },
    },
  };
  const topOx = (W - P.bodyW) / 2, topOy = 28 + (P.orchid.d - P.bodyD);
  const tv = topView(topOx, topOy, st);
  const m = tv.marks;
  const tag = (n, p, dx = 0, dy = 0) => `<g><circle cx="${f(tv.X(p[0]) + dx)}" cy="${f(tv.Y(p[1]) + dy)}" r="3.3" fill="${T.bg}" stroke="${T.ink}" stroke-width="0.5"/><text x="${f(tv.X(p[0]) + dx)}" y="${f(tv.Y(p[1]) + dy + 1.6)}" text-anchor="middle" class="tagn">${n}</text></g>`;
  const tags = tag(1, m.knob, -11.6, -9.6) + tag(2, m.master, 11.4, -9.6) + tag(3, m.compass, 17.5, 12.5) + tag(4, m.crest, 0, 0) + tag(5, m.capture) + tag(6, m.chord) + tag(7, m.roller) + tag(8, m.wheel);

  // lights key
  const lkY = tv.Y(0) + 10;
  const sw = (x, col, op, wd, label) => `<line x1="${f(x)}" y1="${f(lkY - 1.8)}" x2="${f(x + 7)}" y2="${f(lkY - 1.8)}" stroke="${col}" stroke-width="${wd}" stroke-linecap="round" opacity="${op}"/><text x="${f(x + 9.5)}" y="${f(lkY)}" class="lab">${esc(label)}</text>`;
  const states = SPEC.lights.states;
  const keyLegend = `<line x1="${f(topOx)}" y1="${f(lkY - 1.8)}" x2="${f(topOx + 7)}" y2="${f(lkY - 1.8)}" stroke="#2a2a33" stroke-width="1.6" stroke-linecap="round"/><text x="${f(topOx + 9.5)}" y="${f(lkY)}" class="lab">outside the key</text>`
    + sw(topOx + 57, TR.bass.col, 0.42, 1.5, states[0].name + ', in its track\'s colour')
    + sw(topOx + 148, TR.bass.col, 0.95, 2.1, states[1].name)
    + sw(topOx + 200, '#ffffff', 1, 2.6, states[2].name)
    + `<text x="${f(topOx)}" y="${f(lkY + 7.6)}" class="lab dimc">Scene shown: key of G, a C chord playing. Front row on Chords, back row on Bass to B4 and Lead from C5.</text>`;

  const legendY = lkY + 19;
  const AR = H.knobs.at_rest, HT = H.knobs.hold_track, HM = H.knobs.hold_master, CO = H.compass, BI = H.bar_indicator, OA = SPEC.open_area;
  const barOpt = decision(SPEC, BI.decision).options.find((o) => o.id === BI.current);
  const LEG0 = [
    ['1', `Seven tracks. Turn: ${AR.track_turn}. Click: ${AR.track_click}. Push and turn: ${AR.track_push_and_turn}.`],
    ['', `Hold one: the other knobs become its sound (${HT.other_knobs.join(', ')}); the wheel ${HT.wheel}; touch a key and ${HT.touch_a_key}.`],
    ['2', `Master. Turn: ${AR.master_turn}. Click: ${AR.master_click}. Four taps: ${AR.master_four_taps}.`],
    ['', `Hold it: the other knobs become ${HM.other_knobs.join(', ')}.`],
    ['3', `Compass, ${CO.screen}. Turn: ${CO.ring_turn}. Press: ${CO.press}.`],
    ['4', BI.status === 'owner' ? `The ${SPEC.tracks.loop_length_bars} bars (${BI.decision}, the owner's choice): ${barOpt.what.charAt(0).toLowerCase() + barOpt.what.slice(1)}` : `The ${SPEC.tracks.loop_length_bars} bars, still ${BI.status} (${BI.decision}); shown: option ${BI.current}, ${barOpt.what.charAt(0).toLowerCase() + barOpt.what.slice(1)}`],
    ['5', `Capture, ${OA.capture.what}: ${OA.capture.does}. Undo, ${OA.undo.what}: ${OA.undo.does}.`],
    ['6', `Chord types, the Orchid's eight. Tap: ${OA.chord_types.tap}. Hold: ${OA.chord_types.hold}.`],
    ['7', `Voicing roller: ${OA.voicing_roller.does}.`],
    ['8', `Morph wheel. Turn: ${OA.morph_wheel.turn}. Press down: ${OA.morph_wheel.press_down}.`],
  ];
  const LEG = [];
  for (const [n, t] of LEG0) wrap(t, 104).forEach((line, i) => LEG.push([i === 0 ? n : '', line]));
  let legend = '';
  LEG.forEach(([n, t], i) => {
    const y = legendY + i * 8.2;
    if (n) legend += `<circle cx="${f(topOx + 3.5)}" cy="${f(y - 1.9)}" r="3.1" fill="none" stroke="${T.dim}" stroke-width="0.45"/><text x="${f(topOx + 3.5)}" y="${f(y - 0.2)}" text-anchor="middle" class="tagn" fill="${T.dim}">${n}</text>`;
    legend += `<text x="${f(topOx + 10)}" y="${f(y)}" class="lab">${esc(t)}</text>`;
  });

  const sideTitleY = legendY + LEG.length * 8.2 + 10;
  const sideOy = sideTitleY + 62;
  const sv = sideView((W - P.bodyD) / 2, sideOy);
  const zb = sideOy + 7;
  let dims = '';
  dims += hdim(tv.X(0), tv.X(P.bodyW), tv.Y(P.bodyD) - 6.5, `${P.bodyW} wide`, -2);
  dims += vdim(tv.X(P.bodyW) + 19, tv.Y(P.bodyD), tv.Y(0), `${P.bodyD}`, -1);
  dims += hdim(sv.X(P.lip), sv.X(P.yFar), zb, `front ${P.Ln}`) + hdim(sv.X(P.yFar), sv.X(P.yHood), zb, `back row ${P.Lf}`) + hdim(sv.X(P.yHood), sv.X(P.bodyD), zb, `hood ${P.hood + P.back}`);
  dims += vdim(sv.X(P.bodyD) + 9, sv.Y(P.hoodTop), sv.Y(0), `${P.hoodTop}`, 1);
  dims += vdim(sv.X(-8), sv.Y(P.hN), sv.Y(0), `${P.hN}`, -1);

  const keyTitleY = sideOy + 30;
  const SCALE = 3;
  const ksOx = (W - (P.Ln + 12) * SCALE) / 2 + 5 * SCALE, ksOy = keyTitleY + 12 + (P.hN + 1) * SCALE;
  const ks = keySection(ksOx, ksOy, SCALE);
  const km = ks.marks;
  const ktag = (ch, p, dx = 0, dy = 0) => `<g><circle cx="${f(ks.X(p[0]) + dx)}" cy="${f(ks.Y(p[1]) + dy)}" r="3.3" fill="${T.bg}" stroke="${T.ink}" stroke-width="0.5"/><text x="${f(ks.X(p[0]) + dx)}" y="${f(ks.Y(p[1]) + dy + 1.6)}" text-anchor="middle" class="tagn">${ch}</text></g>`;
  const ktags = ktag('a', km.arms) + ktag('b', km.travel, 9, 0) + ktag('c', km.spring, 0, 0) + ktag('d', km.click, 7.5, -4) + ktag('e', km.floor, -8, 1.5) + ktag('f', km.carrier, 0, 0) + ktag('g', km.light, -9, 0);
  const MECH = K.mechanism, FEEL = K.feel, SENS = K.sensing;
  const KLEG0 = [
    ['a', `${MECH.guide}`],
    ['b', `${K.travel} mm straight down, the same wherever you press, on both rows.`],
    ['c', `A preloaded spring: about ${FEEL.force_from_top} g from the very top, ${FEEL.force_rise}.`],
    ['d', `${cap(FEEL.click)}.`],
    ['e', `A soft floor of ${K.soft_floor} mm: lean into it for pressure.`],
    ['f', `${cap(SENS.method)}, ${SENS.rate_per_key_hz.toLocaleString('en')} times a second.`],
    ['g', `${cap(SPEC.lights.per_key)}.`],
  ];
  const KLEG = [];
  for (const [n, t] of KLEG0) wrap(t, 104).forEach((line, i) => KLEG.push([i === 0 ? n : '', line]));
  const kyBase = ksOy + 10;
  let klegend = '';
  KLEG.forEach(([n, t], i) => { const y = kyBase + 6 + i * 8.2; if (n) klegend += `<circle cx="${f(topOx + 3.5)}" cy="${f(y - 1.9)}" r="3.1" fill="none" stroke="${T.dim}" stroke-width="0.45"/><text x="${f(topOx + 3.5)}" y="${f(y - 0.2)}" text-anchor="middle" class="tagn" fill="${T.dim}">${n}</text>`; klegend += `<text x="${f(topOx + 10)}" y="${f(y)}" class="lab">${esc(t)}</text>`; });
  const H_total = kyBase + 6 + KLEG.length * 8.2 + 14;

  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: ${T.ink}; }
    .head { font-size: 7.5px; font-weight: 600; letter-spacing: 0.2px; }
    .lab { font-size: 5.3px; }
    .dimc { fill: ${T.dim}; }
    .tiny { font-size: 3.5px; font-weight: 600; }
    .zone { font-size: 4.4px; font-weight: 700; }
    .tagn { font-size: 4.2px; font-weight: 700; }
    .cname { font-size: 7.5px; font-weight: 700; }
    .csub { font-size: 3.1px; fill: ${T.dim}; font-weight: 600; }
    .dim line { stroke: ${T.dim}; stroke-width: 0.4; }
    .dim text { font-size: 5.6px; fill: ${T.dim}; }
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="15" text-anchor="middle" class="head">The face, to scale (mm)</text>
  <text x="${W / 2}" y="${f(H_total - 4)}" text-anchor="middle" class="lab dimc">Rendered from spec/instrument.toml, revision ${SPEC.revision} (${SPEC.updated}). Every value here is ${'proposed'} unless the spec marks it owner.</text>
  ${tv.svg}
  <g filter="url(#glow)" opacity="0.85">${tv.glow}</g>
  ${tags}
  ${keyLegend}
  ${legend}
  <text x="${W / 2}" y="${f(sideTitleY)}" text-anchor="middle" class="head">Side, same scale</text>
  <text x="${f(sv.X(-16))}" y="${f(sv.Y(P.orchid.h) - 2)}" class="lab dimc">Orchid 50</text>
  ${sv.svg}
  <g filter="url(#glow)" opacity="0.8">${sv.glow}</g>
  ${dims}
  <text x="${W / 2}" y="${f(keyTitleY)}" text-anchor="middle" class="head">One key, cut front to back (3 times size)</text>
  ${ks.svg}
  <g filter="url(#glow)" opacity="0.8">${ks.glow}</g>
  ${ktags}
  ${klegend}
  </svg>`;
  const out = path.join(__dirname, 'face');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(300);
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', 'size', W * 4, 'x', Math.ceil(H_total * 4));
})();
