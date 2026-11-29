// Second look: the rewritten part, from its own heading to the end of "Where to read more".
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = __dirname;
const URL = 'file:///tmp/out32b/minsize/index.html';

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
    const vis = e => !e.closest('details') || e.tagName === 'SUMMARY';
    const all = [...document.body.querySelectorAll('h1,h2,h3,h4,p,li,table,details > summary')].filter(vis);
    const startIdx = all.findIndex(e => /^H[2-4]$/.test(e.tagName) && e.innerText.trim().startsWith('The question about signs, as it stands on 29 November'));
    const endIdx = all.findIndex((e, i) => i > startIdx && e.innerText.trim().startsWith('Where to read more'));
    out.startIdx = startIdx; out.endIdx = endIdx;
    out.headings = [...document.querySelectorAll('h1,h2,h3,h4')].filter(vis).map(h => ({ tag: h.tagName, text: h.innerText.trim().slice(0, 80), y: Math.round(h.getBoundingClientRect().top + scrollY), font: getComputedStyle(h).fontSize }));
    if (startIdx < 0 || endIdx < 0) return out;
    const part = all.slice(startIdx, endIdx + 1);
    const wc = s => (s.trim().match(/\S+/g) || []).length;
    const nums = s => (s.match(/\d[\d,]*(?:\.\d+)?/g) || []);
    out.blocks = part.map(e => {
      const b = e.getBoundingClientRect(); const cs = getComputedStyle(e);
      return { tag: e.tagName, first: e.innerText.trim().slice(0, 50), words: wc(e.innerText), numerals: nums(e.innerText).length,
        top: Math.round(b.top + scrollY), height: Math.round(b.height), left: Math.round(b.left), right: Math.round(b.right), font: cs.fontSize };
    });
    out.partTop = out.blocks[0].top;
    const lb = out.blocks[out.blocks.length - 1];
    out.partBottom = lb.top + lb.height;
    out.partWords = part.reduce((a, e) => a + wc(e.innerText), 0);
    const prose = part.filter(e => e.tagName !== 'TABLE');
    out.proseWords = prose.reduce((a, e) => a + wc(e.innerText), 0);
    out.proseNumerals = prose.reduce((a, e) => a + nums(e.innerText).length, 0);
    out.text = part.map(e => (e.tagName === 'TABLE' ? '[TABLE]\n' : '[' + e.tagName + '] ') + e.innerText.trim()).join('\n\n');
    out.tables = part.filter(e => e.tagName === 'TABLE').map(t => {
      const b = t.getBoundingClientRect(); const wrap = t.parentElement;
      const lineH = parseFloat(getComputedStyle(t.rows[1].cells[0]).lineHeight);
      return {
        left: Math.round(b.left), right: Math.round(b.right), width: Math.round(b.width), height: Math.round(b.height), top: Math.round(b.top + scrollY),
        wrapTag: wrap.tagName, wrapClientW: wrap.clientWidth, wrapScrollW: wrap.scrollWidth, wrapOverflowX: getComputedStyle(wrap).overflowX,
        rows: t.rows.length, cols: t.rows[0].cells.length,
        headFont: getComputedStyle(t.rows[0].cells[0]).fontSize, bodyFont: getComputedStyle(t.rows[1].cells[0]).fontSize, bodyLine: lineH,
        headHeight: Math.round(t.rows[0].getBoundingClientRect().height),
        head: [...t.rows[0].cells].map(c => { const cb = c.getBoundingClientRect(); return { left: Math.round(cb.left), width: Math.round(cb.width), lines: Math.round((c.clientHeight - parseFloat(getComputedStyle(c).paddingTop) - parseFloat(getComputedStyle(c).paddingBottom)) / parseFloat(getComputedStyle(c).lineHeight)), text: c.innerText.replace(/\s+/g, ' ') }; }),
        rowHeights: [...t.rows].map(r => Math.round(r.getBoundingClientRect().height)),
        // a body cell wraps if its text needs more than one line
        wrappedBodyCells: [...t.rows].slice(1).flatMap((r, i) => [...r.cells].map((c, j) => {
          const range = document.createRange(); range.selectNodeContents(c);
          const tops = new Set([...range.getClientRects()].map(x => Math.round(x.top)));
          return { row: i + 1, col: j + 1, lines: tops.size, text: c.innerText };
        })).filter(x => x.lines > 1),
        cellsBeyondRight: [...t.querySelectorAll('th,td')].filter(c => c.getBoundingClientRect().right > 390.5 || c.scrollWidth > c.clientWidth + 1).map(c => c.innerText),
        rowsText: [...t.rows].map(r => [...r.cells].map(c => c.innerText.replace(/\s+/g, ' ')).join(' | ')),
      };
    });
    out.links = part.flatMap(e => [...e.querySelectorAll('a')]).map(a => ({ text: a.innerText, href: a.getAttribute('href'), code: !!a.querySelector('code') || !!a.closest('code') }));
    out.wide = [...document.body.querySelectorAll('*')].filter(e => (!e.closest('details') || e.tagName === 'SUMMARY' || e.tagName === 'DETAILS'))
      .filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && (b.right > 390.5 || b.left < -0.5); }).map(e => e.tagName + ':' + Math.round(e.getBoundingClientRect().right));
    out.docScrollW = document.documentElement.scrollWidth;
    return out;
  });
  fs.writeFileSync(path.join(OUT, 'v2-measure.json'), JSON.stringify(res, null, 1));
  if (res.text) fs.writeFileSync(path.join(OUT, 'v2-part.txt'), res.text + '\n');
  const { text, ...rest } = res;
  console.log(JSON.stringify(rest, null, 1));

  if (res.partTop !== undefined) {
    let y = res.partTop - 16, i = 0; const shots = [];
    while (y < res.partBottom) {
      i += 1;
      await page.evaluate(yy => window.scrollTo(0, yy), y);
      await page.waitForTimeout(120);
      const name = 'v2-' + String(i).padStart(2, '0') + '.png';
      await page.screenshot({ path: path.join(OUT, name) });
      shots.push({ name, scrollY: Math.round(y) });
      y += 770;
    }
    // one screen with the table's top near the top of the screen
    if (res.tables && res.tables[0]) {
      await page.evaluate(yy => window.scrollTo(0, yy), res.tables[0].top - 12);
      await page.waitForTimeout(120);
      await page.screenshot({ path: path.join(OUT, 'v2-table.png') });
      shots.push({ name: 'v2-table.png', scrollY: res.tables[0].top - 12 });
    }
    fs.writeFileSync(path.join(OUT, 'v2-screens.json'), JSON.stringify(shots, null, 1));
    console.log(JSON.stringify(shots));
  }
  await browser.close();
})();
