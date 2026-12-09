// shots-for-reader.js PAGE.html OUTDIR : pictures of the page on a phone (390 by 844), screen by screen, for a reader who is shown nothing else.
// The page is driven as a visitor would: the question, a guess that finds one of the two words, the answer and the two prints, the chart, a
// tap on two of its stacks, then every fold opened.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const file = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage(); let k = 0; const list = [];
  const shot = async what => { k++; const f = String(k).padStart(2, '0') + '.png'; await p.screenshot({ path: out + f }); list.push(f + '  ' + what); };
  const screens = async (fromSel, toSel, what) => { const [top, bottom] = await p.evaluate(([a, b]) => { const r = document.querySelector(a).getBoundingClientRect(), s = document.querySelector(b).getBoundingClientRect(); return [r.top + window.scrollY, s.bottom + window.scrollY]; }, [fromSel, toSel]); let y = Math.max(0, top - 12), i = 0;
    while (y < bottom - 40 && i < 30) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(120); await shot(what + (i ? ' (continued)' : '')); y += 760; i++; } };
  await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('the page as it opens');
  await p.tap('#line button[data-i="2"]'); await p.waitForTimeout(150); await shot('after one word ("conviction") was tapped');
  await p.tap('#line button[data-i="1"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1'); await p.waitForTimeout(200);
  await screens('h1', '#p-sumner', 'after a second word ("strong") was tapped: the page from its top down to the chart\'s heading');
  await screens('#h-chart', '#cap', 'the chart, untouched');
  for (const [d, w] of [[1850, 'his'], [1910, 'changed']]) { await p.evaluate(() => document.getElementById('chart').scrollIntoView({ block: 'start' })); const b = await p.evaluate(([d, w]) => { const h = document.querySelector('rect.hit[data-d="' + d + '"][data-which="' + w + '"]').getBoundingClientRect(); return { x: h.left + h.width / 2, y: h.top + h.height / 2 }; }, [d, w]);
    await p.touchscreen.tap(b.x, b.y); await p.waitForTimeout(150); await p.evaluate(() => document.getElementById('tip').scrollIntoView({ block: 'center' })); await p.waitForTimeout(120); await shot('after a tap on the stack of the ' + d + 's ' + (w === 'his' ? 'above' : 'below') + ' the band of years: the chart\'s lower part and the words under it'); }
  await p.evaluate(() => document.getElementById('h-more').scrollIntoView({ block: 'start' })); await p.waitForTimeout(120); await shot('the list of folded parts, all shut');
  for (const id of await p.$$eval('details', d => d.map(x => x.id))) { const title = await p.evaluate(i => { const d = document.getElementById(i); d.open = true; return d.querySelector('summary').textContent; }, id); await screens('#' + id, '#' + id, 'the folded part "' + title + '", opened'); await p.evaluate(i => { document.getElementById(i).open = false; }, id); }
  await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(120); await shot('the foot of the page');
  fs.writeFileSync(out + 'list.txt', list.join('\n') + '\n'); console.log(k + ' pictures in ' + out); await br.close(); })();
