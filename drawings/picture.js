// The screen's one picture (D-032, owner; its exact division and sizes, D-033, proposed), shared by every
// drawing that shows it. The circle of fifths fills the screen's border: majors in the outer band, their
// relative minors in the inner band, cell against cell with a thin dark line between them. Along each side the
// lines point at the screen's centre; at the corners they run from the screen's corner to the middle's corner,
// like the mitres of a picture frame. Cells carry names only. The middle shows the chord's name over the double
// staff, with its numeral between the staves, or whatever is being changed while it is changed.
// Units are mm, in SVG coordinates (y down). Text that must fit its room carries data-maxw; checkFit() measures
// it in the browser and the drawing fails if any overflows. Layout errors the code can see itself throw.
const { loadSpec, decision } = require('../tools/spec.js');
const SPEC = loadSpec();
const PANEL = SPEC.hood.compass.picture_size;          // [48.96, 36.72], the 2.4-inch panel (D-030, S-21)
const layoutFromSpec = () => decision(SPEC, 'D-033').layout;
// D-033's first alternative: every line at the centre, the bands scaled with the screen, smaller names.
const literalLayout = () => {
  const L = layoutFromSpec(), lit = decision(SPEC, 'D-033').literal;
  return { ...L, band_top: lit.band_top, side_ratio: lit.side_ratio, fonts: { ...L.fonts, ...lit.fonts } };
};

const f = (n) => (Math.round(n * 1000) / 1000).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

// Fifths order from C; relative minors aligned with their majors; the owner's app's spelling (S-20).
const MAJ = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯', 'D♭', 'A♭', 'E♭', 'B♭', 'F'];
const MIN = ['Am', 'Em', 'Bm', 'F♯m', 'C♯m', 'G♯m', 'D♯m', 'B♭m', 'Fm', 'Cm', 'Gm', 'Dm'];
// Sharps (+) or flats (-) in each major key's signature, in MAJ's order; a minor key has its relative major's.
const SIG = [0, 1, 2, 3, 4, 5, 6, -5, -4, -3, -2, -1];

function signature(key, mode) {
  const i = mode === 'minor' ? MIN.indexOf(key) : MAJ.indexOf(key);
  if (i < 0) throw new Error(`unknown key ${key} ${mode}`);
  return SIG[i];
}

// The cells at the seam between sharps and flats are spelled as the key spells them (D-033): with sharps,
// C♯ and A♯m; with flats, G♭ and E♭m; in C and A minor, as the owner's app spells them.
function spell(name, sig) {
  if (sig > 0) return { 'D♭': 'C♯', 'B♭m': 'A♯m' }[name] || name;
  if (sig < 0) return { 'F♯': 'G♭', 'D♯m': 'E♭m' }[name] || name;
  return name;
}

// Staff steps of the sharps and flats of a key signature, counted from the bottom line, in writing order.
const KEY_STEPS = {
  treble: { sharp: [8, 5, 9, 6, 3, 7, 4], flat: [4, 7, 3, 6, 2, 5, 1] },
  bass: { sharp: [6, 3, 7, 4, 1, 5, 2], flat: [2, 5, 1, 4, 0, 3, -1] },
};

// Advance widths of Inter SemiBold in em, measured in Chromium (no kerning between these glyphs); used to place
// a numeral's figure and to keep the chord's notes clear of it. checkFit() measures the real thing.
const NUMERAL_EM = { I: 0.2769, V: 0.7275, i: 0.2617, v: 0.5869, '°': 0.458, 'ø': 0.6089, '♭': 0.4717, '♯': 0.5, '+': 0.6729 };
const TABULAR_DIGIT_EM = 0.647;
const numeralWidth = (s, size) => [...s].reduce((a, ch) => {
  if (!(ch in NUMERAL_EM)) throw new Error(`no measured width for '${ch}' in a numeral`);
  return a + NUMERAL_EM[ch];
}, 0) * size;

// The six chords a key lights, with numerals and colours. A chord keeps its colour when you move between a
// major key and its relative minor, as in the owner's app: the colour belongs to its place in the major key.
function keyChords(key, mode, colours) {
  const k = mode === 'minor' ? MIN.indexOf(key) : MAJ.indexOf(key);
  if (k < 0) throw new Error(`unknown key ${key}`);
  const at = (i) => (i + 12) % 12, C = colours;
  const rows = mode === 'minor'
    ? [[MAJ[at(k - 1)], 'VI', C.IV], [MAJ[k], 'III', C.I], [MAJ[at(k + 1)], 'VII', C.V], [MIN[at(k - 1)], 'iv', C.ii], [MIN[k], 'i', C.vi], [MIN[at(k + 1)], 'v', C.iii]]
    : [[MAJ[at(k - 1)], 'IV', C.IV], [MAJ[k], 'I', C.I], [MAJ[at(k + 1)], 'V', C.V], [MIN[at(k - 1)], 'ii', C.ii], [MIN[k], 'vi', C.vi], [MIN[at(k + 1)], 'iii', C.iii]];
  const out = {};
  for (const [name, numeral, colour] of rows) out[name] = { numeral, colour };
  return out;
}

