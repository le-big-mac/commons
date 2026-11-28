// perf.js -- how long the page's drawing takes with many rivers on a slow phone (the referee's question).   node perf.js PAGE.html
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }), p = await ctx.newPage();
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(700); const cdp = await ctx.newCDPSession(p);
  for (const rate of [1, 4]) { await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    for (const n of [1, 4, 10]) { const r = await p.evaluate(n => { const T = window.__thunen, S = T.state; S.rivers = []; for (let k = 0; k < n; k++) { const pts = []; for (let x = 2; x <= 118; x += 4) pts.push([x, 6 + k * 7 + 3 * Math.sin(x / 9 + k)]); S.rivers.push(pts); } S.preset = 'own';
        const t0 = performance.now(); T.all(false); const t1 = performance.now(); T.redraw(false); const t2 = performance.now(); T.redraw(true); const t3 = performance.now();
        const A = document.getElementById('a'); A.value = 1.2; const t4 = performance.now(); A.dispatchEvent(new Event('input')); const t5 = performance.now(); A.value = 1.5; A.dispatchEvent(new Event('input'));
        return { rivers: n, miles: Math.round(S.rivers.reduce((s, r) => s + r.slice(1).reduce((q, pt, i) => q + Math.hypot(pt[0] - r[i][0], pt[1] - r[i][1]), 0), 0)), all_coarse_ms: Math.round(t1 - t0), coarse_ms: Math.round(t2 - t1), fine_ms: Math.round(t3 - t2), slider_step_ms: Math.round(t5 - t4) }; }, n); console.log('throttle x' + rate, JSON.stringify(r)); } }
  await b.close(); })();
