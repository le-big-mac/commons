// shot-news.js PAGE.html [OUTDIR] -- the page as a visitor's phone and desk meet it, held against sentences and figures written here from the
// study's own print-outs (not asked of the page's core).  Ends "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
let n = 0, bad = 0; function must(ok, what) { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } }
const W = JSON.parse(fs.readFileSync(path.join(__dirname, 'points-words.json'), 'utf8'));
(async () => {
  const file = path.resolve(process.argv[2]), out = process.argv[3]; const b = await chromium.launch();
  for (const [w, h, scheme] of [[390, 844, 'light'], [390, 844, 'dark'], [1280, 800, 'light']]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, colorScheme: scheme, hasTouch: w < 500 }); const p = await c.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    const tag = w + ' ' + scheme + ': ';
    try {
      await p.goto('file://' + file); await p.waitForSelector('body[data-settled="1"]', { timeout: 8000 });
      const top = id => p.evaluate(i => Math.round(document.getElementById(i).getBoundingClientRect().top + window.scrollY), id);
      const txt = id => p.evaluate(i => document.getElementById(i).textContent, id);
      const setRange = (id, v) => p.evaluate(([i, x]) => { const e = document.getElementById(i); e.value = String(x); e.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
      const idx = iso => p.evaluate(d => window.NEWS.index(d), iso);
      // ---- before any guess
      let body = await p.evaluate(() => document.body.innerText);
      must(/In the summer of 1848 a New York newspaper printed a table of places from London to New Zealand/.test(body) && /From which of these four was its news the oldest\?/.test(body), tag + 'the question stands on the first screen');
      must(!/132 days|111 days|Oregon City|Hong Kong’s or Canton’s|overland|eighty-seven|days old|Three to four weeks|poor clock|sealed beforehand/.test(body), tag + 'nothing of either answer, and no fold, shows before the first guess');
      must(await p.evaluate(() => document.getElementById('locked').getBoundingClientRect().bottom) <= 596, tag + 'the first screen ends within 596 px');
      const g1 = await p.$$eval('#guess1 button', bs => bs.map(x => [x.textContent, x.getBoundingClientRect().height]));
      must(g1.map(x => x[0]).join('|') === 'Constantinople|Bombay|Hong Kong|Oregon' && g1.every(x => x[1] >= 44), tag + 'four places to choose from, each a finger high');
      must(await p.evaluate(() => document.getElementById('part1').hidden && document.getElementById('more').hidden && document.getElementById('part2').hidden), tag + 'the parts and the folds are hidden');
      must(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), tag + 'nothing wider than the screen');
      must(/reviewed by no person\.$/.test(await p.$eval('meta[name="description"]', e => e.content)) && /date of its latest news/.test(await p.$eval('meta[name="description"]', e => e.content)), tag + 'the page’s description says what it is and that no person has reviewed it');
      // ---- the first guess
      await p.click('#guess1 button[data-g="hongkong"]'); await p.waitForTimeout(150);
      const v1 = await txt('verdict1');
      must(v1.startsWith('✗ You said Hong Kong. It was Oregon.') && v1.includes('that date was 132 days old: more than four months (the middle case of 4). From Hong Kong 88 days, from Bombay 63, from Constantinople 39.') && v1.endsWith('on all 20 tables that give a date for both, its news is older than Hong Kong’s or Canton’s. Where the paper says how that news came, it came overland.'), tag + 'the first verdict: Oregon, 132 days; Hong Kong 88, Bombay 63, Constantinople 39 (table-looks.out)');
      must(await p.evaluate(() => document.getElementById('guess1').hidden && !document.getElementById('part1').hidden && !document.getElementById('more').hidden && document.getElementById('part2').hidden), tag + 'the guess opens the ladder and the folds, not yet the year of mornings');
      const rows = await p.$$eval('#ladder .rowg', gs => gs.map(g => ({ k: g.getAttribute('data-k'), name: g.querySelector('text.name').textContent, w: +g.querySelector('.bar').getAttribute('width'), v: +g.querySelector('text.val').textContent, left: g.querySelector('text.name').getBBox().x, pressed: g.getAttribute('aria-pressed') })));
      must(rows.length === 28 && rows[0].k === 'neworleans' && rows[27].k === 'newzealand' && rows[27].v === 152 && rows.find(r => r.k === 'liverpool').v === 16 && rows.find(r => r.k === 'calcutta').v === 72, tag + 'twenty-eight places from New Orleans to New Zealand (152 days); Liverpool 16, Calcutta 72');
      must(rows.every((r, i) => !i || (r.w >= rows[i - 1].w && r.v >= rows[i - 1].v)), tag + 'the bars lengthen down the ladder');
      must(rows.every(r => r.left >= 0), tag + 'no place’s name is cut off at the left');
      must(rows.filter(r => r.pressed === 'true').map(r => r.k).join() === 'oregon' && (await txt('say-place')) === 'Oregon: a later date first appeared 4 times, 132 days old in the middle case. It is on 20 of the 49 tables, and its date is never less than 111 days old.', tag + 'Oregon is the place spoken of first');
      const tp = await p.evaluate(() => { const e = document.getElementById('pic-table'), r = e.getBoundingClientRect(); return [r.width, r.height, r.top + window.scrollY, document.getElementById('ladder').getBoundingClientRect().top + window.scrollY, e.closest('details') === null]; });
      body = await p.evaluate(() => document.body.innerText);
      must(tp[4] && tp[1] > 300 && tp[0] <= w && tp[2] < tp[3] && /“OREGON—Oregon City \. \. May 2”\. That is 111 days before the paper\./.test(body) && Math.round((Date.UTC(1848, 7, 21) - Date.UTC(1848, 4, 2)) / 864e5) === 111, tag + 'the table of 21 August 1848 stands open above the chart, with one sum done (2 May to 21 August: 111 days)');
      const ho = await txt('how-oregon'); must(ho.includes('“brought with him a file of the Oregon Spectator, printed at Oregon City, as late as February 10”') && ho.includes('“Ten men from St. Josephs have arrived in this city, in eighty-seven days from Oregon Territory.”') && ho.includes('“intelligence to April 6”, a date the table had shown since the 12th') && ho.endsWith('For Oregon’s three other dates I found no word of the way.') && (await top('how-oregon')) > (await top('ladder')), tag + 'under the ladder, how Oregon’s news came in the paper’s own words, and what I did not find');
      const t0 = await top('pic-box'); await p.click('#ladder .rowg[data-k="liverpool"]'); await p.waitForTimeout(80);
      must((await txt('say-place')) === 'Liverpool: a later date first appeared 19 times, 16 days old in the middle case. It is on 49 of the 49 tables, and its date is never less than 12 days old.' && (await p.getAttribute('#ladder .rowg[data-k="liverpool"]', 'aria-pressed')) === 'true' && (await p.getAttribute('#ladder .rowg[data-k="oregon"]', 'aria-pressed')) === 'false', tag + 'a tap on Liverpool speaks of Liverpool');
      must((await top('pic-box')) === t0, tag + 'nothing below the ladder moves when another place is chosen');
      await p.focus('#ladder .rowg[data-k="rome"]'); await p.keyboard.press('Enter'); must((await txt('say-place')).startsWith('Rome: a later date first appeared ') && (await txt('say-place')).includes('27 days old in the middle case'), tag + 'the ladder answers the keyboard');
      const pics = await p.evaluate(() => ['pic-box', 'pic-table'].map(i => { const e = document.getElementById(i); return [e.complete, e.naturalWidth, e.alt.length]; }));
      must(pics[0][0] && pics[0][1] === 600 && pics[1][0] && pics[1][1] === 640 && pics[0][2] > 40 && pics[1][2] > 40, tag + 'the two pictures are there, with words for those who cannot see them');
      body = await p.evaluate(() => document.body.innerText);
      must(!/24 days old|The best morning|The box is behind/.test(body) && /Guess, and you can go through the year morning by morning: 311 of them, for the paper did not come out on Sundays\./.test(body), tag + 'nothing of the second answer before the second guess');
      const g2 = await p.$$eval('#guess2 button', bs => bs.map(x => x.textContent)); must(g2.join('|') === 'About a week|About two weeks|Three to four weeks|More than six weeks', tag + 'four answers to the second question');
      // ---- the second guess
      await p.click('#guess2 button[data-g="About two weeks"]'); await p.waitForTimeout(150);
      const v2 = await txt('verdict2');
      must(v2.startsWith('✗ You said about two weeks. It was three to four weeks.') && v2.includes('On the middle morning of the year the latest news from Liverpool was 24 days old, or a little less: the box was sometimes behind the paper’s own news pages.') && v2.includes('The best morning: 14 days. The worst I found: 46 days.') && v2.endsWith('The box above, of 10 March, is from an older morning than most.'), tag + 'the second verdict: 24 days, best 14, worst 46 (first_printed.py)');
      must(await p.evaluate(() => !document.getElementById('part2').hidden && document.getElementById('locked2').hidden && document.getElementById('guess2').hidden), tag + 'the second guess opens the year');
      const paths = await p.$$eval('#saw path[id]', ps => ps.map(x => [x.id, x.getAttribute('d').split('L').length, x.getAttribute('d')]));
      must(paths.length === 3 && paths.every(x => x[1] === 311) && paths.map(x => x[0]).join() === 'line-no,line-box,line-known' && paths[1][2] !== paths[2][2], tag + 'three lines through 311 mornings; the box’s is not the known one');
      must((await p.evaluate(() => +document.getElementById('day').max)) === 310 && (await p.evaluate(() => +document.getElementById('day').value)) === (await idx('1846-02-19')), tag + 'the slider opens on 19 February');
      must((await txt('say-day')) === 'Thursday, 19 February 1846. The box: London Jan. 3, Havre Jan. 2, Liverpool Jan. 4, New-Orleans Feb. 9. Its latest Liverpool date is 46 days old. New Orleans: 10 days.' && (await txt('say-event')).startsWith('The oldest morning I found'), tag + '19 February as the readers read its box');
      const s0 = await top('saw'), h0 = await p.evaluate(() => Math.round([...document.querySelectorAll('h2')].find(x => /wires/.test(x.textContent)).getBoundingClientRect().top + window.scrollY));
      await setRange('day', await idx('1846-07-18'));
      must((await txt('say-day')) === 'Saturday, 18 July 1846. The box: London July 3, Havre July 1, Liverpool July 4, New-Orleans July 10. Its latest Liverpool date is 14 days old. New Orleans: 8 days.' && (await txt('say-event')).includes('“BY ELECTRIC TELEGRAPH”') && (await txt('day-out')) === 'July 18', tag + '18 July: fourteen days, by electric telegraph');
      const mk = await p.evaluate(() => { const A = window.NEWS, i = A.index('1846-07-18'), m = document.getElementById('mark2'); return [Math.abs(+m.getAttribute('x1') - A.x2(A.DATA.box.d[i])), Math.abs(+document.getElementById('dot-known').getAttribute('cy') - A.y2(14)), Math.abs(+document.getElementById('dot-no').getAttribute('cy') - A.y2(8))]; });
      must(mk.every(x => x < 0.01), tag + 'the mark and the two dots stand on that morning at 14 and 8 days');
      await setRange('day', await idx('1846-02-20'));
      must((await txt('say-day')) === 'Friday, 20 February 1846. The box: London Jan. 3, Havre Jan. 2, Liverpool Jan. 4, New-Orleans Feb. 11. The box is behind: Liverpool news to Feb. 4 is already in print, 16 days old. New Orleans: 9 days.' && (await txt('say-event')) === '', tag + '20 February: the box behind, the Cambria’s news 16 days old');
      const h1 = await p.evaluate(() => Math.round([...document.querySelectorAll('h2')].find(x => /wires/.test(x.textContent)).getBoundingClientRect().top + window.scrollY));
      must((await top('saw')) === s0 && h1 === h0, tag + 'nothing moves when the morning changes, with or without a note');
      const box = await p.evaluate(() => { const r = document.getElementById('saw').getBoundingClientRect(), A = window.NEWS; return [r.left + r.width * A.x2(A.DATA.box.d[A.index('1846-11-17')]) / A.W, r.top + r.height / 2]; });
      await p.mouse.click(box[0], box[1]); await p.waitForTimeout(80);
      must((await txt('say-day')).startsWith('Tuesday, 17 November 1846.') && (await txt('say-day')).includes('Liverpool news to Oct. 31 is already in print, 17 days old') && (await txt('say-event')).includes('Great Western'), tag + 'a tap on the chart goes to that morning (17 November, the Great Western)');
      must((await p.$$eval('#notes button', bs => bs.map(x => x.getAttribute('aria-pressed')).join())) === 'false,false,false,false,false,true', tag + 'on 17 November the last note’s button is the one marked');
      const nb = await p.$$eval('#notes button', bs => bs.map(x => [x.textContent, x.getBoundingClientRect().height, x.getBoundingClientRect().right]));
      must(nb.map(x => x[0]).join('|') === 'Jan 24|Feb 19|May 5|July 18|July 27|Nov 17' && nb.every(x => x[1] >= 44 && x[2] <= w) && (await p.$$eval('#saw .tick-note', x => x.length)) === 6, tag + 'six mornings with a note: six buttons, each a finger high, and six marks on the chart’s foot');
      await p.click('#notes button:nth-of-type(3)'); await p.waitForTimeout(80);
      must((await txt('say-day')) === 'Tuesday, 5 May 1846. The box: London April 18, Havre April 17, Liverpool April 19, New-Orleans May 6. Its latest Liverpool date is 16 days old. Its New-Orleans date is after the paper’s own: a slip.' && (await txt('say-event')) === 'The orange line dips here: the box gives New Orleans “May 6” in the paper of 5 May.' && (await p.evaluate(() => +document.getElementById('day').value)) === (await idx('1846-05-05')) && (await txt('day-out')) === 'May 5' && (await p.$$eval('#notes button', bs => bs.map(x => x.getAttribute('aria-pressed')).join())) === 'false,false,true,false,false,false', tag + 'a note’s button goes to its morning (5 May, where the New Orleans line dips) and is the one marked');
      must((await top('saw')) === s0 && (await p.evaluate(() => Math.round([...document.querySelectorAll('h2')].find(x => /wires/.test(x.textContent)).getBoundingClientRect().top + window.scrollY))) === h0, tag + 'nothing moves when a note’s button is pressed');
      // ---- the long view
      const pl = await p.$$eval('#places3 button', bs => bs.map(x => [x.textContent, x.getAttribute('aria-pressed')])); must(pl.map(x => x.join(':')).join() === 'England:true,San Francisco:false,New Orleans:false', tag + 'three places for the long view, England first');
      must((await txt('say-year')) === '1866: 17 dated items from England. The middle one is 4 days old; 7 of the 17 are at most two days old, and 7 are a week old or more.' && (await txt('say-event3')).includes('two to four days old'), tag + '1866 as looks2.out has it');
      const d0 = await p.$$eval('#long circle.dot', x => x.length); await setRange('yr', 1905);
      must((await txt('say-year')) === '1905: 18 dated items from England. The middle one is 1 day old; all 18 are at most two days old.' && (await txt('say-event3')) === '' && (await txt('yr-out')) === '1905', tag + 'the year slider speaks of its year (England in 1905, worked apart from the table)');
      await p.click('#places3 button[data-k="SF"]'); await p.waitForTimeout(80); const d1 = await p.$$eval('#long circle.dot', x => x.length);
      must(d0 > 150 && d1 > 20 && d1 < d0 && (await p.getAttribute('#places3 button[data-k="SF"]', 'aria-pressed')) === 'true' && (await txt('say-year')).includes('San Francisco'), tag + 'another place redraws the dots and the sentence');
      await setRange('yr', 1862); must((await txt('say-year')) === '1862: nothing dated from San Francisco in the issues read.', tag + 'a year with nothing says so');
      // ---- the folds
      const folds = await p.$$eval('#more details', ds => ds.map(d => d.id)); must(W.folds.every(f => folds.includes(f)) && folds.length === 10 && /In the parts below, “the machine” is the Library of Congress’s reading of the print into text;/.test(await txt('gloss')), tag + 'ten folds under the working parts, and before them what three of their words mean');
      const moreText = await p.evaluate(() => document.getElementById('more').textContent); must(Object.values(W.first).every(s => moreText.includes(s)), tag + 'each fold begins as the write-up’s section does');
      must((await p.$$eval('#t-places tr', r => r.length)) === W.places + 1 && (await p.$eval('#whole a', a => a.getAttribute('href'))) === 'README.md', tag + 'the list has all ' + W.places + ' places; the write-up is linked');
      await p.click('#f-sealed summary'); must(await p.evaluate(() => document.getElementById('f-sealed').open && document.documentElement.scrollWidth <= window.innerWidth), tag + 'a fold with a table opens without widening the page');
      const fill = await p.$eval('#ladder .bar', e => getComputedStyle(e).fill); must(fill === (scheme === 'dark' ? 'rgb(57, 135, 229)' : 'rgb(42, 120, 214)'), tag + 'the bars wear the colour chosen for this light');
      must(errs.length === 0, tag + 'no error in the console (' + errs.join(' | ') + ')');
      if (out && scheme === 'light') await p.screenshot({ path: out + '/test-' + w + '.png', fullPage: true });
    } catch (e) { must(false, tag + 'the test stopped: ' + String(e).split('\n')[0]); }
    await c.close();
  }
  await b.close(); console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})();
