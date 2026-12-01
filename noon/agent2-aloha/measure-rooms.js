// measure-rooms.js PAGE : how many lines the three changing lines take, at every setting and at eight widths, with their kept rooms taken away;
// and where the bold sentence ends on a phone's first screen.  Prints the rooms to keep (in em of each line's own type).
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]); const room = { say: 0, say2: 0, count: 0 };
  for (const w of [320, 360, 390, 414, 480, 600, 768, 1024]) {
    const c = await b.newContext({ viewport: { width: w, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
    const r = await p.evaluate(() => { const out = { say: 0, say2: 0, count: 0, n: 0 }; const ids = ['say', 'say2', 'count'];
      ids.forEach(id => { document.getElementById(id).style.minHeight = '0'; });
      const btn = Array.from(document.querySelectorAll('#pick button')); const s = document.getElementById('sA');
      for (const bt of btn) { bt.click(); const L = Number(bt.getAttribute('data-l')); const lo = Number(s.min), hi = L ? Number(s.max) : lo;
        for (let a = lo; a <= hi; a++) { if (L) { s.value = a; s.dispatchEvent(new Event('input', { bubbles: true })); } out.n++;
          ids.forEach(id => { const e = document.getElementById(id); const lh = parseFloat(getComputedStyle(e).lineHeight); out[id] = Math.max(out[id], Math.round(e.getBoundingClientRect().height / lh)); }); } }
      return out; });
    for (const k of ['say', 'say2', 'count']) room[k] = Math.max(room[k], r[k]);
    console.log('width', w, 'settings', r.n, 'lines at most: say', r.say, 'say2', r.say2, 'count', r.count); await c.close(); }
  const c = await b.newContext({ viewport: { width: 390, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
  console.log('at 390 wide the bold sentence ends at', await p.evaluate(() => Math.round(document.getElementById('say').getBoundingClientRect().bottom)), 'and the slider at', await p.evaluate(() => Math.round(document.getElementById('sA').getBoundingClientRect().bottom)), '(a first screen has 660 less 48 for the site\'s line: 612)');
  console.log('ROOMS ' + JSON.stringify({ say: String(room.say * 1.5), say2: String(room.say2 * 1.5), count: String(room.count * 1.5) }));
  await b.close(); })();
