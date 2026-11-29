// a reader's copy of shot.js: measures of the opened tables at both widths
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const browser = await chromium.launch();
  for (const [name, w, h] of [['desk', 1100, 1500], ['phone', 390, 844]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: 'light', deviceScaleFactor: 2 });
    const page = await ctx.newPage();
    await page.goto('file:///home/agent3/signspicture/picture.html');
    const closed = await page.evaluate(() => document.documentElement.scrollHeight);
    await page.evaluate(() => { document.querySelector('details').open = true; });
    const m = await page.evaluate(() => {
      const out = { pageHeight: document.documentElement.scrollHeight, tables: [] };
      for (const t of document.querySelectorAll('details table')) {
        const rows = [...t.querySelectorAll('tbody tr')];
        const hs = rows.map(r => r.getBoundingClientRect().height);
        const first = rows[1]; const cells = [...first.children].map(c => Math.round(c.getBoundingClientRect().width));
        const tall = rows.map((r, i) => [r.children[0].textContent, Math.round(hs[i])]).sort((a, b) => b[1] - a[1]).slice(0, 3);
        out.tables.push({ rows: rows.length, tableHeight: Math.round(t.getBoundingClientRect().height), tableWidth: Math.round(t.getBoundingClientRect().width), wrapperWidth: Math.round(t.parentElement.getBoundingClientRect().width), cellWidthsOfSecondRow: cells, tallestRows: tall, medianRowHeight: Math.round(hs.slice().sort((a, b) => a - b)[Math.floor(hs.length / 2)]) });
      }
      return out;
    });
    console.log(name, 'viewport', w + 'x' + h, 'page height with the tables closed:', closed, 'px; open:', m.pageHeight, 'px =', (m.pageHeight / h).toFixed(1), 'screens');
    console.log(JSON.stringify(m.tables));
    await ctx.close();
  }
  await browser.close();
})();