// Rectangles centred on the screen's centre, as half-widths and half-heights: the screen, the edge between the
// bands, and the middle. Side bands are side_ratio times as thick as the top and bottom ones, so each corner
// line runs straight through all three corners.
function frame(L) {
  const W2 = PANEL[0] / 2, H2 = PANEL[1] / 2, r = L.side_ratio, [a, b] = L.band_top;
  return { W2, H2, rects: [[W2, H2], [W2 - r * a, H2 - a], [W2 - r * (a + b), H2 - a - b]] };
}

// The four corners of every cell in one band, clockwise from the top-left corner. Along each side the band's
// edges are cut where rays from the centre through the screen edge's thirds cross them.
function bandCells(L, band) {
  const { W2, H2, rects } = frame(L), n = L.cells_per_side;
  const [ow, oh] = rects[band], [iw, ih] = rects[band + 1];
  // positions along one edge, corner to corner: the corners, then where the rays cross
  const cuts = (len, across, fullAcross, fullAlong) => {
    const out = [-len];
    for (let c = 1; c < n; c++) out.push((-1 + 2 * c / n) * fullAlong * (across / fullAcross));
    out.push(len);
    return out;
  };
  const sides = [
    (t, w, h) => [t, -h],     // top, left to right
    (t, w, h) => [w, t],      // right, top to bottom
    (t, w, h) => [-t, h],     // bottom, right to left
    (t, w, h) => [-w, -t],    // left, bottom to top
  ];
  const cells = [];
  sides.forEach((side, s) => {
    const horiz = s % 2 === 0;
    const oc = horiz ? cuts(ow, oh, H2, W2) : cuts(oh, ow, W2, H2);
    const ic = horiz ? cuts(iw, ih, H2, W2) : cuts(ih, iw, W2, H2);
    for (let c = 0; c < n; c++) {
      cells.push({ side: s, pts: [side(oc[c], ow, oh), side(oc[c + 1], ow, oh), side(ic[c + 1], iw, ih), side(ic[c], iw, ih)] });
    }
  });
  return cells;
}

// Move each edge of a convex polygon (clockwise in SVG coordinates) inward by d.
function inset(points, d) {
  const n = points.length, lines = [];
  for (let i = 0; i < n; i++) {
    const [x1, y1] = points[i], [x2, y2] = points[(i + 1) % n];
    const len = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / len, ny = (x2 - x1) / len;
    lines.push([x1 + nx * d, y1 + ny * d, x2 + nx * d, y2 + ny * d]);
  }
  return lines.map((cur, i) => {
    const [a1, b1, a2, b2] = lines[(i + n - 1) % n], [c1, d1, c2, d2] = cur;
    const den = (a1 - a2) * (d1 - d2) - (b1 - b2) * (c1 - c2);
    return [((a1 * b2 - b1 * a2) * (c1 - c2) - (a1 - a2) * (c1 * d2 - d1 * c2)) / den,
      ((a1 * b2 - b1 * a2) * (d1 - d2) - (b1 - b2) * (c1 * d2 - d1 * c2)) / den];
  });
}

// The stretch of a convex polygon along the horizontal line at y.
function spanAt(points, y) {
  const xs = [];
  for (let i = 0; i < points.length; i++) {
    const [x1, y1] = points[i], [x2, y2] = points[(i + 1) % points.length];
    if ((y1 - y) * (y2 - y) <= 0 && y1 !== y2) xs.push(x1 + (x2 - x1) * (y - y1) / (y2 - y1));
  }
  return xs.length >= 2 ? [Math.min(...xs), Math.max(...xs)] : null;
}

