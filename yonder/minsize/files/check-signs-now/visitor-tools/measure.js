// Measure the new part at phone size: paragraphs, fonts, table geometry, links, overflow; close-ups.
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = __dirname;
const URL = 'file:///tmp/out32/minsize/index.html';

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
  });
  const page = await ctx.newPage();
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(400);

  const res = await page.evaluate(() => {
    const out = {};
    const all = [...document.body.querySelectorAll('p, li, table, h2, details > summary')].filter(e => !e.closest('details') || e.tagName === 'SUMMARY');
    const startIdx = all.findIndex(e => e.innerText.trim().startsWith('The question about signs, as it stands on 29 November'));
    const endIdx = all.findIndex(e => e.innerText.trim().startsWith('What this rests on'));
    out.startIdx = startIdx; out.endIdx = endIdx;
    const part = all.slice(startIdx, endIdx + 1);
    const wc = s => (s.trim().match(/\S+/g) || []).length;
    const nums = s => (s.match(/\d[\d,]*(?:\.\d+)?/g) || []);
    out.blocks = part.map(e => {
      const b = e.getBoundingClientRect();
      const cs = getComputedStyle(e);
      return {
        tag: e.tagName,
        first: e.innerText.trim().slice(0, 60),
        words: wc(e.innerText),
        numbers: nums(e.innerText).length,
        top: Math.round(b.top + scrollY), height: Math.round(b.height),
        left: Math.round(b.left), right: Math.round(b.right),
        font: cs.fontSize, line: cs.lineHeight, family: cs.fontFamily.slice(0, 40),
      };
    });
    out.partTop = out.blocks[0].top;
    out.partBottom = out.blocks[out.blocks.length - 1].top + out.blocks[out.blocks.length - 1].height;
    out.partWords = part.reduce((a, e) => a + wc(e.innerText), 0);
    out.partNumbers = part.reduce((a, e) => a + nums(e.innerText).length, 0);
    const proseOnly = part.filter(e => e.tagName !== 'TABLE');
    out.proseWords = proseOnly.reduce((a, e) => a + wc(e.innerText), 0);
    out.proseNumbers = proseOnly.reduce((a, e) => a + nums(e.innerText).length, 0);

    // the table in the new part
    const t = part.find(e => e.tagName === 'TABLE');
    if (t) {
      const b = t.getBoundingClientRect();
      const wrap = t.parentElement;
      out.table = {
        left: Math.round(b.left), right: Math.round(b.right), width: Math.round(b.width), height: Math.round(b.height),
        wrapClientW: wrap.clientWidth, wrapScrollW: wrap.scrollWidth, wrapTag: wrap.tagName, wrapOverflowX: getComputedStyle(wrap).overflowX,
        rows: t.rows.length,
        headFont: getComputedStyle(t.rows[0].cells[0]).fontSize,
        headLine: getComputedStyle(t.rows[0].cells[0]).lineHeight,
        headColor: getComputedStyle(t.rows[0].cells[0]).color,
        headHeight: Math.round(t.rows[0].getBoundingClientRect().height),
        bodyFont: getComputedStyle(t.rows[1].cells[0]).fontSize,
        bodyFamily: getComputedStyle(t.rows[1].cells[0]).fontFamily.slice(0, 60),
        rowHeight: Math.round(t.rows[1].getBoundingClientRect().height),
        cols: [...t.rows[0].cells].map(c => { const cb = c.getBoundingClientRect(); return { left: Math.round(cb.left), width: Math.round(cb.width), text: c.innerText.replace(/\s+/g, ' ') }; }),
        lastCellRights: [...t.rows].map(r => Math.round(r.cells[r.cells.length - 1].getBoundingClientRect().right)),
        wrappedCells: [...t.rows].slice(1).flatMap(r => [...r.cells]).filter(c => c.getBoundingClientRect().height > t.rows[1].cells[0].getBoundingClientRect().height + 2).map(c => c.innerText),
      };
    }
    // links in the new part
    out.links = part.flatMap(e => [...e.querySelectorAll('a')]).map(a => {
      const rects = [...a.getClientRects()].map(r => ({ w: Math.round(r.width), h: Math.round(r.height) }));
      return { text: a.innerText, href: a.getAttribute('href'), font: getComputedStyle(a).fontSize, family: getComputedStyle(a).fontFamily.slice(0, 30), rects };
    });
    // anything wider than the screen anywhere in the visible page
    out.wide = [...document.body.querySelectorAll('*')].filter(e => !e.closest('details') || e.tagName === 'SUMMARY' || e.tagName === 'DETAILS')
      .filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && (b.right > 390.5 || b.left < -0.5); })
      .map(e => ({ tag: e.tagName, right: Math.round(e.getBoundingClientRect().right), text: e.innerText.slice(0, 40) }));
    out.bodyFont = getComputedStyle(document.querySelector('p')).fontSize;
    out.docScrollW = document.documentElement.scrollWidth;
    // the word "here" in the last paragraph: is it a link?
    const last = part[part.length - 1];
    out.lastParaHTML = last.innerHTML.replace(/href="[^"]*"/g, m => m.length > 80 ? m.slice(0, 80) + '..."' : m);
    return out;
  });
  fs.writeFileSync(path.join(OUT, 'measure.json'), JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res, null, 1));

  // close-ups of the new part, screen by screen, starting exactly at its first words
  let y = res.partTop - 20, i = 0;
  const shots = [];
  while (y < res.partBottom) {
    i += 1;
    await page.evaluate(yy => window.scrollTo(0, yy), y);
    await page.waitForTimeout(120);
    const name = 'new' + String(i).padStart(2, '0') + '.png';
    await page.screenshot({ path: path.join(OUT, name) });
    shots.push({ name, scrollY: Math.round(y) });
    y += 780;
  }
  fs.writeFileSync(path.join(OUT, 'new-screens.json'), JSON.stringify(shots, null, 1));
  console.log(JSON.stringify(shots));
  await browser.close();
})();
