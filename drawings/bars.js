// Renders drawings/bar-options.png from spec/instrument.toml: the options of the open decision about the
// hood's bar lights, side by side at the same scale, with each option's case as the spec states it.
// Usage: DSF=2 node drawings/bars.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec, decision, wrap } = require('../tools/spec.js');
const { barLights } = require('./hood.js');
const SPEC = loadSpec();

const f = (n) => (Math.round(n * 100) / 100).toString();
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const BI = SPEC.hood.bar_indicator, D = decision(SPEC, BI.decision);

(async () => {
  const W = 300, BW = SPEC.body.width, CHEEK = SPEC.body.cheek, ox = (W - BW) / 2;
  const x0 = CHEEK + 1.5, x1 = BW - CHEEK - 1.5;
  let y = 30, body = '', glow = '';
  for (const o of D.options) {
    const mark = [o.id === BI.current ? (D.status === 'owner' ? 'chosen by the owner' : 'shown in the drawings now') : '', o.id === D.recommendation ? `${D.recommendation_by}'s pick` : ''].filter(Boolean).join(', ');
    body += `<text x="${f(ox)}" y="${f(y)}" class="sub">${esc(o.id)}${mark ? ` <tspan class="dimc">(${esc(mark)})</tspan>` : ''}</text>`;
    body += `<rect x="${f(ox + CHEEK - 3)}" y="${f(y + 3)}" width="${f(BW - 2 * (CHEEK - 3))}" height="9" rx="2.5" fill="#1c1c23" stroke="#3a3a44" stroke-width="0.4"/>`;
    for (const el of barLights(o.id, x0, x1, { bar: 5, beat: 2 })) {
      const shape = el.kind === 'dot' ? `<circle cx="${f(ox + el.x)}" cy="${f(y + 7.5)}" r="${f(el.r)}" fill="${el.col}" opacity="${el.op}"/>`
        : `<line x1="${f(ox + el.x0)}" y1="${f(y + 7.5)}" x2="${f(ox + el.x1)}" y2="${f(y + 7.5)}" stroke="${el.col}" stroke-width="${el.w}" stroke-linecap="round" opacity="${el.op}"/>`;
      body += shape; if (el.glow) glow += shape;
    }
    let ly = y + 19;
    for (const [label, text] of [['', o.what], ['For the hand and eye', o.human], ['Cost', o.cost], ['Elegance', o.elegance]]) {
      for (const [i, line] of wrap(label ? `${label}: ${text}` : text, 108).entries()) {
        body += `<text x="${f(ox)}" y="${f(ly)}" class="${label ? 'lab' : 'labw'}">${esc(line)}</text>`; ly += 6.2;
      }
    }
    y = ly + 10;
  }
  const H_total = y + (BI.row === 'even' ? 12 : 6);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${f(H_total)}" width="${W * 4}" height="${f(H_total * 4)}">
  <defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
  <style>
    text { font-family: Inter, sans-serif; fill: #ece9e2; }
    .head { font-size: 7.5px; font-weight: 600; }
    .sub { font-size: 6px; font-weight: 700; }
    .dimc { fill: #9a988f; font-weight: 500; }
    .lab { font-size: 4.9px; fill: #9a988f; }
    .labw { font-size: 4.9px; fill: #ece9e2; }
  </style>
  <rect width="100%" height="100%" fill="#0b0b0d"/>
  <text x="${W / 2}" y="13" text-anchor="middle" class="head">${esc(D.title)}: the options (${esc(D.id)}, ${D.status === 'owner' ? 'decided: ' + esc(D.decided) : esc(D.status)})</text>
  <text x="${W / 2}" y="20" text-anchor="middle" class="lab">Actual width across the crest. Each shows bar 6, beat 3.</text>
  ${body}
  <g filter="url(#glow)" opacity="0.85">${glow}</g>
  <text x="${W / 2}" y="${f(H_total - 5)}" text-anchor="middle" class="lab">Rendered from spec/instrument.toml, revision ${SPEC.revision} (${SPEC.updated}).</text>${BI.row === 'even' ? `
  <text x="${W / 2}" y="${f(H_total - 11)}" text-anchor="middle" class="lab">Since ${BI.amended_by} the lights stand in one even row of ${BI.lights}, and a light left dark is the bar line. In 4/4 it looks like B.</text>` : ''}
  </svg>`;
  const out = path.join(__dirname, 'bar-options');
  fs.writeFileSync(out + '.svg', svg);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * 4, height: Math.ceil(H_total * 4) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await page.setContent(`<html><body style="margin:0;background:#0b0b0d">${svg}</body></html>`);
  await page.waitForTimeout(300);
  await page.screenshot({ path: out + '.png' });
  await browser.close();
  console.log('wrote', out + '.png');
})();
