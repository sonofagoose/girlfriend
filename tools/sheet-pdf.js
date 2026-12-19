// Prints spec/sheet.html, which tools/sheet.py renders from the spec, to spec/sheet.pdf (A4).
// Usage: python3 tools/sheet.py && node tools/sheet-pdf.js
const path = require('path');
const { chromium } = require('playwright');
const { loadSpec } = require('./spec');

(async () => {
  const spec = loadSpec();
  const src = path.join(__dirname, '..', 'spec', 'sheet.html');
  const out = path.join(__dirname, '..', 'spec', 'sheet.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + src, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const small = 'font-family: Inter, Arial, sans-serif; font-size: 6.6pt; color: #55555e; width: 100%; padding: 0 15mm;';
  await page.pdf({
    path: out,
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: `<div style="${small} display: flex; justify-content: space-between;">
      <span>Spec sheet</span><span>Revision ${spec.revision}, ${spec.updated}</span></div>`,
    footerTemplate: `<div style="${small} display: flex; justify-content: space-between;">
      <span>Rendered from spec/instrument.toml. Where the two differ, the spec is right.</span>
      <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
    margin: { top: '16mm', bottom: '17mm', left: '15mm', right: '15mm' },
  });
  await browser.close();
  console.log('wrote spec/sheet.pdf');
})();
