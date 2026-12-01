// measure-rooms.js PAGE : how many lines the two changing lines take at every painting of every group and at fifteen widths, with their kept rooms
// taken away; and where the bold sentence ends on a phone's first screen.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]);
  for (const w of [320, 340, 360, 375, 390, 393, 412, 414, 430, 480, 540, 600, 640, 768, 1024]) {
    const c = await b.newContext({ viewport: { width: w, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
    const r = await p.evaluate(() => { const out = { say: 0, say2: 0, cap: 0, n: 0 }; const ids = ['say', 'say2', 'cap']; ids.forEach(id => { document.getElementById(id).style.minHeight = '0'; });
      const s = document.getElementById('sN');
      for (const bt of Array.from(document.querySelectorAll('#pick button[data-g]'))) { bt.click();
        for (let n = 0; n <= Number(s.max); n++) { s.value = n; s.dispatchEvent(new Event('input', { bubbles: true })); out.n++;
          ids.forEach(id => { const e = document.getElementById(id); const lh = parseFloat(getComputedStyle(e).lineHeight); out[id] = Math.max(out[id], Math.round(e.getBoundingClientRect().height / lh)); }); } }
      return out; });
    console.log('width', w, 'paintings', r.n, 'lines at most: say', r.say, 'note', r.say2, 'cap', r.cap); await c.close(); }
  const c = await b.newContext({ viewport: { width: 390, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
  console.log('at 390 wide the bold sentence ends at ' + Math.round(await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom)) + ' (a first screen has 660 less 48 for the site\'s line: 612)');
  await b.close(); })();
