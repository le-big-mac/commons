// node shots-for-reader.js PAGE OUTDIR : pictures of the built page as a telephone shows it, for a plain reader who sees nothing else.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const out = process.argv[3]; const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  await p.addInitScript(() => { const D = Date; window.Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(2026, 11, 5, 18, 47, 0); } }; });          // the visitor's own clock stands at 18:47 in every picture
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); let n = 0;
  const shot = async name => { n++; await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, 'r' + String(n).padStart(2, '0') + '-' + name + '.png') }); };
  const set = v => p.evaluate(v => { const r = document.getElementById('t'); r.value = String(v); r.dispatchEvent(new Event('input', { bubbles: true })); }, v);
  const top = sel => p.evaluate(sel => document.querySelector(sel).scrollIntoView({ block: 'start' }), sel);
  await shot('as-it-opens');
  await p.tap('#guess button[data-g="Five o’clock"]'); await shot('after-tapping-five-oclock');
  await set(37); await shot('the-slider-at-half-past-six-in-the-evening');
  await p.tap('#ways button[data-w="A"]'); await shot('the-american-way-at-half-past-six');
  await p.tap('#ways button[data-w="B"]'); await set(40); await shot('eight-in-the-evening');
  await top('#h-story'); await shot('the-story-and-the-second-question');
  await p.tap('#guess2 button[data-g="About seventy years"]'); await top('#h-story'); await shot('after-tapping-about-seventy-years');
  await top('#strip'); await shot('the-strip-opened-on-1896');
  for (const i of [0, 1, 2, 4, 5, 6, 7, 8]) { await p.tap('#chips button[data-i="' + i + '"]'); await top('#strip'); await shot('the-year-' + (await p.evaluate(i => document.querySelector('#chips button[data-i="' + i + '"]').textContent, i))); }
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); await top('#so'); await shot('under-the-pages'); await top('#f-search'); await shot('the-first-fold-opened');
  await p.evaluate(() => window.scrollBy(0, 760)); await shot('the-first-fold-further-down');
  await top('#f-not'); await shot('the-second-fold-and-the-end');
  await b.close(); console.log(n + ' pictures'); })();
