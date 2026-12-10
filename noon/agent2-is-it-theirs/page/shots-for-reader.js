// shots-for-reader.js PAGE.html OUTDIR : pictures of the page on a phone (390 by 844), screen by screen, for a reader who is shown nothing else
// (list.txt says what each shows).  The page is driven as a visitor would: as it opens; the first three of the ten answered (yes, yes, no);
// the rest answered and the last answer; all 68 after the game; four names opened; then every fold.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const file = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage(); let k = 0; const list = [];
  const shot = async what => { k++; const f = String(k).padStart(2, '0') + '.png'; await p.screenshot({ path: out + f }); list.push(f + '  ' + what); };
  const screens = async (fromSel, toSel, what) => { const [top, bottom] = await p.evaluate(([a, b]) => { const r = document.querySelector(a).getBoundingClientRect(), s = document.querySelector(b).getBoundingClientRect(); return [r.top + window.scrollY, s.bottom + window.scrollY]; }, [fromSel, toSel]); let y = Math.max(0, top - 10), i = 0;
    while (y < bottom - 40 && i < 30) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(120); await shot(what + (i ? ' (continued)' : '')); y += 760; i++; } };
  const tapSel = async sel => { await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(60); await p.tap(sel); await p.waitForTimeout(150); };
  const top = async () => { await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(100); };
  await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('the page as it opens (nothing has been tapped)');
  await p.evaluate(() => window.scrollTo(0, 500)); await p.waitForTimeout(100); await shot('further down, still untouched');
  await top(); await tapSel('#yes'); await top(); await shot('after “Yes, word for word” was tapped on the first of the ten');
  await tapSel('#next'); await top(); await shot('after “Next”: the second of the ten, not yet answered');
  await tapSel('#yes'); await top(); await shot('after “Yes, word for word” was tapped on the second');
  await tapSel('#next'); await tapSel('#no'); await top(); await shot('the third, after “No” was tapped');
  const picks = ['no', 'yes', 'yes', 'no', 'yes', 'no', 'yes'];
  for (let i = 0; i < picks.length; i++) { await tapSel('#next'); await tapSel('#' + picks[i]); if (i === 0 || i === 3 || i === 5) { await top(); await shot('number ' + (i + 4) + ' of the ten, after “' + (picks[i] === 'yes' ? 'Yes, word for word' : 'No') + '” was tapped'); } }
  await top(); await shot('the tenth, after “Yes, word for word” was tapped');
  await tapSel('#next'); await p.waitForTimeout(300); await shot('just after “See all 68” was tapped');
  await screens('#lead', '#cap', 'after the game: the page from its top, with the score and all 68 in their groups');
  for (const [id, what] of [['Q49', 'the name “Cobbett”'], ['Q15', 'the name “Toffler”'], ['Q39', 'the name “Galbraith”'], ['Q10', 'the name “Montgomery”']]) { await tapSel('.chips button[data-id="' + id + '"]'); await shot('after ' + what + ' was tapped'); }
  await tapSel('.chips button[data-id="Q10"]'); await tapSel('#open-all'); await p.evaluate(() => document.getElementById('open-all').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await shot('after “Open all 68 at once” was tapped (the top of the first group)');
  await p.evaluate(() => document.getElementById('g2').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await shot('further down with all 68 open: the group “Theirs, but changed”'); await tapSel('#open-all');
  await p.evaluate(() => document.getElementById('h-more').scrollIntoView({ block: 'start' })); await p.waitForTimeout(120); await shot('the list of folded parts, all shut');
  for (const id of await p.$$eval('details', d => d.map(x => x.id))) { const title = await p.evaluate(i => { const d = document.getElementById(i); d.open = true; return d.querySelector('summary').textContent; }, id); await screens('#' + id, '#' + id, 'the folded part “' + title + '”, opened'); }
  await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(120); await shot('the foot of the page');
  fs.writeFileSync(out + 'list.txt', 'What each picture shows:\n' + list.join('\n') + '\n'); console.log(k + ' pictures in ' + out); await br.close(); })();
