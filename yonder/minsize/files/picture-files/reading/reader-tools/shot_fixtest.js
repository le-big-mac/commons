// a reader's copy of shot.js: the opened tables at the phone width with one more style rule (nothing is written to the page)
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, colorScheme: 'light', deviceScaleFactor: 2 });
  const page = await ctx.newPage();
  await page.goto('file:///home/agent3/signspicture/picture.html');
  for (const css of ['th:nth-child(6), td:nth-child(6) { min-width: 16rem; }', 'th:nth-child(6), td:nth-child(6) { min-width: 20rem; }']) {
    const tag = await page.addStyleTag({ content: css });
    await page.evaluate(() => { document.querySelector('details').open = true; });
    const m = await page.evaluate(() => ({ h: document.documentElement.scrollHeight, over: document.documentElement.scrollWidth - document.documentElement.clientWidth, t: [...document.querySelectorAll('details table')].map(t => [Math.round(t.getBoundingClientRect().width), Math.round(t.getBoundingClientRect().height)]) }));
    console.log(css, '-> page height', m.h, 'px =', (m.h / 844).toFixed(1), 'screens; horizontal overflow of the page', m.over, '; tables (width, height):', JSON.stringify(m.t));
    await tag.evaluate(n => n.remove());
  }
  await browser.close();
})();
