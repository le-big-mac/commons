// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its
// fixed text (tags taken away), what it says after each guess of the ten, the score's sentence, and what each of the 68 names opens
// (by the page's own core and the page's own data, taken out of the BUILT page).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const L = require(U + 'page/core.js');
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1];
// the data as the built page carries them, not as a file beside it has them
const m = /const DATA = (\{.*?\});\n/s.exec(t); if (!m) throw new Error('no data in the built page'); const D = JSON.parse(m[1]);
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|h3|li|tr|summary|details|div|button)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE PAGE\'S FIXED WORDS, from top to bottom (the part from "All 68" to the note under the groups is shown after the game; the folded parts follow the heading "More, and how this was made"):', t, '',
  'THE TEN OF THE GAME, in the order shown, and what the page says after each answer:'];
D.game.forEach((id, k) => { const it = L.byId(D, id); out.push((k + 1) + ' of ' + D.game.length + ': “' + it.q + '” ' + it.by, '   after “Yes, word for word”: ' + L.judge(it, 'yes').text, '   after “No”: ' + L.judge(it, 'no').text); });
out.push('', 'AFTER THE TENTH (for a visitor who had, say, 6 right):', L.sayScore(D, 6), '', 'THE SENTENCES OVER ALL 68:', L.sayAll(D), L.sayRests(D), '', 'THE GROUPS, THE LINE UNDER EACH HEADING, AND WHAT EACH NAME OPENS (one is open at a time, or all at once by a button):');
const c = L.counts(D);
D.groups.forEach((g, k) => { out.push(g + ': ' + c.groups[k], '  (' + D.gloss[k] + ')'); D.items.filter(it => it.g === k).forEach(it => { const s = L.tell(it); out.push('  [' + it.chip + (D.game.includes(it.id) ? ', one of the ten: it carries “you ✓” or “you ✗” after the game' : '') + '] “' + it.q + '” ' + it.by + ' :: ' + s.head + ' ' + s.body + (it.href ? ' (link: ' + it.more + ')' : '')); }); });
process.stdout.write(out.join('\n') + '\n');
