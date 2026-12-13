// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its
// fixed text with the folds open, the words of its picture, and the sentence and the bars' words for each of its four buttons.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10);
  const out = [];
  out.push('THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', await p.$eval('meta[name="description"]', m => m.getAttribute('content')), '');
  out.push('THE PICTURE BESIDE THE LEAD, in words for a reader that cannot see it:', await p.$eval('#plate', e => e.getAttribute('alt')), '');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  const fixed = await p.evaluate(() => {
    const skip = new Set(['say']); const lines = [];
    const walk = e => {
      if (e.tagName === 'SCRIPT' || e.tagName === 'STYLE' || e.tagName === 'svg' || e.tagName === 'IMG' || skip.has(e.id)) return;
      if (['H1', 'H2', 'P', 'LI', 'SUMMARY', 'TR', 'BUTTON', 'INPUT', 'LABEL', 'PRE'].includes(e.tagName) || (e.tagName === 'SPAN' && e.className === 'head')) {
        if (e.tagName === 'TR') lines.push([...e.children].map(c => c.textContent.replace(/\s+/g, ' ').trim()).join(' | '));
        else if (e.tagName === 'INPUT') lines.push('[a box to type a figure into; it opens on ' + e.value + ']');
        else if (e.tagName === 'BUTTON') lines.push('[button: ' + e.textContent.trim() + ']');
        else if (e.tagName === 'LABEL') lines.push('[the box below is named: ' + e.textContent.trim() + ']');
        else lines.push((e.tagName === 'H1' || e.tagName === 'H2' ? '## ' : e.tagName === 'SUMMARY' ? '### (a fold) ' : e.tagName === 'LI' ? '- ' : '') + e.textContent.replace(/\s+/g, ' ').trim());
        return;
      }
      [...e.children].forEach(walk);
    };
    walk(document.body); return lines;
  });
  out.push('THE PAGE\'S FIXED WORDS, from top to bottom, with every fold open:', ...fixed, '');
  out.push('THE SENTENCE UNDER THE BARS, AND THE BARS\' OWN WORDS, for each of the four buttons:');
  for (const k of ['hales', 'hours', 'greatest', 'today']) {
    await p.click('#set-' + k);
    out.push('  [' + (await p.$eval('#set-' + k, e => e.textContent)) + '] ' + (await p.$eval('#say', e => e.textContent)));
    out.push('      on the bars: ' + (await p.$$eval('#bars text', x => x.map(y => y.textContent).join(' | '))));
  }
  console.log(out.join('\n')); await b.close();
})();
