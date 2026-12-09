// node look.js PAGE.html OUTDIR : phone pictures of the page for my own eye: as it opens, after two turns of the sky, the year 1692, the chart with a book chosen
const { chromium } = require('playwright'); const path = require('path');
(async () => { const file = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]) + '/';
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: out + '1-open.png' });
  await p.click('#turn'); await p.click('#turn'); await p.evaluate(() => document.getElementById('dial').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: out + '2-turned.png' });
  await p.click('#years button[data-y="1692"]'); await p.click('#where button[data-k="1"]'); await p.evaluate(() => document.getElementById('dial').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: out + '3-1692.png' });
  await p.evaluate(() => document.getElementById('h-rule').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: out + '4-rule.png' });
  await p.click('#next'); await p.click('#next'); await p.evaluate(() => document.getElementById('chart').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: out + '5-chart.png' });
  console.log('errors:', errs.length, errs.slice(0, 2), '| width', await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth].join(' ')), '| dial top', await p.evaluate(() => Math.round(document.getElementById('dial').getBoundingClientRect().top + scrollY)));
  await b.close(); })();
