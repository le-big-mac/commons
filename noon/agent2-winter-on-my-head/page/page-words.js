// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, the
// pictures' words, its fixed text (tags taken away), the four answers to a guess, and what every stack of the chart says (by the page's own core).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const L = require(U + 'page/core.js');
const SCANS = JSON.parse(fs.readFileSync(U + 'page/data.js', 'utf8').replace(/^const SCANS = /, '').replace(/;\s*$/, ''));
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1]; const alts = [...t.matchAll(/alt="([^"]*)"/g)].map(m => m[1]);
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE PICTURES OF PRINT (two on the page, two in its folded parts), in words for a reader that cannot see them:'].concat(alts, ['', 'THE LINE AS THE PAGE OPENS, a button for each word:', L.AROUND.join(' | '), '',
  'THE PAGE\'S FIXED WORDS, from top to bottom (what follows "Show me" is shown only after a guess; the folded parts follow the heading "More, and how this was made"):', t, '', 'THE ANSWER TO A GUESS (one is shown):',
  'both words found: ' + L.judge([5, 11]).text, 'one found (for example "but" and "Winter"): ' + L.judge([5, 0]).text, 'neither (for example "Winter" and "is"): ' + L.judge([0, 1]).text, '"Show me": ' + L.judge(null).text, '', 'THE LINE AFTER THE ANSWER:', L.AROUND.map((w, k) => L.WRONG.includes(k) ? '[' + w + ', struck out; under it: ' + L.FRENCH_HAS[k] + ']' : w).join(' '), '',
  'UNDER THE CHART:', L.sayChart(SCANS), '', 'A TAP ON A STACK OF THE CHART, every stack:']);
for (const s of L.stacks(SCANS)) for (const w of ['and', 'but']) if (s[w].length) { const y = L.sayStack(s.d, w, s[w]); out.push('  ' + y.head + ' ' + y.body); }
process.stdout.write(out.join('\n') + '\n');
