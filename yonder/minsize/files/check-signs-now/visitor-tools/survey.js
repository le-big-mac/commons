// Survey the page at phone size: headings, folds, heights, overflow.
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = __dirname;
const URL = 'file:///tmp/out32/minsize/index.html';

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 2,
    isMobile: true,
    hasTouch: true,
  });
  const page = await ctx.newPage();
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(500);
  const info = await page.evaluate(() => {
    const r = {};
    r.title = document.title;
    r.scrollHeight = document.documentElement.scrollHeight;
    r.scrollWidth = document.documentElement.scrollWidth;
    r.clientWidth = document.documentElement.clientWidth;
    r.headings = [...document.querySelectorAll('h1,h2,h3,h4')].map(h => ({
      tag: h.tagName, text: h.innerText.trim().slice(0, 100),
      y: Math.round(h.getBoundingClientRect().top + window.scrollY),
      inDetails: !!h.closest('details'),
    }));
    r.details = [...document.querySelectorAll('details')].map(d => ({
      open: d.open,
      summary: (d.querySelector('summary') || {}).innerText || '',
      y: Math.round(d.getBoundingClientRect().top + window.scrollY),
    }));
    r.tables = [...document.querySelectorAll('table')].map(t => {
      const b = t.getBoundingClientRect();
      return {
        y: Math.round(b.top + window.scrollY), left: Math.round(b.left), width: Math.round(b.width),
        scrollW: t.scrollWidth, parentScrollW: t.parentElement.scrollWidth, parentClientW: t.parentElement.clientWidth,
        parentOverflow: getComputedStyle(t.parentElement).overflowX,
        inDetails: !!t.closest('details'),
        firstRow: (t.rows[0] ? t.rows[0].innerText.replace(/\s+/g, ' ').slice(0, 120) : ''),
      };
    });
    r.imgs = [...document.querySelectorAll('img,svg,canvas')].map(e => {
      const b = e.getBoundingClientRect();
      return { tag: e.tagName, y: Math.round(b.top + window.scrollY), left: Math.round(b.left), w: Math.round(b.width), h: Math.round(b.height), inDetails: !!e.closest('details'), alt: e.getAttribute('alt') || '' };
    });
    return r;
  });
  fs.writeFileSync(path.join(OUT, 'survey.json'), JSON.stringify(info, null, 1));
  console.log(JSON.stringify(info, null, 1));
  await browser.close();
})();
