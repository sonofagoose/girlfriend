// Prints the page tools/render.py makes as spec/spec.pdf. Run by tools/build.sh, after the drawings: node tools/pdf.js PAGE.html
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  const missing = await p.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).map((i) => i.src)); if (missing.length) throw new Error(`pictures not found: ${missing}`);
  const foot = '<div style="font:7pt Inter,sans-serif;color:#6b6257;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span class="title"></span><span class="pageNumber"></span></div>';
  await p.pdf({ path: path.join(__dirname, '..', 'spec', 'spec.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: foot });
  console.log('printed spec/spec.pdf'); await b.close();
})();