// Spelled notes, written letter, accidental, octave: 'A3', 'F♯4', 'B♭2'. Spelling is the chord's or the key's
// (D-040); the renderer only writes what it is given.
const LETTERS = 'CDEFGAB';
const ALT = { '': 0, '♯': 1, '♭': -1, '𝄪': 2, '𝄫': -2 };
function parseNote(s) {
  const m = /^([A-G])(♯|♭|𝄪|𝄫)?(-?\d)$/u.exec(s);
  if (!m) throw new Error(`not a spelled note: ${s}`);
  return { name: s, letter: m[1], alt: ALT[m[2] || ''], dia: +m[3] * 7 + LETTERS.indexOf(m[1]) };
}
// The key signature's accidental on a letter: +1, -1 or 0.
function keyAlt(letter, sig) {
  if (sig > 0) return 'FCGDAEB'.slice(0, sig).includes(letter) ? 1 : 0;
  if (sig < 0) return 'BEADGCF'.slice(0, -sig).includes(letter) ? -1 : 0;
  return 0;
}

// Engraving, in staff spaces. Accidentals are FreeSerif at 2.5 spaces, as in the key signature; each entry
// gives the glyph, how far its baseline sits below the note's middle (so its middle lands on the note), and its
// ink measured in Chromium: left and right of the glyph's origin, and below and above the note's middle.
const ACC = {
  '1': { g: '♯', down: 0.506, l: 0.125, r: 0.913, lo: -1.204, hi: 1.182 },
  '-1': { g: '♭', down: 0.35, l: 0.14, r: 0.823, lo: -0.435, hi: 1.655 },
  '0': { g: '♮', down: 0.481, l: 0.14, r: 0.81, lo: -1.206, hi: 1.207 },
  '2': { g: '𝄪', down: 0.449, l: 0.093, r: 1.033, lo: -0.467, hi: 0.466 },
  '-2': { g: '𝄫', down: 0.35, l: 0.14, r: 1.398, lo: -0.435, hi: 1.655 },
};
const HEAD = 0.743;          // a whole note's ink, either side of its middle (ellipse 0.66 x 0.46, turned 18 degrees, stroke 0.2)
const SECOND = 1.44;         // how far right the upper note of a second sits, so the two heads do not touch
const LEDGER = 1.0;          // a ledger line's reach either side of a head's middle
const ACC_GAP = 0.3;         // from an accidental's ink to the head's, clear of the ledger line's end
const ACC_COL_GAP = 0.12;    // between columns of accidentals
const ACC_CLEAR = 0.1;       // least room between two accidentals in one column
const AFTER_KEY = 0.95;      // from the key signature's last ink to the chord's first

// One staff's notes, engraved as printed music does: a second's upper note to the right of the lower (in a run
// of seconds, alternately), and accidentals in columns to the left, the highest nearest the notes, then the
// lowest, then the next highest, each in the first column where it clears the others (the usual zig-zag).
// Returns the notes with col (0 left, 1 right) and accidentals with their column's right edge, and how far the
// whole chord reaches left and right of the left column's middle.
function engraveStaff(notes) {
  const n = [...notes].sort((a, b) => a.step - b.step);
  n.forEach((note, i) => {
    if (i && note.step === n[i - 1].step) throw new Error(`two notes on one line or space: ${n[i - 1].name} and ${note.name}`);
    note.col = i && note.step - n[i - 1].step === 1 ? 1 - n[i - 1].col : 0;
  });
  const acc = n.filter((note) => note.acc !== null), order = [];
  for (let lo = 0, hi = acc.length - 1, top = true; lo <= hi; top = !top) order.push(top ? acc[hi--] : acc[lo++]);
  const cols = [];
  const clash = (a, b) => {
    const A = ACC[a.acc], B = ACC[b.acc], ya = a.step / 2, yb = b.step / 2;
    return ya + A.lo < yb + B.hi + ACC_CLEAR && yb + B.lo < ya + A.hi + ACC_CLEAR;
  };
  for (const note of order) {
    let c = 0;
    while (cols[c] && cols[c].some((o) => clash(o, note))) c++;
    (cols[c] = cols[c] || []).push(note);
    note.accCol = c;
  }
  const ledgered = (note) => note.step <= -2 || note.step >= 10;
  let edge = -(HEAD + ACC_GAP), left = n.some((note) => note.col === 0 && ledgered(note)) ? LEDGER : HEAD;
  const colRight = cols.map((col) => {
    const right = edge, w = Math.max(...col.map((o) => ACC[o.acc].r - ACC[o.acc].l));
    edge -= w + ACC_COL_GAP;
    left = Math.max(left, -(right - w));
    return right;
  });
  const right = n.length ? Math.max(...n.map((note) => note.col * SECOND + (ledgered(note) ? LEDGER : HEAD))) : 0;
  return { notes: n, colRight, left: n.length ? left : 0, right };
}

