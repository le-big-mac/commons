// node look.js PAGE.html OUTPREFIX : pictures of the page as a phone shows it (390 wide), for my own look and for a plain reader:
// the first screen; the summer of Helgoland by a month's running mean; the winter of the Zugspitze; the row of dots with one chosen;
// the whole page with every fold open.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(file); await p.waitForFunction(() => window.HotPage && document.getElementById('say').textContent.length > 10);
  await p.screenshot({ path: out + '-1-first-screen.png' });
  await p.tap('#places button[data-key="02115"]'); await p.tap('#ways button[data-how="r31"]'); await p.tap('#views button[data-view="summer"]'); await p.waitForTimeout(200);
  await p.screenshot({ path: out + '-2-helgoland-summer.png' });
  await p.tap('#places button[data-key="05792"]'); await p.tap('#ways button[data-how="w2"]'); await p.tap('#views button[data-view="winter"]'); await p.waitForTimeout(200);
  await p.screenshot({ path: out + '-3-zugspitze-winter.png' });
  await p.evaluate(() => { window.HotPage.selectByName('Arkona'); document.getElementById('h-dots').scrollIntoView(); }); await p.waitForTimeout(200);
  await p.screenshot({ path: out + '-4-dots.png' });
  await p.evaluate(() => { document.querySelectorAll('details').forEach(d => { d.open = true; }); window.scrollTo(0, 0); }); await p.waitForTimeout(200);
  await p.screenshot({ path: out + '-5-whole.png', fullPage: true });
  console.log('pictures written; page errors: ' + (errs.length ? errs.join(' ;; ') : 'none') + '; say: ' + await p.$eval('#say', x => x.textContent));
  await b.close();
})();
