/* node measure-rooms.js PAGE : at each width, the tallest the equation gets over every face the sliders can make,
   and the tallest the sentence gets over every form it can take; in lines of their own type.
   (The page keeps that much room so that the sliders below never move under a thumb.) */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const core = require(path.join(__dirname, 'core.js'));
const S = JSON.parse(fs.readFileSync(path.join(__dirname, 'settings.json'), 'utf8'));
(async () => {
  const b = await chromium.launch();
  const forms = [[0, 0], [2, 0], [4, 0], [6, 0], [0, 1], [2, 2], [4, 2], [6, 2], [0, 2]].map(a => core.sentence(a[0], a[1]));
  for (const w of [320, 340, 360, 375, 390, 414, 480, 560, 640, 720, 800, 1000]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 800 } });
    const p = await ctx.newPage();
    await p.goto('file://' + path.resolve(process.argv[2]));
    const r = await p.evaluate(({ S, forms }) => {
      const eq = document.getElementById('eq'), say = document.getElementById('say');
      const lh = el => parseFloat(getComputedStyle(el).lineHeight);
      eq.style.minHeight = '0'; say.style.minHeight = '0';
      let eqMax = 0, eqMin = 1e9;
      for (const m of S.m) for (const c of S.c) {
        const sM = document.getElementById('sM'), sC = document.getElementById('sC');
        sM.value = m; sC.value = c; sM.dispatchEvent(new Event('input', { bubbles: true }));
        const h = eq.getBoundingClientRect().height; eqMax = Math.max(eqMax, h); eqMin = Math.min(eqMin, h);
      }
      let sayMax = 0, longest = '';
      for (const f of forms) { say.textContent = f; const h = say.getBoundingClientRect().height; if (h > sayMax) { sayMax = h; longest = f; } }
      return { eqLines: [eqMin / lh(eq), eqMax / lh(eq)], sayLines: sayMax / lh(say), longest, eqFont: getComputedStyle(eq).fontSize };
    }, { S, forms });
    console.log('width ' + w + ': equation ' + r.eqLines[0].toFixed(2) + ' to ' + r.eqLines[1].toFixed(2) + ' lines (type ' + r.eqFont + '); sentence at most ' + r.sayLines.toFixed(2) + ' lines ("' + r.longest + '")');
    await ctx.close();
  }
  await b.close();
})();
