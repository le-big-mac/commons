// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: the page's fixed text
// (tags taken away), the three verdicts, and what stands under the charts for every path, air and pair of bodies (made by the page's own core).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const A = require(path.dirname(file) + '/page/core.js');
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1], alt = /alt="([^"]*)"/.exec(t)[1];
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE PICTURE OF THE PRINT, in words for a reader that cannot see it:', alt, '', 'THE PAGE\'S FIXED WORDS, from top to bottom (the part after the three guesses shows only once a guess is made; the folded parts follow the heading "More, and how this was made"):', t, ''];
const first = A.pair('orbit', 60, 600, 'standard'), even = A.pair('orbit', 60, 600, 'even');
out.push('THE THREE VERDICTS (one is shown, by the guess):'); for (const g of A.Q1) out.push(A.verdict1(g, first));
out.push('', 'UNDER THE FIRST CHART:', A.sayBody('the light capsule', first[0], 'standard'), A.sayBody('the heavy capsule', first[1], 'standard'));
out.push('', 'THE TWO SUMS IN THE PARAGRAPH UNDER THE PRINT:', A.g2(even[0].peak) + ' g for the light capsule and ' + A.g2(even[1].peak) + ' g for the heavy one', A.degC(A.airT('standard', first[0].hPeak)) + ' °C against ' + A.degC(A.airT('standard', first[1].hPeak)) + ' °C');
out.push('', 'THE BUTTONS OF "LET THEM FALL YOURSELF": the path: ' + A.PATHS.map(P => P.name).join(' / ') + '; each body: ' + A.BODIES.map(B => B.toLocaleString('en-US')).join(' / ') + '; the air: ' + A.AIRS.map(a => a.name).join(' / ') + '; three falls worth seeing: ' + A.SEE.map(s => s[4]).join(' / '));
out.push('', 'UNDER THE SECOND CHART, for every path and air: a line for each body, then the sentence for each pair (first body, second body):');
for (const P of A.PATHS) for (const a of A.AIRS) { out.push('', 'Falling ' + P.say + ', ' + a.say + ':'); const r = {};
  for (const B of A.BODIES) { r[B] = A.fly(P.v, P.angle, B, { rho: A.air(a.key), keep: true }); out.push('  ' + A.sayBody('the body of ' + B.toLocaleString('en-US'), r[B], a.key) + (A.sayEnd(B, r[B]) ? '  [' + A.sayEnd(B, r[B]) + ']' : '')); }
  for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) out.push('  ' + A.BODIES[i].toLocaleString('en-US') + ' and ' + A.BODIES[j].toLocaleString('en-US') + ': ' + A.sayDiff(A.BODIES[i], A.BODIES[j], [r[A.BODIES[i]], r[A.BODIES[j]]])); }
out.push('', 'A FINGER ON A CHART, three examples (first chart, at 80, 50 and 20 km):'); for (const h of [80, 50, 20]) out.push('  ' + A.sayAt(h, ['the light capsule', 'the heavy capsule'], first, 'standard'));
process.stdout.write(out.join('\n') + '\n');