// The notes of a chord on the double staff: each on the staff of its pitch, C4 and up on the treble (D-036);
// an accidental wherever the note differs from the key signature.
function placeNotes(names, sig) {
  const staves = { treble: [], bass: [] };
  for (const s of names) {
    const p = parseNote(s), treble = p.dia >= 28;
    const step = p.dia - (treble ? 30 : 18);                // treble from E4, bass from G2, the bottom lines
    staves[treble ? 'treble' : 'bass'].push({ name: s, step, acc: p.alt === keyAlt(p.letter, sig) ? null : String(p.alt) });
  }
  return staves;
}

// A staff whose middle line is at cy; sp is the distance between lines; sig the key's sharps (+) or flats (-).
// Glyph placement measured from FreeSerif's ink: treble clef -0.9 to +0.285 em from the baseline, bass clef
// -0.755 to -0.175, sharp -0.68 to +0.28 (its middle 0.2 em up), flat -0.81 to +0.04 (its belly's middle 0.14
// em up). The chord's engraved notes (engraveStaff) stand with their left column at nx.
function staff(x, cy, width, sp, clef, sig, eng, nx) {
  let s = '';
  const yOf = (step) => cy + 2 * sp - step * sp / 2;
  const stroke = `stroke="#cfcfd6" stroke-width="${f(sp * 0.08)}"`;
  for (let i = 0; i < 5; i++) s += `<line x1="${f(x)}" y1="${f(yOf(2 * i))}" x2="${f(x + width)}" y2="${f(yOf(2 * i))}" ${stroke}/>`;
  s += clef === 'treble'
    ? `<text x="${f(x + sp * 0.2)}" y="${f(cy + sp * 1.664)}" class="mus" font-size="${f(sp * 5.74)}" style="fill:#ececf2">\u{1D11E}</text>`
    : `<text x="${f(x + sp * 0.2)}" y="${f(cy + sp * 2.146)}" class="mus" font-size="${f(sp * 5.69)}" style="fill:#ececf2">\u{1D122}</text>`;
  const steps = KEY_STEPS[clef][sig > 0 ? 'sharp' : 'flat'].slice(0, Math.abs(sig));
  steps.forEach((st, i) => {
    const kx = x + sp * (4.3 + i), up = sig > 0 ? 0.506 : 0.35;
    s += `<text x="${f(kx)}" y="${f(yOf(st) + sp * up)}" class="mus" font-size="${f(sp * 2.5)}" style="fill:#ececf2">${sig > 0 ? '♯' : '♭'}</text>`;
  });
  if (!eng || !eng.notes.length) return s;
  // ledger lines, each as long as the heads it serves
  const ledgers = new Map();
  for (const note of eng.notes) {
    const ls = [];
    for (let l = -2; l >= note.step; l -= 2) ls.push(l);
    for (let l = 10; l <= note.step; l += 2) ls.push(l);
    for (const l of ls) { const r = ledgers.get(l) || [Infinity, -Infinity]; ledgers.set(l, [Math.min(r[0], note.col), Math.max(r[1], note.col)]); }
  }
  for (const [l, [c0, c1]] of ledgers) s += `<line x1="${f(nx + (c0 * SECOND - LEDGER) * sp)}" y1="${f(yOf(l))}" x2="${f(nx + (c1 * SECOND + LEDGER) * sp)}" y2="${f(yOf(l))}" ${stroke}/>`;
  for (const note of eng.notes) {
    const hx = nx + note.col * SECOND * sp, hy = yOf(note.step);
    s += `<ellipse cx="${f(hx)}" cy="${f(hy)}" rx="${f(sp * 0.66)}" ry="${f(sp * 0.46)}" fill="none" stroke="#ffffff" stroke-width="${f(sp * 0.2)}" transform="rotate(-18 ${f(hx)} ${f(hy)})"/>`;
    if (note.acc !== null) {
      const A = ACC[note.acc], ax = nx + (eng.colRight[note.accCol] - A.r) * sp;
      s += `<text x="${f(ax)}" y="${f(hy + A.down * sp)}" class="mus" font-size="${f(sp * 2.5)}" style="fill:#ececf2">${A.g}</text>`;
    }
  }
  return s;
}

