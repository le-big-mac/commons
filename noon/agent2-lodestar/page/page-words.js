// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its
// fixed text (tags taken away), what it says of each of the eight positions under each of its five years, and of each book (by the
// page's own core and the page's own data, taken out of the BUILT page).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const L = require(U + 'page/core.js');
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1];
// the data as the built page carries them, not as a file beside it has them
const m = /const DATA = (\{.*?\});\n/s.exec(t); if (!m) throw new Error('no data in the built page'); const D = JSON.parse(m[1]);
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE PAGE\'S FIXED WORDS, from top to bottom (the folded parts follow the heading "More, and how this was made"):', t, '', 'WHAT THE PAGE SAYS OF EVERY POSITION UNDER EVERY YEAR (one is shown at a time):'];
for (const y of D.years) { out.push('THE SKY OF ' + y + ': ' + L.sayYear(D, y)); for (let k = 0; k < 8; k++) out.push('  ' + L.sayPos(D, k, y)); }
out.push('', 'WHAT THE PAGE SAYS OF EVERY BOOK (one is shown at a time):'); for (const b of D.books) out.push('  ' + L.sayBook(b));
process.stdout.write(out.join('\n') + '\n');
