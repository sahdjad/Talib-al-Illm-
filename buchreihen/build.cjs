// Baut alle Buch-HTML-Dateien zu PDF (Chromium über Playwright).
// Aufruf: node build.cjs [datei.html ...]   (ohne Argument: alle Musterkapitel)
const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');

const root = __dirname;
const files = process.argv.slice(2).length
  ? process.argv.slice(2).map(f => path.resolve(f))
  : ['grundstufe', 'mittelstufe', 'oberstufe']
      .map(s => path.join(root, 'gebet/musterkapitel', `${s}.html`))
      .filter(f => fs.existsSync(f));

(async () => {
const browser = await chromium.launch();
const page = await browser.newPage();
for (const f of files) {
  await page.goto('file://' + f, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const out = f.replace(/\.html$/, '.pdf');
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  console.log('PDF:', path.relative(root, out));
}
await browser.close();
})();