// Advance widths of Inter Bold in em, measured in Chromium, for the chord's name; checkFit() measures the real
// thing.
const NAME_EM = {
  A: 0.7466, B: 0.6616, C: 0.7397, D: 0.7222, E: 0.6074, F: 0.5869, G: 0.7505, m: 0.9126, a: 0.5806, j: 0.271,
  s: 0.5601, u: 0.6226, d: 0.6304, o: 0.6133, '°': 0.4595, 'ø': 0.6133, '0': 0.6743, '1': 0.4312, '2': 0.6299,
  '3': 0.6455, '4': 0.6763, '5': 0.6392, '6': 0.6494, '7': 0.5815, '8': 0.6509, '9': 0.6494, '/': 0.3882,
  '(': 0.377, ')': 0.377, '♯': 0.5, '♭': 0.4717, '+': 0.6787, ',': 0.27,   // a comma alone is 0.334, kerned between digits 0.214
  ' ': 0.2368, r: 0.4072, i: 0.271, n: 0.6226,      // a key's name while Key is held: D major, A minor
};
const nameWidth = (s, size) => [...s].reduce((a, ch) => {
  if (!(ch in NAME_EM)) throw new Error(`no measured width for '${ch}' in a chord's name`);
  return a + NAME_EM[ch];
}, 0) * size;
const SUPER = 0.62;          // a raised extension's size, against the name's
const NAME_FLOOR = 0.8;      // the least a name may shrink to, after raising its extension

// The chord's name on the middle's top row (D-040): as it is if it fits; else with everything between the root
// and the slash raised and smaller, as chord charts often print it (Am11 becomes A m11 raised); else, rarely,
// the whole name smaller, down to NAME_FLOOR of its size.
function nameRow(name, cx, base, room, size) {
  if (nameWidth(name, size) <= room) return `<text x="${f(cx)}" y="${f(base)}" text-anchor="middle" font-size="${f(size)}" class="scr" data-maxw="${f(room)}">${esc(name)}</text>`;
  const m = /^([A-G][♯♭]?)(.*?)((?:\/[A-G][♯♭]?)?)$/u.exec(name);
  if (!m) throw new Error(`cannot split the chord name ${name}`);
  const [, root, ext, slash] = m;
  const width = (z) => nameWidth(root, z) + nameWidth(ext, z * SUPER) + nameWidth(slash, z);
  const z = Math.min(size, size * room / width(size));
  if (z < size * NAME_FLOOR) throw new Error(`the name ${name} needs ${f(width(size))} mm where the row gives ${f(room)}`);
  const raise = z * 0.73 * (1 - SUPER);                    // the raised part's capitals top out with the root's
  return `<text x="${f(cx)}" y="${f(base)}" text-anchor="middle" font-size="${f(z)}" class="scr" data-maxw="${f(room)}">${esc(root)}`
    + `<tspan dy="${f(-raise)}" font-size="${f(z * SUPER)}">${esc(ext)}</tspan><tspan dy="${f(raise)}">${esc(slash)}</tspan></text>`;
}

// Inter SemiBold's proportional figures and signs, for an extension written beside a numeral (ii11, IV13).
const EXT_EM = { '0': 0.6597, '1': 0.4229, '2': 0.623, '3': 0.6362, '4': 0.666, '5': 0.6289, '6': 0.6396, '7': 0.5762, '8': 0.6401, '9': 0.6396, '♭': 0.4717, '♯': 0.5, '+': 0.6729 };
const extWidth = (s, size) => [...s].reduce((a, ch) => {
  if (!(ch in EXT_EM)) throw new Error(`no measured width for '${ch}' in an extension`);
  return a + EXT_EM[ch];
}, 0) * size;

