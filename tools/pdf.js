// Prints the page tools/render.py makes as spec/spec.pdf. Run by tools/build.sh, after the drawings: node tools/pdf.js PAGE.html
// The drawings are tall, for a phone. On paper each is cut between its panels, never through one: only where a band of rows is one plain
// colour, the wider the better. A very tall one stands in two columns.
const { chromium } = require('playwright');
const path = require('path');
const PAPER = { wide: 184, tall: 262, gap: 4 };                           // millimetres: a page's text, the tallest slice, between two columns

function cut({ wide, tall, gap }) {                                       // runs in the page
  for (const img of [...document.images]) {
    const w = img.naturalWidth, h = img.naturalHeight, most = +img.dataset.tall, panels = +img.dataset.panels, columns = h / w > 2.8 ? 2 : 1, mm = (columns === 2 ? (wide - gap) / 2 : wide) / w;
    let parts = [[0, h]];
    if (panels || (!most && h * mm > tall)) {
      const c = Object.assign(document.createElement('canvas'), { width: w, height: h }), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0);
      const plain = (y) => { const d = g.getImageData(0, y, w, 1).data; for (let k = 0; k < 3; k++) { let lo = 255, hi = 0; for (let i = k; i < d.length; i += 4) { if (d[i] < lo) lo = d[i]; if (d[i] > hi) hi = d[i]; } if (hi - lo > 8) return false; } return true; };
      const bands = []; for (let y = 0, from = -1; y <= h; y++) { const is = y < h && plain(y); if (is && from < 0) from = y; if (!is && from >= 0) { bands.push([from, y]); from = -1; } }
      const pick = (ok, best) => { for (const least of [0.07, 0.039, 0.03]) { const found = bands.filter(([a, b]) => b - a >= least * w && ok(a, b)); if (found.length) return found.sort(best)[0]; } throw new Error(`no place to cut ${img.src}`); };
      parts = []; let top = 0;
      while ((h - top) * mm > tall || (columns === 2 && !parts.length)) {
        const [a, b] = columns === 2 ? pick((a, b) => a * mm <= tall && (h - b) * mm <= tall, (p, q) => Math.abs(p[0] + p[1] - h) - Math.abs(q[0] + q[1] - h)) : pick((a) => a - top > 0.4 * tall / mm && (a - top) * mm <= tall, (p, q) => q[0] - p[0]);
        const edge = Math.min((b - a) / 2, 0.028 * w); parts.push([top, a + edge]); top = b - edge;
      }
      parts.push([top, h]); if (panels) parts = parts.slice(0, panels);
    }
    const slice = ([a, b], width) => { const d = document.createElement('div'), i = img.cloneNode(); d.className = 'slice'; d.style.cssText = `width:${width}mm;height:${(b - a) * width / w}mm`; i.style.top = `${-a * width / w}mm`; d.append(i); return d; };
    const row = (slices) => { const d = document.createElement('div'); d.className = 'picture'; d.append(...slices); return d; };
    if (columns === 2) img.replaceWith(row(parts.map((p) => slice(p, (wide - gap) / 2))));
    else img.replaceWith(...parts.map((p) => row([slice(p, most ? Math.min(wide, most * w / (p[1] - p[0])) : wide)])));
  }
}
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await b.newPage();
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  const missing = await p.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).map((i) => i.src)); if (missing.length) throw new Error(`pictures not found: ${missing}`);
  await p.evaluate(cut, PAPER);
  const foot = '<div style="font:7pt Inter,sans-serif;color:#6b6257;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span class="title"></span><span class="pageNumber"></span></div>';
  await p.pdf({ path: path.join(__dirname, '..', 'spec', 'spec.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: foot });
  console.log('printed spec/spec.pdf'); await b.close();
})();
