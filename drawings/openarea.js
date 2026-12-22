// The open area (front right, D-023): capture bar, undo, the eight chord types, the voicing control and the
// morph wheel, drawn from the spec. Shared by drawings/face.js (the design as it stands) and drawings/screen.js
// (as it stands and as D-034 would change it). Coordinates are the body's, in mm: x from the left edge, y from
// the front edge (up the page). X() and Y() map them to the canvas; k is the drawing's scale.
const f = (n) => (Math.round(n * 100) / 100).toString();

// variant: 'roller' (D-023 as it stands), 'holds' (D-034: Key and Voicing keys in the roller's place) or
// 'grammar' (D-072: Undo in the Capture bar's place, and Sound, Key, Voicing and Song as a third column of keys).
// T: colours { faint, dim, metal, rec }; wheelCol: the colour of the track the wheel is working on.
// opts.lit: chord-type keys shown latched, lit white as a pressed key is (D-039, proposed).
function openArea(SPEC, X, Y, k, variant, T, wheelCol, opts = {}) {
  const lit = new Set(opts.lit || []);
  const OA = SPEC.open_area, K = SPEC.keys, B = SPEC.body;
  const rect = (x, y, w, h, extra) => `<rect x="${f(X(x))}" y="${f(Y(y + h))}" width="${f(w * k)}" height="${f(h * k)}" ${extra}/>`;
  const circ = (x, y, r, extra) => `<circle cx="${f(X(x))}" cy="${f(Y(y))}" r="${f(r * k)}" ${extra}/>`;
  const seg = (x1, y1, x2, y2, extra) => `<line x1="${f(X(x1))}" y1="${f(Y(y1))}" x2="${f(X(x2))}" y2="${f(Y(y2))}" ${extra}/>`;
  // a key's label; maxw (mm) is the room on the key, which drawings check in the browser (checkFit in picture.js)
  const label = (x, y, text, maxw, size = 3.5, col = T.dim) => `<text x="${f(X(x))}" y="${f(Y(y) + size * 0.36 * k)}" text-anchor="middle" font-size="${f(size * k)}" font-weight="600" data-maxw="${f(maxw * k)}" style="fill:${col}">${text}</text>`;
  const sw = (w) => `stroke-width="${f(w * k)}"`;
  let s = '', glow = '';
  const px = B.cheek + 7 * K.white_pitch;                 // where the front row ends
  const pk = { x: px + 2.5, y: B.front_lip + 0.2 };
  const [capW, capH] = OA.capture.size;
  if (variant === 'grammar') return grammar();
  // capture bar and undo
  s += rect(pk.x, pk.y + 1.2, capW, capH, `rx="${f(3.5 * k)}" fill="#1b1b22" stroke="${T.rec}" ${sw(0.8)}`);
  s += rect(pk.x + 4.4, pk.y + 5.7, 3.7, 24.5, `rx="${f(1.8 * k)}" fill="${T.rec}" opacity="0.85"`);
  s += rect(pk.x, pk.y + 37.6, capW, 9.4, `rx="${f(3 * k)}" fill="#1b1b22" stroke="${T.faint}" ${sw(0.6)}`);
  s += `<path d="M ${f(X(pk.x + 8.6))} ${f(Y(pk.y + 42.9))} a ${f(2.4 * k)} ${f(2.4 * k)} 0 1 0 ${f(-2.2 * k)} ${f(2.6 * k)}" fill="none" stroke="${T.dim}" ${sw(0.6)}/>`
    + `<path d="M ${f(X(pk.x + 5.6))} ${f(Y(pk.y + 44.7))} l ${f(0.9 * k)} ${f(-1.6 * k)} l ${f(1.0 * k)} ${f(1.5 * k)} z" fill="${T.dim}"/>`;
  // the eight chord types, two columns of four
  const ckx = pk.x + 15.5, cky = pk.y + 1.0, cp = OA.chord_types.key_pitch, cw = OA.chord_types.key_size;
  const names = OA.chord_types.keys, half = names.length / 2;
  for (let r = 0; r < half; r++) for (let c = 0; c < 2; c++) {
    const x = ckx + c * cp, y = cky + (half - 1 - r) * cp;
    const on = lit.has(names[c * half + r]);
    const el = rect(x, y, cw, cw - 0.3, `rx="${f(2.2 * k)}" fill="${on ? '#f4f4f8' : '#1b1b22'}" stroke="${on ? '#ffffff' : T.faint}" ${sw(0.5)}`);
    s += el;
    s += label(x + cw / 2, y + (cw - 0.3) / 2, names[c * half + r], cw - 1.4, 3.5, on ? '#111114' : T.dim);
  }
  // the voicing control: the roller (D-023), or Key above Voicing (D-034)
  const vx = ckx + 2 * cp + 2.2, vy0 = pk.y + 1.0, [rw, rh] = OA.voicing_roller.size;
  const marks = { capture: [pk.x + 6.2, pk.y + 18], chord: [ckx + cp - 0.5, cky + 2 * cp - 0.6] };
  if (variant === 'roller') {
    s += rect(vx, vy0, rw, rh, `rx="${f(2.2 * k)}" fill="#121217" stroke="${T.faint}" ${sw(0.5)}`);
    s += rect(vx + 1.2, vy0 + 8, rw - 2.4, rh - 16, `rx="${f(1.4 * k)}" fill="#2c2c35" stroke="${T.metal}" ${sw(0.4)}`);
    for (let j = 0; j < 13; j++) { const yy = vy0 + 9.2 + j * 2.4; s += seg(vx + 1.6, yy, vx + rw - 1.6, yy, `stroke="#55555f" ${sw(0.45)}`); }
    marks.roller = [vx + rw / 2, vy0 + rh / 2];
  } else {
    const D34 = SPEC.decisions.find((d) => d.id === 'D-034'), [kw, kh] = D34.key_size;
    const kx = ckx + 2 * cp + 0.7, gap = rh - 2 * kh;
    for (const [i, name] of [[0, 'Voicing'], [1, 'Key']]) {
      const y = vy0 + i * (kh + gap);
      s += rect(kx, y, kw, kh, `rx="${f(2.2 * k)}" fill="#1b1b22" stroke="${T.ink || '#ece9e2'}" ${sw(0.6)}`);
      s += label(kx + kw / 2, y + kh / 2, name, kw - 1.4, 2.6, T.ink || '#ece9e2');
    }
    marks.key = [kx + kw / 2, vy0 + kh + gap + kh / 2];
    marks.voicing = [kx + kw / 2, vy0 + kh / 2];
  }
  // the morph wheel, where it has always been
  const wr = OA.morph_wheel.diameter / 2, wx = vx + rw + 3.2 + wr, wy = pk.y + 24.2;
  s += circ(wx, wy, wr, `fill="#1a1a21" stroke="${T.metal}" ${sw(0.6)}`);
  for (let j = 0; j < 24; j++) {
    const a = (j + 0.5) / 24 * 2 * Math.PI, on = j < 9;
    const el = circ(wx + (wr - 3) * Math.sin(a), wy + (wr - 3) * Math.cos(a), on ? 1.15 : 0.8, `fill="${on ? wheelCol : '#33333d'}" opacity="${on ? 0.95 : 1}"`);
    s += el; if (j === 8) glow += el;
  }
  s += circ(wx, wy, wr - 7, `fill="#111116" stroke="#3b3b46" ${sw(0.4)}`);
  s += circ(wx + 7.5, wy + 7.5, 2.2, `fill="#0b0b0f" stroke="#3b3b46" ${sw(0.35)}`);
  marks.wheel = [wx, wy];
  return { svg: s, glow, marks, bounds: { x0: pk.x - 1, x1: wx + wr + 1, y0: pk.y, y1: pk.y + 50 } };

  // D-072, refused by the owner on 2026-12-22 and drawn until Q-23 is answered: one grid of 11 mm keys on the chord keys' 12 mm pitch, Undo alone at the left.
  function grammar() {
    const D72 = SPEC.decisions.find((d) => d.id === 'D-072'), kk = D72.key_size;
    const cp = OA.chord_types.key_pitch, names = OA.chord_types.keys, half = names.length / 2;
    const ux = px + 2.5, gx = ux + kk + 4, gy = B.front_lip + 1.2;     // Undo, then the grid
    const keyAt = (x, y, text, on, ink) => {
      s += rect(x, y, kk, kk, `rx="${f(1.5 * k)}" fill="${on ? '#f4f4f8' : '#1b1b22'}" stroke="${on ? '#ffffff' : ink ? (T.ink || '#ece9e2') : T.faint}" ${sw(ink ? 0.6 : 0.5)}`);
      s += label(x + kk / 2, y + kk / 2, text, kk - 1.4, ink ? 2.6 : 3.5, on ? '#111114' : ink ? (T.ink || '#ece9e2') : T.dim);
    };
    // Undo, level with the back row of the grid
    s += rect(ux, gy + 3 * cp, kk, kk, `rx="${f(1.5 * k)}" fill="#1b1b22" stroke="${T.faint}" ${sw(0.5)}`);
    s += `<path d="M ${f(X(ux + 7.6))} ${f(Y(gy + 3 * cp + 4.6))} a ${f(2.4 * k)} ${f(2.4 * k)} 0 1 0 ${f(-2.2 * k)} ${f(2.6 * k)}" fill="none" stroke="${T.dim}" ${sw(0.6)}/>`
      + `<path d="M ${f(X(ux + 4.6))} ${f(Y(gy + 3 * cp + 6.4))} l ${f(0.9 * k)} ${f(-1.6 * k)} l ${f(1.0 * k)} ${f(1.5 * k)} z" fill="${T.dim}"/>`;
    for (let r = 0; r < half; r++) for (let c = 0; c < 2; c++) keyAt(gx + c * cp, gy + (half - 1 - r) * cp, names[c * half + r], lit.has(names[c * half + r]), false);
    D72.hold_keys.forEach((name, i) => keyAt(gx + 2 * cp, gy + (half - 1 - i) * cp, name, false, true));
    const wr = OA.morph_wheel.diameter / 2, wx = gx + 2 * cp + kk + 3 + wr, wy = gy + 23;
    s += circ(wx, wy, wr, `fill="#1a1a21" stroke="${T.metal}" ${sw(0.6)}`);
    for (let j = 0; j < 24; j++) {
      const a = (j + 0.5) / 24 * 2 * Math.PI, on = j < 9;
      const el = circ(wx + (wr - 3) * Math.sin(a), wy + (wr - 3) * Math.cos(a), on ? 1.15 : 0.8, `fill="${on ? wheelCol : '#33333d'}" opacity="${on ? 0.95 : 1}"`);
      s += el; if (j === 8) glow += el;
    }
    s += circ(wx, wy, wr - 7, `fill="#111116" stroke="#3b3b46" ${sw(0.4)}`);
    s += circ(wx + 7.5, wy + 7.5, 2.2, `fill="#0b0b0f" stroke="#3b3b46" ${sw(0.35)}`);
    const marks = { undo: [ux + kk / 2, gy + 3 * cp + kk / 2], chord: [gx + cp - 0.5, gy + 2 * cp - 0.6], holds: [gx + 2 * cp + kk / 2, gy + 2 * cp - 0.6], wheel: [wx, wy] };
    return { svg: s, glow, marks, bounds: { x0: ux - 1, x1: wx + wr + 1, y0: gy - 1.2, y1: gy + 48.8 }, right: wx + wr };
  }
}

module.exports = { openArea };
