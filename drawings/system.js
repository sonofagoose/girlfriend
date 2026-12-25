// Every chip on every board, and what passes between them, from [[electronics.blocks]] and [[electronics.links]] in the spec.
const { SPEC, f } = require('./lib/device.js'); const { shoot } = require('./lib/page.js');
const E = SPEC.electronics, INK = '#1a1a1e', PAPER = '#fbfaf6';
const SORT = { hands: ['#2166c4', 'What is played, and what is lit'], sound: ['#1f8a4c', 'Sound'], data: ['#6b6b76', 'Data'], power: ['#cc4a12', 'Power'] };
// Where each block stands: column and row. The columns are left, middle, right.
const AT = { back_keys: [0, 0], second: [1, 0], hood: [2, 0], front_keys: [0, 1], screen: [2, 1], memory: [0, 2], main: [1, 2], converter: [2, 2], storage: [0, 3], power: [1, 3], sockets: [2, 3], ports: [0, 4], battery: [2, 4] };
const W = 250, G = 62, X0 = 63, HB = 142, ROW = [46, 256, 478, 670, 876], x = (c) => X0 + c * (W + G), y = (r) => ROW[r], mid = (c) => x(c) + W / 2;
const have = E.blocks.map((b) => b.id), lost = have.filter((id) => !AT[id]).concat(Object.keys(AT).filter((id) => !have.includes(id)));
if (lost.length) throw new Error(`blocks with no place, or places with no block: ${lost}`);
const text = (px, py, s, o = {}) => `<text x="${f(px)}" y="${f(py)}" font-size="${o.size || 19}" font-weight="${o.weight || 500}" fill="${o.fill || INK}" text-anchor="${o.at || 'start'}"${o.max ? ` data-maxw="${o.max}"` : ''} style="font-family:Inter">${s}</text>`;
function lines(s, n) { const out = ['']; for (const w of s.split(' ')) { const l = out[out.length - 1]; if (l && (l + ' ' + w).length > n) out.push(w); else out[out.length - 1] = l ? `${l} ${w}` : w; } return out; }
const pad = 14, box = (c0, r0, c1, r1) => [x(c0) - pad, y(r0) - 40, x(c1) + W + pad, y(r1) + HB + pad];
const rect = ([a, b, c, d]) => `M${a} ${b}H${c}V${d}H${a}Z`;
// a board's outline goes round its blocks; the main board has a corner cut out of it, where the battery sits
const inner = box(0, 2, 2, 3), low = y(4) + HB + pad;
const BOARDS = {
  'Back key board': [rect(box(0, 0, 1, 0)), x(0), y(0)], 'Light board': [rect(box(2, 0, 2, 1)), x(2), y(0)], 'Front key board': [rect(box(0, 1, 0, 1)), x(0), y(1)],
  'Main board': [`M${inner[0]} ${inner[1]}H${inner[2]}V${inner[3]}H${x(0) + W + pad}V${low}H${inner[0]}Z`, x(0), y(2)], 'Under the back row': [rect(box(2, 4, 2, 4)), x(2), y(4)] };
let s = '';
for (const b of new Set(E.blocks.map((b) => b.board))) {
  if (!BOARDS[b]) throw new Error(`no outline for ${b}`);
  const real = E.boards.find((q) => q.name === b), [d, tx, ty] = BOARDS[b];
  s += `<path d="${d}" fill="${real ? '#ecebe5' : 'none'}" stroke="${real ? '#b9b7ae' : '#b9b7ae'}" stroke-width="1.5"${real ? '' : ' stroke-dasharray="6 5"'} stroke-linejoin="round"/>` + text(tx, ty - 15, b, { size: 18, weight: 700, fill: '#5b5b63' });
}
// The links' ways across the paper. A number sits on each; the list below says what it carries.
const R = (id) => x(AT[id][0]) + W, L = (id) => x(AT[id][0]), T = (id) => y(AT[id][1]), B = (id) => T(id) + HB, M = (id, q = 0.5) => T(id) + HB * q, C = (id, d = 0) => mid(AT[id][0]) + d;
const WAY = {
  'second main': [[C('second'), B('second')], [C('main'), T('main')]], 'main screen': [[C('main', 70), T('main')], [C('main', 70), M('screen')], [L('screen'), M('screen')]],
  'main converter': [[R('main'), M('main')], [L('converter'), M('main')]], 'converter sockets': [[C('converter'), B('converter')], [C('converter'), T('sockets')]],
  'main power': [[C('main'), B('main')], [C('power'), T('power')]], 'power sockets': [[R('power'), M('power')], [L('sockets'), M('power')]], 'main memory': [[L('main'), M('main', 0.28)], [R('memory'), M('main', 0.28)]],
  'main storage': [[L('main'), M('main', 0.6)], [R('storage') + 21, M('main', 0.6)], [R('storage') + 21, M('storage', 0.4)], [R('storage'), M('storage', 0.4)]],
  'main ports': [[L('main'), M('main', 0.86)], [R('ports') + 42, M('main', 0.86)], [R('ports') + 42, M('ports', 0.3)], [R('ports'), M('ports', 0.3)]],
  'ports power': [[R('ports'), M('ports', 0.7)], [C('power', -60), M('ports', 0.7)], [C('power', -60), B('power')]], 'battery power': [[L('battery'), M('battery')], [C('power', 60), M('battery')], [C('power', 60), B('power')]],
  'back_keys second': [[R('back_keys'), M('second')], [L('second'), M('second')]], 'front_keys second': [[R('front_keys'), M('front_keys')], [C('second', -70), M('front_keys')], [C('second', -70), B('second')]], 'hood second': [[L('hood'), M('second')], [R('second'), M('second')]] };
