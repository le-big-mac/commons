// shots-for-reader.js PAGE.html OUTDIR : pictures of the page on a phone (390 by 844), screen by screen, for a reader who is shown nothing else
// (list.txt says what each shows).  The page is driven as a visitor would: as it opens, the sky turned once and three times, the
// east, the east under the sky of 1692 and of the page's first year, the north under that year, the south-west of 1574, the chart with three books chosen, then every fold.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const file = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage(); let k = 0; const list = [];
  const shot = async what => { k++; const f = String(k).padStart(2, '0') + '.png'; await p.screenshot({ path: out + f }); list.push(f + '  ' + what); };
  const screens = async (fromSel, toSel, what) => { const [top, bottom] = await p.evaluate(([a, b]) => { const r = document.querySelector(a).getBoundingClientRect(), s = document.querySelector(b).getBoundingClientRect(); return [r.top + window.scrollY, s.bottom + window.scrollY]; }, [fromSel, toSel]); let y = Math.max(0, top - 10), i = 0;
    while (y < bottom - 40 && i < 30) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(120); await shot(what + (i ? ' (continued)' : '')); y += 760; i++; } };
  const tapSel = async sel => { await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.tap(sel); await p.waitForTimeout(150); };
  await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('the page as it opens (nothing has been tapped)');
  await screens('#dial', '#year-say', 'further down, still untouched: the picture, the key under it, the two rows of buttons');
  await tapSel('#turn'); await screens('#turns', '#key', 'after "Turn the sky" was tapped once');
  await tapSel('#turn'); await tapSel('#turn'); await screens('#turns', '#key', 'after "Turn the sky" was tapped twice more (three times in all)');
  await tapSel('#where button[data-k="2"]'); await screens('#turns', '#key', 'after "E" was tapped');
  await tapSel('#years button[data-y="1692"]'); await screens('#turns', '#year-say', 'after "1692" was tapped (the Guards still in the east)');
  await p.evaluate(() => document.querySelector('#years button').click()); await p.waitForTimeout(150); await screens('#turns', '#year-say', 'after the first of the year buttons was tapped (the Guards still in the east)');
  await tapSel('#where button[data-k="0"]'); await screens('#turns', '#key', 'after "N" was tapped under that same year');
  await tapSel('#years button[data-y="1574"]'); await tapSel('#where button[data-k="5"]'); await screens('#turns', '#year-say', 'after "1574" and then "SW" were tapped');
  await screens('#legend', '#p-books', 'the note under the buttons, the part about the rule\'s year and the beginning of "What the books said"');
  await screens('#chart', '#chart-note', 'the chart as it stands when the page opens (the first book chosen), the sentence about that book, and the words under it');
  await tapSel('#next'); await tapSel('#next'); await screens('#chart', '#book-say', 'after the arrow to the right under the chart was tapped twice');
  await tapSel('#prev'); await tapSel('#prev'); await tapSel('#prev'); await screens('#chart', '#book-say', 'after the arrow to the left was tapped three times');
  await p.evaluate(() => document.getElementById('h-more').scrollIntoView({ block: 'start' })); await p.waitForTimeout(120); await shot('the list of folded parts, all shut');
  for (const id of await p.$$eval('details', d => d.map(x => x.id))) { const title = await p.evaluate(i => { const d = document.getElementById(i); d.open = true; return d.querySelector('summary').textContent; }, id); await screens('#' + id, '#' + id, 'the folded part "' + title + '", opened'); }
  await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(120); await shot('the foot of the page');
  fs.writeFileSync(out + 'list.txt', 'What each picture shows:\n' + list.join('\n') + '\n'); console.log(k + ' pictures in ' + out); await br.close(); })();
