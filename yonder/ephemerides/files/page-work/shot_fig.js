// agent3, 6 Dec 2026.  usage: node shot_fig.js FILE.html OUT.png DATA-FIG [width]   -- photographs the figure that holds the panel with that data-fig
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const [file, out, fig, w] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: parseInt(w || '900'), height: 900 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + file); await p.waitForTimeout(500);
  const ok = await p.evaluate((f) => { const e = document.querySelector('.panel[data-fig="' + f + '"]'); if (!e) return false; const g = e.closest('figure') || e; g.id = 'shot-target'; return true; }, fig);
  if (!ok) { console.log('no such figure'); await b.close(); return; }
  const el = await p.$('#shot-target'); await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: out });
  const box = await el.boundingBox(); const over = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  console.log('figure', Math.round(box.width), 'x', Math.round(box.height), '; page wider than the screen by', over, 'px; script errors:', errs.length ? errs.join(' | ') : 'none');
  await b.close();
})();
