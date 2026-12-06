// node shots-for-reader.js PAGE OUTDIR : pictures of the built page as a telephone shows it, for a plain reader who sees nothing else.
// (Kept as it was run on 6 December for the reader: it moves the slider that the page had then, and will not run on the page as it now is; look2.js is its successor.)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const out = process.argv[3]; const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); let n = 0;
  const shot = async name => { n++; await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, 'r' + String(n).padStart(2, '0') + '-' + name + '.png') }); };
  const row = name => p.evaluate(nm => { const A = window.STOMACH, o = A.order(), r = document.getElementById('row'); for (let i = 0; i < o.length; i++) if (A.name(o[i]) === nm) { r.value = String(i); r.dispatchEvent(new Event('input', { bubbles: true })); return; } throw new Error('no row ' + nm); }, name);
  const top = sel => p.evaluate(sel => document.querySelector(sel).scrollIntoView({ block: 'start' }), sel);
  await shot('as-it-opens');
  await p.tap('#guess1 button[data-g="About ten"]'); await shot('after-tapping-about-ten');
  await top('#do1'); await shot('the-picture-of-the-rows');
  for (const [nm, tag] of [['Trout, salmon, fresh, boiled', 'boiled-trout'], ['Tripe, soused, boiled', 'tripe'], ['Tapioca, boiled', 'tapioca'], ['Bread, wheat, fresh, baked', 'bread'], ['Pork, fat and lean, roasted', 'roast-pork']]) { await row(nm); await shot('the-slider-moved-to-' + tag); }
  await top('#say-row'); await shot('below-the-slider-the-second-question');
  await top('#q2'); await p.tap('#guess2 button[data-g="225"]'); await top('#verdict2'); await shot('after-tapping-3-h-45');
  await top('#strip'); await shot('the-second-picture');
  await top('#h-more'); await shot('the-folds-closed');
  await p.evaluate(() => { document.getElementById('f-join').open = true; }); await top('#f-join'); await shot('one-fold-opened'); await p.evaluate(() => window.scrollBy(0, 700)); await shot('the-same-fold-further-down');
  await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await shot('the-end');
  await b.close(); console.log(n + ' pictures'); })();
