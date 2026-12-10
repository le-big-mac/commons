// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its fixed
// text (tags taken away), the five answers to a guess, each mountain's views (all years, and each site of its lower station) with their two lines, the key, and what every square of every view says (by the page's own core).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const P = require(U + 'page/core.js');
const DATA = JSON.parse(fs.readFileSync(U + 'page/data.js', 'utf8').replace(/^const DATA = /, '').replace(/;\s*$/, ''));
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1];
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE GUESSES, a button for each:', P.GUESSES.map(g => g.label).join(' | '), '',
  'THE PAGE\'S FIXED WORDS, from top to bottom (what follows the guesses is shown only after a guess; the folded parts follow the heading "More, and how this was made"):', t, '', 'THE ANSWER TO A GUESS (one is shown):'].concat(P.GUESSES.map(g => g.label + ': ' + P.judge(g.v, DATA).text),
  ['', 'THE MOUNTAINS, a button for each: ' + DATA.pairs.map(p => p.top).join(' | '), 'THE KEY UNDER THE PICTURE: Of 100 hours, warmer on top in: ' + P.CLASSES.join(' | '), '']);
for (const p of DATA.pairs) { out.push('THE ' + p.top.toUpperCase() + ' CHOSEN. Under the mountains\' names: ' + p.moved + (p.views.length > 1 ? ' Buttons: ' + p.views.map(v => v.button).join(' | ') : ''));
  for (const v of p.views) { out.push('  VIEW "' + v.button + '". Over the picture: ' + P.sayPair(p, v), '  Under the picture: ' + P.sayGrid(v, DATA), '  A TAP ON A SQUARE, every square (its class in the key in brackets):');
    for (let m = 0; m < 12; m++) for (let h = 0; h < 24; h++) out.push('    ' + P.sayCell(p, v, m, h, DATA) + ' [' + P.CLASSES[P.cls(v.grid[m][h][0], v.grid[m][h][1])] + ']'); }
  out.push(''); }
process.stdout.write(out.join('\n') + '\n');
