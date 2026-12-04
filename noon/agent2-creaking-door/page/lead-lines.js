// node lead-lines.js PAGE : candidate wordings of the lead, measured in the page at three widths (lines), and where the two buttons under the door then end at 390
const { chromium } = require('playwright'); const path = require('path');
const C = ['A creak is said to be a row of tiny slips in the hinge, each a knock on the door. Hundreds a second make a note. Guess first:',
  'They say a creak is a row of tiny slips in the hinge, each a knock on the door. Hundreds a second make a note. Guess first:',
  'A creak is said to be a row of tiny slips in the hinge, each a knock on the door: hundreds a second, a note. Guess first:',
  'A creak is said to be a row of tiny slips in the hinge, hundreds a second, each a knock on the door. Guess first:',
  'A creak is said to be tiny slips in the hinge, each a knock on the door, hundreds a second. Guess first:'];
(async () => {
  const b = await chromium.launch();
  for (const w of [390, 360, 320]) { const ctx = await b.newContext({ viewport: { width: w, height: 800 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2]));
    for (const c of C) { const r = await p.evaluate(c => { const e = document.querySelector('p.lead'); e.textContent = c; window.dispatchEvent(new Event('resize')); const lh = parseFloat(getComputedStyle(e).lineHeight); return [Math.round(e.getBoundingClientRect().height / lh), Math.round(document.getElementById('moves').getBoundingClientRect().bottom)]; }, c); console.log(w, r[0] + ' lines, buttons end at ' + r[1], '|', c.slice(0, 60)); }
    await ctx.close(); }
  await b.close();
})();
