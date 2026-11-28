// room.js -- how many lines the tallest answer takes at each width, on each map: node room.js PAGE.html
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), PAGE = 'file://' + path.resolve(process.argv[2]);
  for (const w of [320, 345, 346, 360, 375, 390, 412, 480, 600, 760, 761, 1200]) { const ctx = await b.newContext({ viewport: { width: w, height: 800 }, deviceScaleFactor: 1, hasTouch: w <= 760, isMobile: w <= 760 }), p = await ctx.newPage(); await p.goto(PAGE); await p.waitForTimeout(400);
    const vals = await p.evaluate(() => Array.from(document.getElementById('preset').options).map(o => o.value)), row = [];
    for (const m of vals.concat(['turned', 'near'])) { if (m === 'own') continue;
      if (m === 'turned') await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[20, 20], [118, 44]], [[60, 40], [75, 33.575], [90, 60]]]; t.state.preset = 'own'; t.all(true); });
      else if (m === 'near') await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[2, 40.3], [118, 40.3]]]; t.state.preset = 'own'; t.all(true); });
      else await p.selectOption('#preset', m); await p.waitForTimeout(300);
      for (const wt of [0.1, 0.35]) { const r = await p.evaluate(wt => { const t = window.__thunen, el = document.getElementById('readout'); t.state.w = wt; t.all(true); let tall = 0, txt = '', lh = 0; const hist = {};
          for (let j = 0; j < 80; j++) for (let i = 0; i < 120; i++) { t.state.probe = { x: i + 0.5, y: j + 0.5 }; t.tell(); el.style.minHeight = '0px'; const h = el.getBoundingClientRect().height; lh = parseFloat(getComputedStyle(el).lineHeight); const n = Math.round(h / lh); hist[n] = (hist[n] || 0) + 1; if (h > tall) { tall = h; txt = el.textContent; } }
          el.style.minHeight = ''; return [Math.round(tall / lh), tall, lh, txt, hist, getComputedStyle(el).minHeight]; }, wt);
        row.push(m + '@' + wt + ': ' + r[0] + ' lines ' + JSON.stringify(r[4]) + (r[0] >= 7 ? '  «' + r[3] + '»' : '')); } }
    console.log('== width ' + w + '\n  ' + row.join('\n  ')); await ctx.close(); }
  await b.close(); })();
