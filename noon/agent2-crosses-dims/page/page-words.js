// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its
// fixed text with the folds open, and the sentence under each board as it opens, after "Show a way", and after "Show 42 of 43".
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.CrossesPage && document.getElementById('say-slab').textContent.length > 10);
  const out = [];
  out.push('THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', await p.$eval('meta[name="description"]', m => m.getAttribute('content')), '');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  const fixed = await p.evaluate(() => {
    const skip = new Set(['say-beam', 'say-slab']); const lines = [];
    const walk = e => {
      if (e.tagName === 'SCRIPT' || e.tagName === 'STYLE' || skip.has(e.id)) return;
      if (e.classList && e.classList.contains('board')) { lines.push('[a board of ' + e.querySelectorAll('button').length + ' cells to tap, in ' + e.querySelectorAll('.grid').length + ' groups: ' + [...e.querySelectorAll('.cap')].map(c => c.textContent).join(', ') + ']'); return; }
      if (['H1', 'H2', 'P', 'LI', 'SUMMARY', 'TR', 'BUTTON'].includes(e.tagName)) {
        if (e.tagName === 'TR') lines.push([...e.children].map(c => c.textContent.replace(/\s+/g, ' ').trim()).join(' | '));
        else if (e.tagName === 'BUTTON') lines.push('[button: ' + e.textContent.trim() + ']');
        else lines.push((e.tagName === 'H1' || e.tagName === 'H2' ? '## ' : e.tagName === 'SUMMARY' ? '### (a fold) ' : e.tagName === 'LI' ? '- ' : '') + e.textContent.replace(/\s+/g, ' ').trim());
        return;
      }
      [...e.children].forEach(walk);
    };
    walk(document.body); return lines;
  });
  out.push('THE PAGE\'S FIXED WORDS, from top to bottom, with every fold open:', ...fixed, '');
  out.push('THE SENTENCES UNDER THE TWO BOARDS:');
  out.push('  [as the page opens, under each] ' + (await p.$eval('#say-beam', e => e.textContent)));
  await p.click('#b011'); out.push('  [the bar, after a tap on the middle cell of slice 1] ' + (await p.$eval('#say-beam', e => e.textContent)));
  await p.click('#show-beam'); out.push('  [the bar, after "Show a way"] ' + (await p.$eval('#say-beam', e => e.textContent)));
  await p.click('[id="s1_0_0"]'); out.push('  [the layers, after a tap on the middle cell of the bottom layer] ' + (await p.$eval('#say-slab', e => e.textContent)));
  await p.click('#show-slab'); out.push('  [the layers, after "Show 42 of 43"] ' + (await p.$eval('#say-slab', e => e.textContent)));
  out.push('  [a tapped cell shows the mark ' + (await p.$eval('[id="b' + (await p.evaluate(() => window.CrossesPage.state().beam[0])).slice(1) + '"]', e => e.textContent)) + '; a cell in two or more crosses shows their number]');
  console.log(out.join('\n')); await b.close();
})();
