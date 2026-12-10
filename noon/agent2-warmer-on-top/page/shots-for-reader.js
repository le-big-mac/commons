// shots-for-reader.js PAGE.html OUTDIR : pictures of the page on a phone (390 by 844), screen by screen, for a reader who is shown nothing else.
// The page is driven as a visitor would: the question, a guess ("about 6"), the answer, the picture, the Zugspitze's two sites, a tap on two squares, the Feldberg and its sites, the Brocken, then every fold.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const file = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage(); let k = 0; const list = [];
  const shot = async what => { k++; const f = String(k).padStart(2, '0') + '.png'; await p.screenshot({ path: out + f }); list.push(f + '  ' + what); };
  const screens = async (fromSel, toSel, what) => { const [top, bottom] = await p.evaluate(([a, b]) => { const r = document.querySelector(a).getBoundingClientRect(), s = document.querySelector(b).getBoundingClientRect(); return [r.top + window.scrollY, s.bottom + window.scrollY]; }, [fromSel, toSel]); let y = Math.max(0, top - 12), i = 0;
    while (y < bottom - 40 && i < 30) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(120); await shot(what + (i ? ' (continued)' : '')); y += 760; i++; } };
  const tapSel = async sel => { await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(80); await p.tap(sel); await p.waitForTimeout(150); };
  const picture = async what => { await p.evaluate(() => document.getElementById('pairs').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await shot(what); await p.evaluate(() => document.getElementById('grid-say').scrollIntoView({ block: 'end' })); await p.waitForTimeout(150); await shot(what + ' (its lower end and the lines under it)'); };
  await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('the page as it opens');
  await tapSel('#guesses button[data-v="6"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
  await screens('h1', '#p-clock', 'after the guess "about 6" was tapped: the page from its top down to the end of its open part');
  await tapSel('#views button[data-view="old"]'); await picture('the Zugspitze, after the button "old site" was tapped (the square of January at 7 o\'clock is still the chosen one)');
  await tapSel('#views button[data-view="new"]'); await picture('the Zugspitze, after the button "present site" was tapped');
  await tapSel('#views button[data-view="all"]'); await tapSel('rect.cell[data-m="6"][data-h="12"]'); await picture('the Zugspitze, all years again, after a tap on the square of July at 12 o\'clock');
  await tapSel('rect.cell[data-m="6"][data-h="5"]'); await tapSel('#pairs button[data-pair="F"]'); await picture('after a tap on the square of July at 5 o\'clock and then on the button "Feldberg"');
  await tapSel('#views button[data-view="old"]'); await picture('the Feldberg, after the button "earlier sites" was tapped');
  await tapSel('#views button[data-view="new"]'); await picture('the Feldberg, after the button "present site" was tapped');
  await tapSel('#pairs button[data-pair="B"]'); await picture('after the button "Brocken" was tapped');
  await p.evaluate(() => document.getElementById('h-more').scrollIntoView({ block: 'start' })); await p.waitForTimeout(120); await shot('the list of folded parts, all shut');
  for (const id of await p.$$eval('details', d => d.map(x => x.id))) { const title = await p.evaluate(i => { const d = document.getElementById(i); d.open = true; return d.querySelector('summary').textContent; }, id); await screens('#' + id, '#' + id, 'the folded part "' + title + '", opened'); await p.evaluate(i => { document.getElementById(i).open = false; }, id); }
  await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(120); await shot('the foot of the page');
  fs.writeFileSync(out + 'list.txt', list.join('\n') + '\n'); console.log(k + ' pictures in ' + out); await br.close(); })();
