// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its
// fixed text (tags taken away), what the bar says for each size (the winning first bites and the lines of a game), and, for every
// number of rows of the picture, its line of counts and what a tap on each bar with more than one winning bite reads.
const fs = require('fs'); const path = require('path'); const vm = require('vm');
const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const C = require(U + 'page/core.js');
const sandbox = {}; vm.runInNewContext(fs.readFileSync(U + 'page/data.js', 'utf8') + '\nthis.DATA = DATA;', sandbox); const DATA = sandbox.DATA;
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1];
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div|button)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '')
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#8217;/g, '’').replace(/&#8220;/g, '“').replace(/&#8221;/g, '”').replace(/&#9664;/g, '(left arrow)').replace(/&#9654;/g, '(right arrow)').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const where = (i, j) => 'row ' + (i + 1) + ', column ' + (j + 1);
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '',
  'THE PAGE\'S FIXED WORDS, from top to bottom (the folded parts follow the heading "More, and how this was made"):', t, '',
  'THE BAR. Under it, before a bite: Your bite: tap any square but the poison. It takes that square and everything to its right and below.',
  'After the visitor\'s first bite, one of: You bit at row R, column C: a winning first bite. Play well from here and the page cannot escape. | You bit at row R, column C: not a winning first bite. From here the page can win whatever you do.',
  'After a later bite, You bit at row R, column C. and one of: You are winning. | That let the page in: now it can win. | The page is still winning.',
  'Then: The page bites... and after it: The page bit at row R, column C. Your bite.',
  'A tap on the poison: That is the poisoned square. Take any other: it is yours only when nothing else is left.',
  'At the end, one of: Only the poison is left, and the page must take it. You win. | The page bit at row R, column C. Only the poison is left, and you must take it. The page wins.',
  'The small drawing under "Why not two": the bar of 8 rows by 10 columns with the poison and its two winning first bites marked (row 4, column 9 and row 5, column 6).',
  '', 'THE BUTTON "Show the winning first bites", for each size of bar:'];
for (const [a, b] of [[3, 5], [4, 7], [5, 8], [6, 13], [8, 10]]) {
  const box = C.solveBox(a, b), pos = []; for (let i = 0; i < a; i++) pos.push(b);
  const w = C.winningBites(box, pos);
  out.push('  On the ' + a + ' by ' + b + ' bar ' + (w.length === 1 ? 'one first bite wins' : w.length + ' first bites win') + ' out of ' + (a * b - 1) + ': ' + w.map(x => where(x[0], x[1])).join(' and ') + '. Bite there and try to keep winning.');
}
out.push('', 'THE PICTURE OF THE ROWS. A button for each number of rows: ' + Object.keys(DATA.rows).join(' | '),
  'Its key: the one winning first bite | one of two or three (the number stands above the column)', '');
const count = (n, one, many) => n === 1 ? one : n === 2 ? 'two ' + many : n === 3 ? 'three ' + many : n + ' ' + many;
for (const a of Object.keys(DATA.rows).map(Number)) {
  const info = DATA.rows[a], arr = info.bites.split(';').map(s => s.split('/').map(x => x.split(',').map(Number)));
  const per = {}; let multi = 0; arr.forEach(c => { if (c.length > 1) multi++; c.forEach(x => { per[x[0]] = (per[x[0]] || 0) + 1; }); });
  const parts = []; for (let i = 2; i <= a; i++) parts.push('row ' + i + ' on ' + (per[i] || 0));
  out.push(a + ' ROWS. Of the ' + arr.length + ' bars of ' + a + ' rows from ' + info.from + ' to ' + info.to + ' columns, ' + (multi === 0 ? 'every one has exactly one winning first bite' : (arr.length - multi) + ' have exactly one winning first bite and ' + multi + ' have more') + '. Counted in bars, ' + (multi ? 'a winning bite' : 'the winning bite') + ' lies in ' + parts.join(', ') + (multi ? ' (a bar with two is counted in two rows).' : '.'));
  for (const m of DATA.multi) if (m[0] === a) {
    const c = arr[m[1] - info.from], names = c.map(x => 'row ' + x[0] + ', column ' + x[1]);
    out.push('  A tap on the column of ' + m[1] + ': A bar of ' + a + ' rows and ' + m[1] + ' columns: ' + count(c.length, 'one winning first bite', 'winning first bites') + ', at ' + (names.length === 3 ? names[0] + '; ' + names[1] + '; and ' + names[2] : names.join(' and ')) + '.');
  }
}
process.stdout.write(out.join('\n') + '\n');
