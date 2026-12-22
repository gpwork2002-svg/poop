// Makes site/cv/gabriel-azzolini-paiva-cv.pdf from the built CV page.
// Run after build.py: node tools/cv-pdf.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const cv = path.resolve(__dirname, '../site/cv/index.html');
  await p.goto('file://' + cv);
  await p.pdf({ path: path.resolve(__dirname, '../site/cv/gabriel-azzolini-paiva-cv.pdf'), format: 'Letter',
    margin: { top: '0.6in', bottom: '0.6in', left: '0.7in', right: '0.7in' }, printBackground: false });
  await b.close();
})();
