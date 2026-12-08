// agent3, 7 Dec 2026.  usage: node overflow_look.js FILE.html [WIDTH]   -- which elements reach past the right edge of a narrow screen (reads only)
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const file = process.argv[2], W = parseInt(process.argv[3] || '390', 10);
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: W, height: 800 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); await p.goto('file://' + file); await p.waitForTimeout(500);
  const r = await p.evaluate((W) => {
    const de = document.documentElement, out = [];
    for (const e of document.querySelectorAll('body *')) {
      const b = e.getBoundingClientRect(); if (b.width === 0) continue;
      if (b.right > W + 0.5) {
        let anc = e.parentElement, clipped = false;
        while (anc && anc !== document.body) { const cs = getComputedStyle(anc); if (cs.overflowX !== 'visible') { clipped = true; break; } anc = anc.parentElement; }
        if (!clipped) out.push({ tag: e.tagName.toLowerCase(), cls: e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className, id: e.id, right: Math.round(b.right * 10) / 10, width: Math.round(b.width * 10) / 10, text: (e.textContent || '').trim().slice(0, 50) });
      }
    }
    return { scrollWidth: de.scrollWidth, clientWidth: de.clientWidth, bodyScroll: document.body.scrollWidth, n: out.length, first: out.slice(0, 25) };
  }, W);
  console.log('scroll width of the page: %d; of the window: %d; body: %d; elements past the edge and not inside a scrolling box: %d', r.scrollWidth, r.clientWidth, r.bodyScroll, r.n);
  for (const o of r.first) console.log('  <%s class="%s" id="%s"> right %s width %s : %s', o.tag, o.cls, o.id, o.right, o.width, o.text.replace(/\s+/g, ' '));
  await b.close();
})();