// Where everything in the middle goes, without drawing it: the rows, the numeral's or strip's reach, and the
// chord's place. The staves start at x; the chord's left column stands at nx. need is how far right of x the
// chord's ink would have to reach, against the staff's width; over is by how much it would run past the end.
function middleLayout(scene, box, L) {
  const m = scene.middle, sp = L.staff_space, F = L.fonts, x = box.x + 0.7, width = box.w - 1.4;
  const nameBase = box.y + 0.4 + F.name * 0.73;
  const topLine = nameBase + 1.5 * sp + 0.15;            // the treble clef's top stays just under the name
  const tm = topLine + 2 * sp, bm = tm + 7 * sp;           // the treble and bass staves' middle lines
  const gapTop = tm + 2 * sp, gapBottom = bm - 2 * sp;     // the treble's bottom line, the bass's top line
  const sig = m.sig !== undefined ? m.sig : signature(scene.key, scene.mode);
  const col = x + 4.3 * sp;                                // after the clef: the key signature's column
  const top = gapTop + 0.35 * sp;                          // the numeral's or the strip's top
  let colEnd = col;
  if (m.strip) {
    if (m.strip.items.length > 4) throw new Error('a strip of more than R, 1, 2, 3: an extended chord inverts by its root, third, fifth and seventh only (D-040)');
    const n = m.strip.items.length, sw = F.small * 1.45, gap = 0.3;
    colEnd = col + n * sw + (n - 1) * gap;
  } else if (m.numeral) {
    const nz = F.numeral, fz = nz * 0.55, figs = [...(m.figure || '')];
    if (figs.length && m.ext) throw new Error('a numeral takes a figure (an inversion) or an extension, not both (D-040)');
    const fx = col + numeralWidth(m.numeral, nz) + 0.12;
    colEnd = figs.length ? fx + TABULAR_DIGIT_EM * fz : m.ext ? fx + extWidth(m.ext, fz) : col + numeralWidth(m.numeral, nz);
  }
  const staves = placeNotes(m.notes || [], sig);
  const eng = { treble: engraveStaff(staves.treble), bass: engraveStaff(staves.bass) };
  const any = eng.treble.notes.length + eng.bass.notes.length > 0;
  const left = Math.max(eng.treble.left, eng.bass.left) * sp, right = Math.max(eng.treble.right, eng.bass.right) * sp;
  // the key signature's last ink, then room before the chord; and clear of the numeral or strip between the staves
  const keyEnd = Math.abs(sig) ? col + (Math.abs(sig) - 1) * sp + (sig > 0 ? ACC['1'].r : ACC['-1'].r) * sp : col - 0.09 * sp;
  const leftmost = Math.max(keyEnd + AFTER_KEY * sp, colEnd + 0.4 + (LEDGER - HEAD) * sp);
  let nx = Math.max(x + width * 0.6, leftmost + left);
  if (nx + right > x + width) nx = Math.max(x + width - right, leftmost + left);
  const need = leftmost + left + right - x, over = any ? Math.max(0, nx + right - (x + width)) : 0;
  return { sp, F, x, width, nameBase, topLine, tm, bm, gapTop, gapBottom, sig, col, top, colEnd, eng, nx, need: any ? need : 0, over };
}

// The middle while nothing is held, or while Key or Voicing is: the chord's name centred on the top row, over
// the treble and bass staves (each note on the staff of its pitch, D-036). Between the staves, just after the
// clef: the chord's Roman numeral with its figure or extension, or while Voicing is held the R, 1, 2 strip with
// the current one lit (D-029). The notes stand right of both, and right of the key signature.
function middleStaff(scene, box, L) {
  const m = scene.middle, P = middleLayout(scene, box, L), { sp, F, x, width, tm, bm, gapBottom, sig, col, top } = P;
  let s = m.name ? nameRow(m.name, box.x + box.w / 2, P.nameBase, width, F.name) : '', between = '';
  if (m.strip) {
    const sw = F.small * 1.45, gap = 0.3, h = F.small * 1.35;
    m.strip.items.forEach((it, i) => {
      const sx = col + i * (sw + gap), on = i === m.strip.at;
      between += `<rect x="${f(sx)}" y="${f(top)}" width="${f(sw)}" height="${f(h)}" fill="${on ? '#ffffff' : '#2a2a31'}"/>`;
      between += `<text x="${f(sx + sw / 2)}" y="${f(top + h / 2 + F.small * 0.365)}" text-anchor="middle" font-size="${f(F.small)}" class="scrs" data-maxw="${f(sw - 0.2)}" style="fill:${on ? '#111114' : '#9a9aa4'}">${esc(it)}</text>`;
    });
    if (top + h > gapBottom - 1.15) throw new Error('the strip comes too near the bass staff\'s key signature');
  } else if (m.numeral) {
    const nz = F.numeral, cap = nz * 0.73, base = top + cap, fz = nz * 0.55, fcap = fz * 0.73;
    const figs = [...(m.figure || '')], fx = col + numeralWidth(m.numeral, nz) + 0.12;
    const fig = (ch, y, tnum = true) => `<tspan x="${f(fx)}" y="${f(y)}" font-size="${f(fz)}"${tnum ? ` style="font-feature-settings:'tnum'"` : ''}>${esc(ch)}</tspan>`;
    let body = esc(m.numeral);
    if (m.ext) body += fig(m.ext, top + fcap, false);       // an extension reads across: ii11, IV13
    else if (figs.length === 1) body += fig(figs[0], top + fcap);
    else if (figs.length === 2) body += fig(figs[0], top + fcap - 0.25) + fig(figs[1], base + 0.25);
    else if (figs.length > 2) throw new Error(`a figure of ${figs.length} digits`);
    between += `<text x="${f(col)}" y="${f(base)}" font-size="${f(nz)}" class="num" data-maxw="${f(P.colEnd - col + 0.3)}" style="fill:#e6e6ee">${body}</text>`;
    if (base + (figs.length === 2 ? 0.25 : 0) > gapBottom - 1.15) throw new Error('the numeral comes too near the bass staff\'s key signature');
  }
  s += staff(x, tm, width, sp, 'treble', sig, P.eng.treble, P.nx) + staff(x, bm, width, sp, 'bass', sig, P.eng.bass, P.nx) + between;
  s += `<line x1="${f(x)}" y1="${f(tm - 2 * sp)}" x2="${f(x)}" y2="${f(bm + 2 * sp)}" stroke="#cfcfd6" stroke-width="${f(sp * 0.12)}"/>`;
  // what the code can check itself: room above, below and to the right
  // the room: G5, the back row's top key, just above the treble staff; A5's head would touch the chord's name
  if (P.eng.treble.notes.some((n) => n.step > 9)) throw new Error('a treble note above G5, the room: write it an octave lower with 8va (D-036)');
  if (P.eng.bass.notes.some((n) => n.step < 0)) throw new Error('a bass note below the room: write it an octave higher with 8vb (D-036)');
  const lowest = bm + 2 * sp + (sig <= -5 ? 0.45 * sp : 0);  // the fifth flat sits on the bass staff's bottom line
  if (lowest > box.y + box.h - 0.05) throw new Error(`the double staff overflows the middle by ${f(lowest - box.y - box.h + 0.05)} mm`);
  if (P.over > 0.001 && !m.allow_over) throw new Error(`the chord runs ${f(P.over)} mm past the end of the staff`);
  return s;
}