let discs = '';
E.links.forEach((l, i) => {
  const way = WAY[`${l.from} ${l.to}`], sort = SORT[l.sort]; if (!way || !sort) throw new Error(`no way drawn for ${l.from} to ${l.to}`);
  s += `<path d="M${way.map((p) => p.map(f).join(' ')).join('L')}" fill="none" stroke="${sort[0]}" stroke-width="${l.sort === 'power' ? 4.5 : 3}" stroke-linejoin="round"/>`;
  let best = 0, at = way[0];                                        // the number sits in the middle of the longest stretch
  for (let k = 0; k + 1 < way.length; k++) { const [a, b] = [way[k], way[k + 1]], len = Math.hypot(b[0] - a[0], b[1] - a[1]); if (len > best) { best = len; at = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; } }
  discs += `<circle cx="${f(at[0])}" cy="${f(at[1])}" r="14.5" fill="${sort[0]}" stroke="${PAPER}" stroke-width="2.5"/>` + text(at[0], at[1] + 6, i + 1, { size: 17, weight: 800, fill: '#ffffff', at: 'middle' });
});
const unused = Object.keys(WAY).filter((k) => !E.links.some((l) => `${l.from} ${l.to}` === k)); if (unused.length) throw new Error(`ways with no link: ${unused}`);
for (const b of E.blocks) {
  const [c, r] = AT[b.id], bx = x(c), by = y(r), big = b.id === 'main' || b.id === 'second'; let ty = by + 31;
  s += `<rect x="${bx}" y="${by}" width="${W}" height="${HB}" rx="8" fill="${big ? INK : '#ffffff'}" stroke="${INK}" stroke-width="1.6"/>`;
  lines(b.name, 21).forEach((l, i) => { if (i) ty += 24; s += text(bx + 15, ty, l, { size: 21, weight: 700, max: W - 26, fill: big ? '#ffffff' : INK }); });
  for (const l of lines(b.chip, 25)) { ty += 24; s += text(bx + 15, ty, l.replace(/ x /g, ' × '), { size: 18, weight: 600, max: W - 26, fill: big ? '#f0c98a' : '#8a4312' }); }
  for (const l of lines(b.does, 27)) { ty += 23; s += text(bx + 15, ty, l, { size: 17, max: W - 26, fill: big ? '#d8d6cf' : '#4b4b53' }); }
  if (ty > by + HB - 6) throw new Error(`${b.id}: too much text for its box`);
}
const name = (id) => E.blocks.find((b) => b.id === id).name, small = (id) => name(id).replace(/^[A-Z](?=[a-z])/, (c) => c.toLowerCase());
shoot('system', `<h1>What is inside</h1><p class="u">Two processors on four boards.</p>
  <svg viewBox="0 0 1000 ${low + 14}" width="1000" height="${low + 14}">${s}${discs}</svg>
  <div class="key">${Object.values(SORT).map(([c, w]) => `<span><i style="background:${c}"></i>${w}</span>`).join('')}</div>
  <table>${E.links.map((l, i) => `<tr><td><b style="background:${SORT[l.sort][0]}">${i + 1}</b></td><td>${name(l.from)} to ${small(l.to)}</td><td>${l.kind}</td><td>${l.carries}</td></tr>`).join('')}</table>
  <p class="foot">Drawn from the spec. Every part's number, shop and price is in spec/parts.csv.</p>`, `
  body { background: ${PAPER}; color: ${INK}; } .u { font-size: 28px; color: #5b5b63; padding: 4px 48px 24px; } .key { display: flex; gap: 30px; padding: 18px 49px 8px; font-size: 21px; } .key span { display: flex; align-items: center; gap: 9px; } .key i { width: 26px; height: 6px; border-radius: 3px; }
  table { border-collapse: collapse; margin: 14px 49px 0; width: 902px; font-size: 21px; line-height: 1.3; } td { padding: 9px 14px 9px 0; border-bottom: 1px solid #d8d6cd; vertical-align: top; } td b { display: inline-block; width: 30px; height: 30px; border-radius: 50%; color: #fff; font: 800 17px/30px Inter; text-align: center; } td:nth-child(3) { white-space: nowrap; color: #4b4b53; } td:nth-child(4) { color: #4b4b53; }
  .foot { font-size: 22px; color: #5b5b63; padding: 26px 48px 44px; }`);
