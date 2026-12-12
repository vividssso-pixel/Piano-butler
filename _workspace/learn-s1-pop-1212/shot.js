// node shot.js s1-steps.html out.png  (2x, then shrunk to 1040 wide by the caller)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 1, viewport: { width: 1040, height: 470 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  await p.locator('#pic').screenshot({ path: process.argv[3] }); await b.close();
})();
