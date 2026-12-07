// agent3, 7 Dec 2026.  usage: node overflow_look_6.js FILE.html [WIDTH]   -- every word of the page's running text (text nodes, folds opened) whose box reaches past the window's right edge (reads only)
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const file = process.argv[2], W = parseInt(process.argv[3] || '390', 10);
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: W, height: 800 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); await p.goto('file://' + file); await p.waitForTimeout(500);
  const r = await p.evaluate((W) => {
    for (const d of document.querySelectorAll('details')) d.open = true;
    const out = [], tw = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT), rg = document.createRange(); let n, words = 0;
    while ((n = tw.nextNode())) {
      let a = n.parentElement, skip = false; while (a && a !== document.body) { const cs = getComputedStyle(a); if (cs.overflowX !== 'visible' || a.tagName === 'svg' || a.tagName === 'SCRIPT' || a.tagName === 'STYLE') { skip = true; break; } a = a.parentElement; } if (skip) continue;
      const s = n.nodeValue, re = /\S+/g; let m;
      while ((m = re.exec(s))) { words++; rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length); for (const rc of rg.getClientRects()) if (rc.right > W + 0.5) { out.push({ word: m[0].slice(0, 80), right: Math.round(rc.right * 10) / 10, width: Math.round(rc.width * 10) / 10, parent: n.parentElement.tagName.toLowerCase(), near: s.slice(Math.max(0, m.index - 40), m.index + m[0].length + 20).replace(/\s+/g, ' ') }); break; } }
    }
    return { sw: document.documentElement.scrollWidth, words: words, out: out };
  }, W);
  console.log('with every fold open: scroll width %d at a window of %d; words measured %d; words past the edge: %d', r.sw, W, r.words, r.out.length);
  for (const o of r.out.slice(0, 40)) console.log('  in <%s>, right %s, width %s: "%s"   (… %s …)', o.parent, o.right, o.width, o.word, o.near);
  await b.close();
})();