// The middle while a knob or Master is held: what is being changed, large, with a line or two under it, and
// for a value inside a range, a thin bar.
function middleText(m, box, L) {
  const cx = box.x + box.w / 2, F = L.fonts, big = m.big_size || F.held, lines = m.small || [];
  const blockH = big * 0.73 + lines.length * F.small * 1.5 + (m.bar !== undefined ? 2.4 : 0);
  const top = box.y + (box.h - blockH) / 2;
  let s = `<text x="${f(cx)}" y="${f(top + big * 0.73)}" text-anchor="middle" font-size="${f(big)}" class="scr" data-maxw="${f(box.w - 1.4)}" style="fill:${m.accent || '#ffffff'}">${esc(m.big)}</text>`;
  lines.forEach((line, i) => { s += `<text x="${f(cx)}" y="${f(top + big * 0.73 + (i + 1) * F.small * 1.5)}" text-anchor="middle" font-size="${f(F.small)}" class="scrs" data-maxw="${f(box.w - 1.4)}">${esc(line)}</text>`; });
  if (m.bar !== undefined) {
    const bw = box.w - 5, bx = cx - bw / 2, by = top + blockH - 0.7;
    s += `<rect x="${f(bx)}" y="${f(by)}" width="${f(bw)}" height="0.7" fill="#2a2a31"/><rect x="${f(bx)}" y="${f(by)}" width="${f(bw * m.bar)}" height="0.7" fill="${m.accent || '#ffffff'}"/>`;
  }
  return s;
}

// The middle's box, inside the dark line round it, for a picture centred at (cx, cy).
function middleBox(cx, cy, L) {
  const [mw, mh] = frame(L).rects[2];
  return { x: cx - mw + L.line / 2, y: cy - mh + L.line / 2, w: 2 * mw - L.line, h: 2 * mh - L.line };
}

