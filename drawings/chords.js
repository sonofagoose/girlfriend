// Renders drawings/chords.png from spec/instrument.toml: rich chords on the screen (D-039 and D-040, proposed).
// Am11 from one finger and the chord keys; the same chord played a note at a time, named as it grows; and what
// fits on the staff, measured: every chord the eight keys make, on every root, in every key the screen spells,
// in every inversion, close and stacked, laid out by the renderer itself. The study's numbers must match the
// ones D-040 states, or the drawing fails.
// Usage: DSF=2 node drawings/chords.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap, cap } = require('../tools/spec.js');
const P = require('./picture.js');
const { openArea } = require('./openarea.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const [D33, D36, D39, D40] = ['D-033', 'D-036', 'D-039', 'D-040'].map((id) => decision(SPEC, id) || { id, missing: true });
const L = P.layoutFromSpec(), LL = P.literalLayout();
const T = { bg: '#0b0b0d', ink: '#ece9e2', dim: '#9a988f', faint: '#4a4a54', metal: '#8c8c96', rec: SPEC.tracks.capturing_colour, accent: '#7fd1ff' };
const TRACK = Object.fromEntries(SPEC.tracks.list.map((t) => [t.id, t]));
const status = (d) => (d.status === 'owner' ? "the owner's" : d.status);
const tag = (d) => `${d.id}, ${status(d)}`;

// ---- The chord keys' rules (D-039), as code: the tones each set of keys stacks on a root, and the name. ----
const LET = 'CDEFGAB', NAT = [0, 2, 4, 5, 7, 9, 11];
const ALT_STR = { 0: '', 1: '♯', '-1': '♭', 2: '𝄪', '-2': '𝄫' }, ALTS = { '': 0, '♯': 1, '♭': -1 };
const pcOf = (letter, alt) => (NAT[LET.indexOf(letter)] + alt + 120) % 12;
// a tone: semitones and letter steps above the root
const TONE = { R: [0, 0], b3: [3, 2], M3: [4, 2], P4: [5, 3], b5: [6, 4], P5: [7, 4], M6: [9, 5], d7: [9, 6], b7: [10, 6], M7: [11, 6], M9: [14, 8], P11: [17, 10], M13: [21, 12] };
function chordOf(keys) {
  const k = new Set(keys), third = k.has('Dim') ? 'Dim' : k.has('Min') ? 'Min' : k.has('Maj') ? 'Maj' : k.has('Sus') ? 'Sus' : 'Maj';
  const eleven = k.has('Sus') && (third === 'Min' || third === 'Maj');
  const seventh = k.has('7') ? 'b7' : k.has('M7') ? 'M7' : null, six = k.has('6'), nine = k.has('9');
  const tones = { Maj: ['R', 'M3', 'P5'], Min: ['R', 'b3', 'P5'], Sus: ['R', 'P4', 'P5'], Dim: ['R', 'b3', 'b5'] }[third].slice();
  if (eleven) tones.push('P11');
  if (seventh) tones.push(seventh);
  if (six) tones.push(third === 'Dim' && !seventh ? 'd7' : seventh ? 'M13' : 'M6');
  if (nine) tones.push('M9');
  // the name, as chord charts write it
  // the name, as chord charts write it: quality, the highest number, sus4, then anything added without a seventh
  let name;
  if (third === 'Dim') {
    const core = seventh === 'b7' ? (nine ? 'ø9' : 'ø7') : seventh === 'M7' ? (nine ? '°(maj9)' : '°(maj7)') : six ? '°7' : '°';
    const adds = [...(nine && seventh !== 'b7' && seventh !== 'M7' ? ['9'] : []), ...(six && seventh ? ['13'] : [])];
    name = core + (adds.length ? `(add${adds.join(',')})` : '');
  }
  else {
    const m = third === 'Min' ? 'm' : '';
    let core;
    if (seventh) {
      const num = six ? '13' : eleven ? '11' : nine ? '9' : '7';
      core = seventh === 'M7' ? (m ? `m(maj${num})` : `maj${num}`) : m + num;
    } else core = m + (six ? (nine ? '6/9' : '6') : '');
    const adds = seventh ? [] : [...(nine && !six ? ['9'] : []), ...(eleven ? ['11'] : [])];
    const sus = third === 'Sus' ? 'sus4' : '';
    name = core + sus + (adds.length ? (core || sus ? `(add${adds.join(',')})` : `add${adds.join(',')}`) : '');
  }
  return { tones, name, third };
}
// a chord spelled on a root: letters up the stack, alterations from the semitones; null if it needs a triple
function spellOn(root, tones) {
  const l0 = LET.indexOf(root.letter), base = NAT[l0] + root.alt, out = [];
  for (const t of tones) {
    const [semi, steps] = TONE[t], li = l0 + steps, natural = NAT[li % 7] + 12 * Math.floor(li / 7), alt = base + semi - natural;
    if (Math.abs(alt) > 2) return null;
    out.push({ letter: LET[li % 7], alt, steps });
  }
  return out;
}
const shown = (notes, sig) => notes.reduce((a, n) => a + (n.alt !== P.keyAlt(n.letter, sig) ? 1 : 0) + (Math.abs(n.alt) === 2 ? 1 : 0), 0);
const MAJ_SIG = { C: 0, G: 1, D: 2, A: 3, E: 4, B: 5, 'F♯': 6, 'C♯': 7, F: -1, 'B♭': -2, 'E♭': -3, 'A♭': -4, 'D♭': -5, 'G♭': -6, 'C♭': -7 };
function scaleOf(sig) {
  const tonic = Object.keys(MAJ_SIG).find((k) => MAJ_SIG[k] === sig), l0 = LET.indexOf(tonic[0]);
  return [0, 1, 2, 3, 4, 5, 6].map((i) => { const letter = LET[(l0 + i) % 7]; return { letter, alt: P.keyAlt(letter, sig) }; });
}
// D-040's spelling: a root in the key as the key spells it; a root outside it, whichever of its spellings (the
// screen's cell's, or a letter either side) needs the fewest accidentals in this key, a double counting twice
function rootFor(pc, sig, tones) {
  const inKey = scaleOf(sig).find((s) => pcOf(s.letter, s.alt) === pc);
  if (inKey) return inKey;
  const cellName = P.spell(P.MAJ.find((m) => pcOf(m[0], ALTS[m.slice(1)] || 0) === pc), sig);
  const cell = { letter: cellName[0], alt: ALTS[cellName.slice(1)] || 0 };
  const others = [-1, 1].map((d) => {
    const li = (LET.indexOf(cell.letter) + d + 7) % 7; let alt = pc - NAT[li];
    if (alt > 6) alt -= 12; if (alt < -6) alt += 12;
    return { letter: LET[li], alt };
  }).filter((r) => Math.abs(r.alt) <= 1);
  const cost = (r) => { const s = spellOn(r, tones); return s ? shown(s, sig) : Infinity; };
  return [cell, ...others].reduce((best, r) => (cost(r) < cost(best) ? r : best));
}
// the fallback (D-040): the chord's own key, the major key on its root, or the minor key on its root for a minor
// or diminished chord; spelled from whichever spelling of the root keeps that key within six sharps or flats
function ownKey(root, third, tones) {
  const keyOf = (r) => {
    if (third !== 'Min' && third !== 'Dim') return MAJ_SIG[r.letter + ALT_STR[r.alt]];
    const li = (LET.indexOf(r.letter) + 2) % 7; let a = (NAT[LET.indexOf(r.letter)] + r.alt + 3 - NAT[li] + 24) % 12; if (a > 6) a -= 12;
    return MAJ_SIG[LET[li] + (ALT_STR[a] ?? 'x')];
  };
  const pc = pcOf(root.letter, root.alt);
  for (const r of [root, ...[-1, 1].map((d) => { const li = (LET.indexOf(root.letter) + d + 7) % 7; let alt = pc - NAT[li]; if (alt > 6) alt -= 12; if (alt < -6) alt += 12; return { letter: LET[li], alt }; })]) {
    const sig = keyOf(r), sp = Math.abs(r.alt) <= 1 ? spellOn(r, tones) : null;
    if (sig !== undefined && Math.abs(sig) <= 6 && sp) return { sig, root: r, spelled: sp };
  }
  return null;
}
// voicings: the bass the root, third, fifth or seventh; the rest close above it (within the octave, extensions
// above that) or stacked in thirds from it
function voicings(sp) {
  const out = [];
  const tones = sp.map((n, i) => ({ ...n, i }));
  tones.forEach((bass, bi) => {
    if (![0, 2, 4, 6].includes(bass.steps)) return;
    const rest = tones.filter((_, i) => i !== bi);
    for (const close of [true, false]) out.push({ close, bass, rest, inv: [0, 2, 4, 6].indexOf(bass.steps) });
  });
  return out;
}
const nameOf = (o) => `${o.letter}${ALT_STR[o.alt]}${Math.floor(o.dia / 7)}`;
// each placed note: its tone's index in the chord, letter, alteration, diatonic number and pitch in semitones
function place(v, bassDia) {
  const out = [{ ...v.bass, dia: bassDia }];
  if (v.close) {
    for (const n of v.rest) {
      let d = bassDia + ((n.steps - v.bass.steps) % 7 + 7) % 7;
      if (d === bassDia) d += 7;
      if (n.steps >= 8) while (d < bassDia + 7) d += 7;
      out.push({ ...n, dia: d });
    }
  } else {
    let prev = bassDia;
    const rel = (n) => ((n.steps - v.bass.steps) % 14 + 14) % 14;
    for (const n of [...v.rest].sort((a, b) => rel(a) - rel(b))) {
      let d = prev + 1; while (LET[d % 7] !== n.letter) d++;
      out.push({ ...n, dia: d }); prev = d;
    }
  }
  if (new Set(out.map((o) => o.dia)).size !== out.length) return null;
  return out.map((o) => ({ ...o, pitch: 12 * Math.floor(o.dia / 7) + NAT[o.dia % 7] + o.alt }));
}
// the same notes, sounding the same, spelled as another spelling of the chord spells them
function respell(placed, spelled) {
  return placed.map((o) => {
    const n = spelled[o.i], oct = Math.round((o.pitch - NAT[LET.indexOf(n.letter)] - n.alt) / 12);
    return `${n.letter}${ALT_STR[n.alt]}${oct}`;
  });
}

// ---- The study ----
const SIGS = [0, 1, 2, 3, 4, 5, 6, -1, -2, -3, -4, -5];
const LOW = 2 * 7 + 4, HIGH = 5 * 7 + 4;                     // the room: G2 to G5, the bass staff's bottom line to just above the treble staff
const KEY_SETS = (() => {
  const out = [];
  for (const types of [['Maj'], ['Min'], ['Sus'], ['Dim'], ['Min', 'Sus'], ['Maj', 'Sus']]) for (let mask = 0; mask < 16; mask++) {
    const colours = ['6', '7', 'M7', '9'].filter((_, i) => mask & (1 << i));
    if (colours.includes('7') && colours.includes('M7')) continue;   // one seventh at a time
    out.push([...types, ...colours]);
  }
  return out;
})();
function study() {
  const roomOf = (lay) => P.middleBox(0, 0, lay).w - 1.4;
  const needOf = (notes, sig, lay) => P.middleLayout({ key: 'C', mode: 'major', middle: { kind: 'staff', notes, sig, numeral: 'ii', ext: '11' } }, P.middleBox(0, 0, lay), lay).need;
  const room = roomOf(L), roomLit = roomOf(LL);
  let cases = 0, over = [], overLit = 0, worst = null, fallbackWorst = 0, fallbackOver = 0;
  for (const sig of SIGS) for (let pc = 0; pc < 12; pc++) for (const keys of KEY_SETS) {
    const ch = chordOf(keys), root = rootFor(pc, sig, ch.tones), sp = spellOn(root, ch.tones);
    for (const v of voicings(sp)) for (let b = LOW; b <= HIGH; b++) {
      if (LET[b % 7] !== v.bass.letter) continue;
      const placed = place(v, b);
      if (!placed || placed.some((o) => o.dia < LOW || o.dia > HIGH)) continue;
      const notes = placed.map(nameOf);
      cases++;
      const need = needOf(notes, sig, L);
      if (needOf(notes, sig, LL) > roomLit + 1e-9) overLit++;
      if (need <= room + 1e-9) continue;
      const c = { sig, keys, root, name: `${root.letter}${ALT_STR[root.alt]}${ch.name}`, notes, need, close: v.close };
      over.push(c);
      if (!worst || need > worst.need + 1e-9) worst = c;
      // the fallback: the same voicing, spelled for and written under the chord's own key's signature
      const own = ownKey(root, ch.third, ch.tones);
      if (!own) throw new Error(`no own key within six sharps or flats for ${c.name}`);
      c.own = own; c.ownNotes = respell(placed, own.spelled);
      const need2 = needOf(c.ownNotes, own.sig, L);
      fallbackWorst = Math.max(fallbackWorst, need2);
      if (need2 > room + 1e-9) fallbackOver++;
    }
  }
  return { cases, room, roomLit, over: over.length, overLit, worst, fallbackWorst, fallbackOver, overSigs: [...new Set(over.map((c) => c.sig))].sort() };
}

if (require.main === module) (async () => {
  const S = study(), F = D40.fit;
  const close = (a, b, tol = 0.006) => Math.abs(a - b) <= tol;
  const mismatch = [
    ['cases', S.cases, F.cases], ['room', +S.room.toFixed(2), F.room], ['over', S.over, F.over], ['worst_need', +S.worst.need.toFixed(2), F.worst_need],
    ['fallback_worst_need', +S.fallbackWorst.toFixed(2), F.fallback_worst_need], ['fallback_over', S.fallbackOver, 0], ['literal_room', +S.roomLit.toFixed(2), F.literal_room], ['literal_over', S.overLit, F.literal_over],
  ].filter(([, got, want]) => !close(got, want));
  if (mismatch.length) throw new Error('D-040 fit does not match the study: ' + mismatch.map(([k, got, want]) => `${k} is ${got}, the spec says ${want}`).join('; '));
  if (S.worst.name !== F.worst_chord) throw new Error(`the worst chord is ${S.worst.name} (${S.worst.notes.join(' ')}), the spec says ${F.worst_chord}`);
  // every example D-039 gives must be what its rules make
  for (const ex of D39.examples) {
    const ch = chordOf(ex.keys), root = { letter: ex.root[0], alt: ALTS[ex.root.slice(1)] || 0 };
    const sp = spellOn(root, ch.tones).sort((a, b) => a.steps - b.steps).map((n) => n.letter + ALT_STR[n.alt]).join(' ');
    if (ex.root + ch.name !== ex.name || sp !== ex.spelled) throw new Error(`D-039's example ${ex.keys.join('+')} on ${ex.root}: the rules make ${ex.root + ch.name} (${sp}), the spec says ${ex.name} (${ex.spelled})`);
  }

  const W = 300, M = 16;
  const browser = await chromium.launch();
  const fitWrap = (s, width, x) => wrap(s, Math.min(width, Math.floor((W - M - x) / 2.45)));
  const text = (x, yy, s, cls = 'lab', anchor = 'start', maxw) => `<text x="${f(x)}" y="${f(yy)}" text-anchor="${anchor}" class="${cls}"${maxw ? ` data-maxw="${f(maxw)}"` : ''}>${esc(s)}</text>`;
  const para = (s, x, yy, width, cls = 'lab', lh = 5.6) => { let out = ''; const lines = fitWrap(s, width, x); lines.forEach((line, i) => { out += text(x, yy + i * lh, line, cls, 'start', W - M - x); }); return { svg: out, h: lines.length * lh }; };
  const pic = (x, y, k, scene, lay = L) => `<g transform="translate(${f(x + P.PANEL[0] * k / 2)} ${f(y + P.PANEL[1] * k / 2)}) scale(${k})">${P.picture(0, 0, scene, lay)}</g>`;
  const subtitle = `Proposed, not yet the owner's: ${D39.id} (${D39.title.toLowerCase()}) and ${D40.id} (${D40.title.toLowerCase()}). The screen is the owner's (D-030, D-032); its layout is ${tag(D33)}.`;
  let body = '', glow = '', y = 19.5 + fitWrap(subtitle, 120, M).length * 5.4 + 6;

  // 1. Am11 from one finger
  body += text(M, y, `Am11 from one finger and four latched keys (${tag(D39)})`, 'sub');
  y += 8;
  const K3 = 1.25, ex = D39.drawn;
  const probe = openArea(SPEC, (x) => x, (yy) => yy, 1, 'roller', T, TRACK.chords.colour).bounds;
  const ox = M, oy = y + 2, X = (x) => ox + (x - probe.x0) * K3, Y = (yy) => oy + (probe.y1 - yy) * K3;
  const oa = openArea(SPEC, X, Y, K3, 'roller', T, TRACK.chords.colour, { lit: ex.keys });
  body += oa.svg; glow += oa.glow;
  const areaH = (probe.y1 - probe.y0) * K3, areaW = (probe.x1 - probe.x0) * K3;
  body += text(ox, oy + areaH + 6, `Latched: ${ex.keys.join(', ')} (lit white). The left hand plays ${ex.played} on the front row.`, 'labw');
  const K1 = 2, px1 = W - M - P.PANEL[0] * K1;
  const sceneA = { key: ex.key, mode: 'major', sounding: ex.sounding, middle: { kind: 'staff', name: ex.name, numeral: ex.numeral, ext: ex.ext, notes: ex.notes } };
  body += pic(px1, y, K1, sceneA);
  y = Math.max(oy + areaH + 10, y + P.PANEL[1] * K1 + 4);
  for (const s of [D39.what, `On the screen: ${D39.screen}`]) { const p = para(s, M, y, 118, 'lab'); body += p.svg; y += p.h + 1.5; }
  // the combinations, as a table: keys, the chord on A, its notes
  y += 3;
  body += text(M, y, 'Keys', 'labh') + text(M + 52, y, 'On A', 'labh') + text(M + 82, y, 'Notes', 'labh');
  y += 5.6;
  for (const e of D39.examples) {
    body += text(M, y, e.keys.join(' + '), 'labw') + text(M + 52, y, e.name, 'labw') + text(M + 82, y, `${e.spelled}${e.note ? `: ${e.note}` : ''}`, 'lab', 'start', W - M - (M + 82));
    y += 5.6;
  }
  y += 8;

  // 2. played a note at a time
  body += text(M, y, `Played a note at a time: the staff writes each note as it lands, the name follows (${tag(D40)})`, 'sub');
  y += 4;
  const gp = para(D40.what, M, y + 4, 118, 'lab');
  body += gp.svg; y += 4 + gp.h + 4;
  const K2 = 1.6, cw2 = P.PANEL[0] * K2, ch2 = P.PANEL[1] * K2, gap2 = (W - 2 * M - 3 * cw2) / 2;
  D40.example.forEach((e, i) => {
    const c = i % 3, x = M + c * (cw2 + gap2);
    if (c === 0 && i) y += ch2 + 18;
    const scene = { key: e.key, mode: 'major', sounding: e.sounding || null, middle: { kind: 'staff', name: e.name, numeral: e.numeral, figure: e.figure, ext: e.ext, notes: e.notes } };
    body += pic(x, y, K2, scene);
    body += text(x, y + ch2 + 5, `${i + 1}. ${e.what}`, 'labw', 'start', cw2);
  });
  y += ch2 + 14;
  for (const s of [`Naming: ${D40.naming}`, `Spelling: ${D40.spelling}`, `Engraving: ${D40.engraving}`, `Numerals: ${D40.numerals}`, `Long names: ${D40.name_fit}`]) { const p = para(s, M, y, 118, 'lab'); body += p.svg; y += p.h + 1.5; }
  y += 8;

  // 3. what fits
  body += text(M, y, `What fits on the staff, measured (${tag(D40)})`, 'sub');
  y += 4;
  const fp = para(`${D40.fit.summary}`, M, y + 4, 118, 'lab');
  body += fp.svg; y += 4 + fp.h + 6;
  const K4 = 2, w4 = P.PANEL[0] * K4, h4 = P.PANEL[1] * K4, xa = M, xb = W - M - w4;
  const keyOf = (sig) => Object.keys(MAJ_SIG).find((k) => MAJ_SIG[k] === sig);
  // a panel: two lines of label over the picture at twice size
  const panel = (x, yy, [l1, l2], scene, lay = L) => text(x, yy + 4, l1, 'labw', 'start', w4) + text(x, yy + 9.6, l2, 'lab', 'start', w4) + pic(x, yy + 12.6, K4, scene, lay);
  // a: the owner's Am11 played close in F♯ major, at D-033's size, drawn where it would stand, its overrun in red
  const cf = D40.close_far, sceneA2 = { key: cf.key, mode: 'major', sounding: null, middle: { kind: 'staff', name: cf.name, notes: cf.notes, allow_over: true } };
  const layA = P.middleLayout(sceneA2, P.middleBox(0, 0, L), L);
  if (layA.over < 0.01) throw new Error(`${cf.name} close in ${cf.key} major was meant to show the fallback, but it fits`);
  body += panel(xa, y, [`${cf.name} played close in ${cf.key} major`, `needs ${f(layA.need)} mm of ${f(layA.width)}: the red runs past`], sceneA2);
  const cxA = xa + w4 / 2, cyA = y + 12.6 + h4 / 2, endX = cxA + (layA.x + layA.width) * K4;
  const runX = cxA + (layA.nx + Math.max(layA.eng.treble.right, layA.eng.bass.right) * layA.sp) * K4;
  body += `<rect x="${f(endX)}" y="${f(cyA + (layA.tm - 2.4 * layA.sp) * K4)}" width="${f(runX - endX)}" height="${f((layA.bm - layA.tm + 4.8 * layA.sp) * K4)}" fill="${T.rec}" opacity="0.4"/>`;
  // b: the fallback, under the chord's own key's signature
  const [ownTonic, ownMode] = cf.own_key.split(' '), ownSig = P.signature(ownMode === 'minor' ? ownTonic + 'm' : ownTonic, ownMode);
  const sceneB2 = { key: cf.key, mode: 'major', sounding: null, middle: { kind: 'staff', name: cf.name, notes: cf.notes, sig: ownSig } };
  body += panel(xb, y, ['The fallback: the same notes', `under ${cf.own_key}'s signature: ${f(P.middleLayout(sceneB2, P.middleBox(0, 0, L), L).need)} mm`], sceneB2);
  y += 12.6 + h4 + 9;
  // c: Am11 stacked in thirds in D♭ major fits; d: the study's worst case, in the literal alternative's middle
  const sf = D40.stacked_far, sceneC2 = { key: sf.key, mode: 'major', sounding: null, middle: { kind: 'staff', name: sf.name, notes: sf.notes } };
  body += panel(xa, y, [`${sf.name} stacked in thirds in ${sf.key} major`, `five naturals: ${f(P.middleLayout(sceneC2, P.middleBox(0, 0, L), L).need)} mm, it fits`], sceneC2);
  const wc = S.worst, sceneD2 = { key: keyOf(wc.sig), mode: 'major', sounding: null, middle: { kind: 'staff', name: wc.name, notes: wc.notes } };
  body += panel(xb, y, [`The worst case, ${wc.name} in ${keyOf(wc.sig)} major`, `in the literal alternative's middle: it fits`], sceneD2, LL);
  y += 12.6 + h4 + 9;
  for (const s of [`The fallback: ${D40.fallback}`, `Open: ${D40.open}`]) { const p = para(s, M, y, 118, 'lab'); body += p.svg; y += p.h + 1.5; }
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
    .labh { font-size: 4.7px; fill: ${T.ink}; font-weight: 700; }
    ${P.PICTURE_CSS}
  </style>
  <rect width="100%" height="100%" fill="${T.bg}"/>
  <text x="${W / 2}" y="12" text-anchor="middle" class="head">Rich chords on the screen: Am11</text>
  ${para(subtitle, M, 19.5, 120, 'lab', 5.4).svg}
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision}. The study: ${S.cases} cases, laid out by drawings/picture.js.</text>
  </svg>`;
  const out = path.join(__dirname, 'chords');
  fs.writeFileSync(out + '.svg', svg);
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:${T.bg}">${svg}</body></html>`);
  await page.waitForTimeout(400);
  const overText = await P.checkFit(page);
  if (overText.length) throw new Error('text overflows its room: ' + overText.join('; '));
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png', W * 4, 'x', Math.ceil(H_total * 4), `study: ${S.cases} cases, ${S.over} over at D-033 (${S.overSigs.join(', ')}), worst ${S.worst.name} ${S.worst.notes.join(' ')} ${f(S.worst.need)} mm; fallback worst ${f(S.fallbackWorst)}; literal over ${S.overLit}`);
})();

module.exports = { chordOf, spellOn, study, ownKey };
