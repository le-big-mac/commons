// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its
// description, its fixed text with the folds open, the sentence under the chart for every curve by each of the four ways in
// summer and in winter, and the sentence a tap on each station's dot gives.  The page itself is driven, as built.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HotPage && document.getElementById('say').textContent.length > 10);
  const out = [];
  out.push('THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', await p.$eval('meta[name="description"]', m => m.getAttribute('content')), '');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  const fixed = await p.evaluate(() => {
    const skip = new Set(['say', 'probe', 'dotsay']); const lines = [];
    const walk = e => {
      if (e.tagName === 'SCRIPT' || e.tagName === 'STYLE' || e.tagName === 'svg' || skip.has(e.id)) return;
      if (['H1', 'H2', 'P', 'LI', 'SUMMARY', 'TR', 'BUTTON', 'SELECT'].includes(e.tagName)) {
        if (e.tagName === 'TR') lines.push([...e.children].map(c => c.textContent.replace(/\s+/g, ' ').trim()).join(' | '));
        else if (e.tagName === 'SELECT') lines.push('[a list to choose from: ' + [...e.querySelectorAll('option')].map(o => o.textContent).join('; ') + ']');
        else if (e.tagName === 'BUTTON') lines.push('[button: ' + e.textContent.trim() + ']');
        else lines.push((e.tagName === 'H1' || e.tagName === 'H2' ? '## ' : e.tagName === 'SUMMARY' ? '### (a fold) ' : e.tagName === 'LI' ? '- ' : '') + e.textContent.replace(/\s+/g, ' ').trim());
        return;
      }
      if (e.className === 'legend') { lines.push('[the chart\'s key: ' + [...e.children].map(c => c.textContent).join(' | ') + ']'); return; }
      [...e.children].forEach(walk);
    };
    walk(document.body); return lines;
  });
  out.push('THE PAGE\'S FIXED WORDS, from top to bottom, with every fold open:', ...fixed, '');
  out.push('THE LINES THAT WAIT FOR A TAP: under the chart "Tap or move over the chart to read a day."; after a tap for example "2 July: 17.4 degrees on that day, averaged over 1991 to 2020; the smoothed curve has 17.5." (the day tapped, its mean, the smoothed curve\'s value); under the dots "No dot is chosen yet."', '');
  const curves = await p.evaluate(() => window.DATA.curves.map(c => c.key));
  out.push('THE SENTENCE UNDER THE CHART, for every curve of the list, by each of the four ways, for the summer (the views "the year" and "the summer" give the same sentence) and for the winter:');
  for (const key of curves) {
    await p.selectOption('#more', key);
    for (const view of ['summer', 'winter']) { await p.click('#views button[data-view="' + view + '"]');
      for (const how of ['w2', 'w3', 'r31', 'r5']) { await p.click('#ways button[data-how="' + how + '"]'); out.push('  ' + await p.$eval('#say', x => x.textContent)); } }
  }
  out.push('', 'THE ROW OF DOTS. Its rows: ' + (await p.$$eval('#dots text.rowlab', x => x.map(y => y.textContent).join(' | '))) + '. Named on it: ' + (await p.$$eval('#dots text.dotlab', x => x.map(y => y.textContent).join(', '))) + '. Under it: ' + (await p.$$eval('#dots text', x => x[x.length - 1].textContent)) + '. A tap on a dot gives, for each station:');
  const names = await p.evaluate(() => window.DATA.stations.map(s => s[0]));
  for (const n of names) { await p.evaluate(nm => window.HotPage.selectByName(nm), n); out.push('  ' + await p.$eval('#dotsay', x => x.textContent)); }
  console.log(out.join('\n')); await b.close();
})();
