// What every drawing shares: the page's look, the marks laid over the instrument, and taking the picture.
const { chromium } = require('playwright');
const path = require('path');
const dv = require('./device.js');
const { decision } = require('../../tools/spec.js');
const { SPEC, COL, f } = dv;
const tag = (p, n) => `<g><circle cx="${f(p[0])}" cy="${f(p[1])}" r="4.7" fill="#f6f0e6"/><text x="${f(p[0])}" y="${f(p[1] + 2.05)}" text-anchor="middle" font-size="5.8" font-weight="800" style="font-family:Inter;fill:#0b0b0d">${n}</text></g>`;
// a small word in a pill: what the hand does there
const pill = (x, y, word, size = 5) => { const w = word.length * size * 0.56 + size * 1.1, h = size * 1.62; return `<g><rect x="${f(x - w / 2)}" y="${f(y - h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="#f6f0e6"/><text x="${f(x)}" y="${f(y + size * 0.35)}" text-anchor="middle" font-size="${size}" font-weight="700" style="font-family:Inter;fill:#0b0b0d">${word}</text></g>`; };
// an arrow round a knob or the wheel, from angle a to b (degrees, clockwise from the top), a head at each end asked for
function turn(cx, cy, r, a, b, both = true, w = 1.1, head = 2.6) {
  const P = (rr, t) => [cx + rr * Math.sin(t * Math.PI / 180), cy - rr * Math.cos(t * Math.PI / 180)], g = head / r * 57.3 * 0.85;
  const [x0, y0] = P(r, both ? a + g : a), [x1, y1] = P(r, b - g), tip = (t, dir) => { const e = P(r, t), i = P(r - head * 0.72, t - dir * g * 1.25), o = P(r + head * 0.72, t - dir * g * 1.25); return `<path d="M${e.map(f)}L${i.map(f)}L${o.map(f)}Z" fill="#f6f0e6"/>`; };
  return `<g><path d="M${f(x0)} ${f(y0)}A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${f(x1)} ${f(y1)}" fill="none" stroke="#f6f0e6" stroke-width="${w}"/>${tip(b, 1)}${both ? tip(a, -1) : ''}</g>`;
}
// The keys' lights, by the spec's rule: a key pressed is white, the chord's notes are bright, the key's other notes dim, the rest dark.
const IN = { G: new Set([7, 9, 11, 0, 2, 4, 6]), C: new Set([0, 2, 4, 5, 7, 9, 11]) };
const light = (press, chord, { zones = () => COL.chords, key = 'G' } = {}) => (row, oct, pc) => {
  const id = `${row}${oct}_${pc}`, col = zones(row, oct, pc);
  if (press.includes(id)) return { col: COL.now, op: 1, glow: 0.8 };
  if (chord.includes(id)) return { col, op: 1, glow: 0.95 };
  return IN[key].has(pc) ? { col, op: 0.26 } : null;
};
const BASE_CSS = `${dv.CSS}
  * { box-sizing: border-box; } body { margin: 0; width: 1000px; background: #0b0b0d; color: #f3ede2; font-family: Inter, sans-serif; }
  h1 { font: 700 58px/1.08 'Inter Display', Inter, sans-serif; letter-spacing: -1.1px; margin: 0; padding: 56px 48px 6px; } h1 span { color: ${COL.chords}; }
  h2 { font: 700 46px/1.12 'Inter Display', Inter, sans-serif; letter-spacing: -0.7px; margin: 0; padding: 66px 48px 26px; }
  h3 { font: 700 38px/1.1 'Inter Display', Inter, sans-serif; letter-spacing: -0.4px; margin: 0; } p { margin: 0; color: #cfc9bd; } svg { display: block; }`;
// Who has said yes to what a picture shows, read from the decisions themselves, so it can never be out of date.
function standing(...ids) {
  const by = (st) => ids.filter((id) => decision(SPEC, id).status === st), say = (list) => list.map((id) => `<span style="white-space:nowrap">${id}</span>`).join(', ');
  return [['owner', "The owner's"], ['decided', 'Decided'], ['proposed', "Proposed, waiting for the owner's yes"]].filter(([st]) => by(st).length).map(([st, word]) => `${word}: ${say(by(st))}.`).join(' ');
}
async function shoot(name, body, css = '') {
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>${BASE_CSS}${css}</style></head><body><svg width="0" height="0" style="position:absolute"><defs>${dv.DEFS}</defs></svg>${body}</body></html>`;
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1000, height: 200 }, deviceScaleFactor: 2 });
  await p.setContent(html); await p.waitForTimeout(300);
  const over = await dv.checkFit(p); if (over.length) { console.error(`${name}: text that does not fit`, over); process.exitCode = 1; }
  await p.screenshot({ path: path.join(process.env.OUT || path.join(__dirname, '..'), `${name}.png`), fullPage: true }); console.log('drawn', `${name}.png`, await p.evaluate(() => document.body.scrollHeight)); await b.close();
}
module.exports = { tag, pill, turn, light, shoot, standing };
