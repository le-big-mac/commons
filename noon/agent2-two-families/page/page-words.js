// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its
// description, its fixed text with the folds open, what is written on the two charts, the sentence under the first chart for a
// list of widths (it has one for each of the 5,997 widths; they are made by one rule), and the sentence under the second chart
// for every bin.  The page itself is driven, as built.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10);
  const out = [];
  out.push('THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', await p.$eval('meta[name="description"]', m => m.getAttribute('content')), '');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  const fixed = await p.evaluate(() => {
    const skip = new Set(['say', 'spreadsay']); const lines = [];
    const walk = e => {
      if (e.tagName === 'SCRIPT' || e.tagName === 'STYLE' || e.tagName === 'svg' || skip.has(e.id)) return;
      if (['H1', 'H2', 'P', 'LI', 'SUMMARY', 'TR', 'BUTTON', 'INPUT', 'PRE'].includes(e.tagName)) {
        if (e.tagName === 'TR') lines.push([...e.children].map(c => c.textContent.replace(/\s+/g, ' ').trim()).join(' | '));
        else if (e.tagName === 'INPUT') lines.push('[a box to type a width into; it opens on ' + e.value + ']');
        else if (e.tagName === 'BUTTON') lines.push('[button: ' + e.textContent.trim() + (e.getAttribute('aria-label') ? ' (read out as: ' + e.getAttribute('aria-label') + ')' : '') + ']');
        else if (e.tagName === 'PRE') lines.push(e.textContent);
        else lines.push((e.tagName === 'H1' || e.tagName === 'H2' ? '## ' : e.tagName === 'SUMMARY' ? '### (a fold) ' : e.tagName === 'LI' ? '- ' : '') + e.textContent.replace(/\s+/g, ' ').trim());
        return;
      }
      if (e.className === 'legend') { lines.push('[the chart\'s key: ' + [...e.children].map(c => c.textContent).join(' | ') + ']'); return; }
      [...e.children].forEach(walk);
    };
    walk(document.body); return lines;
  });
  out.push('THE PAGE\'S FIXED WORDS, from top to bottom, with every fold open:', ...fixed, '');
  out.push('WRITTEN ON THE FIRST CHART: ' + (await p.$$eval('#dots text', x => x.map(y => y.textContent).join(' | '))));
  out.push('WRITTEN ON THE DRAWING OF THE BAR (for the width the page opens on): ' + (await p.$$eval('#bar text', x => x.map(y => y.textContent).join(' | '))));
  out.push('WRITTEN ON THE SECOND CHART: ' + (await p.$$eval('#spread text', x => x.map(y => y.textContent).join(' | '))));
  out.push('WRITTEN ON THE DRAWING OF THE THREE PIECES: ' + (await p.$$eval('#pieces text', x => x.map(y => y.textContent).join(' | '))), '');
  out.push('THE SENTENCE UNDER THE FIRST CHART, for some widths (every width from 4 to 6,000 has one, made by the same rule):');
  for (const a of [4, 5, 9, 17, 26, 100, 199, 200, 201, 500, 999, 1000, 1500, 2000, 2500, 2999, 3000, 3001, 3417, 4000, 4096, 5000, 5999, 6000]) out.push('  ' + await p.evaluate(x => window.TwoCore.sentence(window.DATA, x), a));
  out.push('', 'THE SENTENCE UNDER THE SECOND CHART: before a tap "' + (await p.$eval('#spreadsay', x => x.textContent)) + '"; then, for each of its hundred bins:');
  for (let k = 0; k < 100; k++) { await p.evaluate(x => window.TwoPage.bin(x), k); out.push('  ' + await p.$eval('#spreadsay', x => x.textContent)); }
  console.log(out.join('\n')); await b.close();
})();
