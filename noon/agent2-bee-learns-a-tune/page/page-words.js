// node page-words.js PAGE.html > ../page-words.txt : every word the page can show a visitor, for a reader of words: its description, its fixed
// text (tags taken away), and what the page says of every trip of the seven real bees and of model bee number 1 (by the page's own core).
const fs = require('fs'); const path = require('path'); const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/'; const B = require(U + 'page/core.js');
const DATA = JSON.parse(fs.readFileSync(U + 'page/data.js', 'utf8').replace(/^const DATA = /, '').replace(/;\s*$/, ''));
// the page's model bee: the first paper's recipe for this field, its tie shared (the same start as page-script.js takes)
const D = B.dist(B.pentagon()), S = B.shortestRound(D), T0 = B.startShare(D);
let t = fs.readFileSync(file, 'utf8'); const desc = /<meta name="description" content="([^"]*)"/.exec(t)[1];
t = t.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>|<head>[\s\S]*?<\/head>/g, ' ').replace(/<(p|h1|h2|li|tr|summary|details|div)[^>]*>/g, '\n').replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const out = ['THE PAGE\'S DESCRIPTION (shown by a search engine or when the page is shared):', desc, '', 'THE PAGE\'S FIXED WORDS, from top to bottom (the folded parts follow the heading "More, and how this was made"):', t, ''];
// of each bee: the heading, what the lead says of her when she is chosen, what stands under the bars, then every trip as the page says it
const sayBee = (name, k, trips, model) => { const best = trips.filter(x => B.isShortest(x, S)).length; out.push(name + ': ' + trips.length + ' trips; shortest rounds ' + best); out.push('  AT THE TOP: ' + B.sayLead(trips, S, model)); out.push('  UNDER THE BARS: ' + B.sayBee(k, trips, S, model, 1000)); trips.forEach((x, i) => out.push('  ' + B.say(x, i + 1, trips.length, S, model))); out.push(''); };
out.push('WHAT THE PAGE SAYS OF EVERY TRIP (one is shown at a time):');
for (const k of DATA.order) sayBee('REAL BEE ' + k, +k, DATA.real[k].map(s => B.realTrip(s, D)), false);
const M1 = B.bee(1, D, T0, 40);
// the recipe sends a bee from the nest to flower 1 or flower 5 only: a trip that begins elsewhere is another model's
if (!M1.every(x => B.flowers(x.route).length === 0 || [1, 5].includes(B.flowers(x.route)[0]))) throw new Error('the model bee of this list is not the page\'s: a trip begins at a flower other than 1 and 5');
sayBee('MODEL BEE NUMBER 1 (the first that the button brings)', 1, M1, true);
process.stdout.write(out.join('\n') + '\n');