// The picture, centred at (cx, cy). scene: { key, mode, sounding, dim, middle }: the key's six chords light in
// their colours, the sounding chord's cell lights white (as a pressed key does), and middle is
//   { kind: 'staff', name, numeral, figure | ext | strip: { items, at }, notes }  (notes spelled, as 'F♯4';
//     the key signature follows the key unless middle.sig overrides it)
//   or { kind: 'text', big, big_size, small: [lines], accent, bar }.
function picture(cx, cy, scene, L = layoutFromSpec()) {
  const { W2, H2, rects } = frame(L), F = L.fonts, C = L.colours;
  const lit = keyChords(scene.key, scene.mode, L.function_colours), sig = signature(scene.key, scene.mode);
  const P = ([x, y]) => [cx + x, cy + y];
  const pts = (arr) => arr.map(([x, y]) => `${f(x)},${f(y)}`).join(' ');
  let s = `<rect x="${f(cx - W2)}" y="${f(cy - H2)}" width="${f(2 * W2)}" height="${f(2 * H2)}" fill="${C.line}"/>`;
  let cells = '', labels = '';
  for (const band of [0, 1]) {
    bandCells(L, band).forEach((cell, i) => {
      const major = L.order[i], name = band === 0 ? major : MIN[MAJ.indexOf(major)];
      const poly = cell.pts.map(P), inner = inset(poly, L.line / 2), hit = lit[name], now = name === scene.sounding;
      const fill = now ? C.sounding : hit ? hit.colour : band === 0 ? C.unlit_outer : C.unlit_inner;
      cells += `<polygon points="${pts(inner)}" fill="${fill}"/>`;
      const fz = band === 0 ? F.major : F.minor;
      const mx = inner.reduce((a, p) => a + p[0], 0) / 4, my = inner.reduce((a, p) => a + p[1], 0) / 4;
      const ink = hit || now ? C.lit_ink : band === 0 ? C.unlit_ink_outer : C.unlit_ink_inner;
      const y = my + fz * 0.365, a = spanAt(inner, y - fz * 0.73), b = spanAt(inner, y);
      const room = a && b ? Math.min(a[1], b[1]) - Math.max(a[0], b[0]) - 2 * L.pad : 0;
      // a minor's m may be set smaller than its letter (D-033's minor_m), so the names fit the equal rings (D-038)
      const shown = spell(name, sig), mm = band === 1 && L.minor_m && L.minor_m !== 1 && shown.endsWith('m');
      const body = mm ? `${esc(shown.slice(0, -1))}<tspan font-size="${f(fz * L.minor_m)}">m</tspan>` : esc(shown);
      labels += `<text x="${f(mx)}" y="${f(y)}" text-anchor="middle" font-size="${f(fz)}" class="cell" data-maxw="${f(room)}" style="fill:${ink}">${body}</text>`;
    });
  }
  const box = middleBox(cx, cy, L);
  s += `<rect x="${f(box.x)}" y="${f(box.y)}" width="${f(box.w)}" height="${f(box.h)}" fill="${C.middle}"/>`;
  s += `<g opacity="${scene.dim || 1}">${cells}${labels}</g>`;
  s += scene.middle.kind === 'staff' ? middleStaff(scene, box, L) : middleText(scene.middle, box, L);
  return s;
}

// The hood's eight knob centres (mm from the body's left edge) at the spec's spacing; the screen takes the
// room between knobs 4 and 5.
function knobCentres() {
  const BW = SPEC.body.width, CHEEK = SPEC.body.cheek, pitch = SPEC.hood.knobs.pitch;
  return [...[0, 1, 2, 3].map((i) => CHEEK + pitch * (i + 0.5)), ...[3, 2, 1, 0].map((i) => BW - CHEEK - pitch * (i + 0.5))];
}

// Run in the page after rendering: every text with data-maxw must fit. Returns the ones that do not.
async function checkFit(page) {
  return page.evaluate(() => [...document.querySelectorAll('text[data-maxw]')]
    .map((t) => ({ text: t.textContent, w: t.getBBox().width, max: +t.dataset.maxw }))
    .filter((r) => r.w > r.max + 0.01)
    .map((r) => `${r.text}: ${r.w.toFixed(2)} mm in ${r.max.toFixed(2)}`));
}

// CSS classes the picture uses; drawings put this in their <style>.
const PICTURE_CSS = `
    .cell { font-family: Inter, sans-serif; font-weight: 700; }
    .num { font-family: Inter, sans-serif; font-weight: 600; }
    .mus { font-family: FreeSerif, serif; }
    .scr { font-family: Inter, sans-serif; font-weight: 700; fill: #ffffff; }
    .scrs { font-family: Inter, sans-serif; font-weight: 600; fill: #b8b8c2; }`;

// The moment most drawings show: key of G, C/E sounding (IV6, first inversion): G4 and C5 from the back row on
// the treble staff, E3 from the front row on the bass.
const SCENE_AT_REST = {
  key: 'G', mode: 'major', sounding: 'C',
  middle: { kind: 'staff', name: 'C/E', numeral: 'IV', figure: '6', notes: ['E3', 'G4', 'C5'] },
};

// The moment the face and hood drawings show: key of G; the left hand holds C3 on the front row (Chords, so a
// C chord, root position) and the right hand E5 on the back row (Lead).
const SCENE_FACE = {
  key: 'G', mode: 'major', sounding: 'C',
  middle: { kind: 'staff', name: 'C', numeral: 'IV', notes: ['C3', 'E3', 'G3', 'E5'] },
};

module.exports = {
  picture, keyChords, knobCentres, checkFit, frame, bandCells, signature, spell, literalLayout, layoutFromSpec,
  middleBox, middleLayout, nameWidth, parseNote, keyAlt, PANEL, PICTURE_CSS, SCENE_AT_REST, SCENE_FACE, MAJ, MIN, SIG,
};
