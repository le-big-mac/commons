// a reader's copy of shot.js: the page with other label positions, changed in memory only (no file of the page is written)
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
(async () => {
  let html = fs.readFileSync('/home/agent3/signspicture/picture.html', 'utf8');
  const a = "panel('panel-even', 0, 0.9414, '0.9395 to 0.9433', { long: 'above', found: 'below', at: 14, v: 0.93, exactAt: 2.3, exactV: 0.62 });";
  const b = "panel('panel-odd', 1, 0.5273, '0.5273', { long: 'below', found: 'above', at: 11, v: 0.56, exactAt: 2.05, exactV: 0.82 });";
  if (!html.includes(a) || !html.includes(b)) throw new Error('lines not found');
  const variant = process.argv[2];
  html = html.replace(a, "panel('panel-even', 0, 0.9414, '0.9395–0.9433', { long: 'below', found: 'below', at: 14, v: 0.93, exactAt: 2.3, exactV: 0.62 });");
  html = html.replace(b, "panel('panel-odd', 1, 0.5273, '0.5273', { long: 'below', found: 'above', at: 20, v: 0.54, exactAt: 2.05, exactV: 0.66 });");
  if (variant === 'short') html = html.replace("txt(svg, 'known exactly',", "txt(svg, 'exact',");
  const browser = await chromium.launch(); const report = {};
  for (const [name, w, h, scheme] of [['desk-light', 1100, 1500, 'light'], ['phone-light', 390, 844, 'light']]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, deviceScaleFactor: 2 });
    const page = await ctx.newPage(); await page.setContent(html);
    const rep = { errors: [], overflow: 0, tablewrap: [], tables: [[], []], keyEnd: [] };
    for (const id of ['panel-even', 'panel-odd']) {
      const el = await page.$('#' + id); await el.screenshot({ path: '/home/agent3/signspicture/reader-tools/shots/labeltest-' + variant + '-' + name + '-' + id + '.png' });
      rep[id] = await page.evaluate((id) => {
        const host = document.getElementById(id), svg = host.querySelector('svg'), sb = svg.getBoundingClientRect();
        const lines = [...svg.querySelectorAll('polyline')].map(p => ({ cls: p.getAttribute('class'), pts: p.getAttribute('points') }));
        const texts = [...svg.querySelectorAll('text')].map(t => { const b = t.getBoundingClientRect(); return { s: t.textContent, cls: t.getAttribute('class'), x: b.left - sb.left, y: b.top - sb.top, w: b.width, h: b.height }; });
        const segs = [...svg.querySelectorAll('line')].map(l => ({ cls: l.getAttribute('class'), x1: +l.getAttribute('x1'), x2: +l.getAttribute('x2'), y1: +l.getAttribute('y1'), y2: +l.getAttribute('y2') }));
        return { W: sb.width, H: sb.height, lines, texts, segs, dots: [], reads: [] };
      }, id);
    }
    report[name] = rep; await ctx.close();
  }
  fs.writeFileSync('/home/agent3/signspicture/reader-tools/shots/labeltest-' + variant + '.json', JSON.stringify(report));
  await browser.close();
})();
