const { execFileSync } = require('child_process');
// Draws the hands that hands.py works out. look: { col, fill (opacity), line (width) }
function hands(poses, look = {}) {
  const out = JSON.parse(execFileSync(process.env.PYTHON || 'python3', [__dirname + '/hands.py'], { input: JSON.stringify(poses), maxBuffer: 1e8 }));
  const col = look.col || '#f6f0e6', res = {};
  for (const [n, h] of Object.entries(out)) {
    const id = n + Math.random().toString(36).slice(2, 7), [a, b] = h.fade;
    res[n] = { reach: h.reach, at: h.at, svg: `<defs><linearGradient id="${id}g" gradientUnits="userSpaceOnUse" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="${id}m" maskUnits="userSpaceOnUse" x="-400" y="-400" width="1200" height="1200"><rect x="-400" y="-400" width="1200" height="1200" fill="url(#${id}g)"/></mask></defs>`
      + `<g mask="url(#${id}m)"><path d="${h.fill}" fill="${col}" opacity="${look.fill ?? 0.15}"/>`
      + `<g fill="none" stroke="#0b0b0d" stroke-linecap="round" stroke-linejoin="round" stroke-width="${(look.line || 0.8) + 1.1}" opacity="0.45">${h.lines.map((l) => `<path d="${l}"/>`).join('')}</g>`
      + `<g fill="none" stroke="${col}" stroke-linecap="round" stroke-linejoin="round"><g stroke-width="${look.line || 0.8}" opacity="0.95">${h.lines.map((l) => `<path d="${l}"/>`).join('')}</g><g stroke-width="0.4" opacity="0.5">${h.marks.map((l) => `<path d="${l}"/>`).join('')}</g><g stroke-width="0.4" opacity="0.8">${h.nails.map((l) => `<path d="${l}" fill="${col}" fill-opacity="0.14"/>`).join('')}</g></g></g>` };
  }
  return res;
}
module.exports = { hands };
