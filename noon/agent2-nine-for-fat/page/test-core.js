// node test-core.js PAGE-DATA.json : the core held against other arithmetic and against the table's rows as handed in
const fs = require('fs'); const src = fs.readFileSync(__dirname + '/core.js', 'utf8'); const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const mod = { exports: {} }; new Function('module', src.replace('/*DATA*/null/*END*/', JSON.stringify(data)))(mod); const A = mod.exports.ATWATER;
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('DIFFERENT: ' + what); } };
must(A.DATA.foods.length >= 30 && A.DATA.rows.length >= 15, 'the list has thirty foods or more and the picture fifteen rows or more');
for (const f of A.DATA.foods) {
  const s = 4 * f.p + 9 * f.f + 4 * f.c, d = Math.round(100 * (s - f.table) / f.table);
  must(Math.abs(A.sum(f) - s) < 1e-9 && A.off(f) === d, 'the sum and its distance for ' + f.name);
  must(A.food(f.name) === f && f.table > 0 && f.p >= 0 && f.f >= 0 && f.c >= 0 && f.p + f.f + f.c <= 100.5, 'the food ' + f.name + ' is found by its name and its grams are possible');
  const a = A.sayIn(f), b = A.saySum(f), c = A.sayGap(f);
  must(/^In 100 grams: [\d.]+ g of protein, [\d.]+ g of fat, [\d.]+ g of carbohydrate\.$/.test(a) && !/\.0 g|\.\d{3}/.test(a), 'the first line for ' + f.name);
  { const m = b.match(/^4 × ([\d.]+) \+ 9 × ([\d.]+) \+ 4 × ([\d.]+) = ([\d.]+) calories\.$/); must(!!m && Math.abs(4 * +m[1] + 9 * +m[2] + 4 * +m[3] - +m[4]) <= 0.051, 'the sum can be done again from the grams the line shows, for ' + f.name + ': ' + b); }
  must(b.endsWith(' = ' + (Math.round(10 * s) / 10) + ' calories.') && b.startsWith('4 × ') && !/NaN|undefined/.test(b), 'the sum\'s line for ' + f.name);
  must((f.factors ? c.startsWith('The food table uses ' + f.factors.join(', ').replace(/, ([^,]+)$/, ' and $1') + ' in place of 4, 9 and 4, and says ' + Math.round(f.table) + '. ') : c.startsWith('The food table says ' + Math.round(f.table) + '. ')) && (d === 0 ? c.includes('The two agree.') : c.includes('The sum is ' + Math.abs(d) + ' per cent ' + (d > 0 ? 'higher.' : 'lower.'))), 'the line on the gap for ' + f.name + ': ' + c);
  must(f.factors === null || (f.factors.length === 3 && f.factors.every(x => x >= 0 && x <= 9.1)), 'the factors of ' + f.name + ' are three possible numbers, or none');
}
must(new Set(A.DATA.foods.map(f => f.name)).size === A.DATA.foods.length, 'no food is in the list twice');
must(A.GUESS.every(g => A.food(g)) && !A.food(A.BLANK) && A.LABEL.length === 2, 'the four foods of the question are in the list, and the word shown before the guess is no food');
const offs = A.GUESS.map(g => Math.abs(A.off(A.food(g)))).sort((x, y) => y - x);
must(A.answer() === 'Cocoa powder' && offs[0] >= 3 * offs[1] && offs[0] >= 50, 'the answer is cocoa powder, and by a wide margin (' + offs.join(', ') + ')');
for (const g of A.GUESS) { const v = A.verdict(g), a = A.food('Cocoa powder');
  must((g === 'Cocoa powder') === v.startsWith('✓') && (g !== 'Cocoa powder') === v.startsWith('✗') && v.includes('the sum says ' + Math.round(A.sum(a)) + ' calories in 100 grams, the food table ' + Math.round(a.table) + '.'), 'the verdict for ' + g);
  if (g !== 'Cocoa powder') must(v.includes('You said ' + g.replace(', raw', '').toLowerCase() + ' (sum ' + Math.round(A.sum(A.food(g))) + ', table ' + Math.round(A.food(g).table) + ')'), 'the verdict names the pick and its two figures: ' + v); }
let prev = -Infinity;
for (const r of A.DATA.rows) {
  must(r.n >= 30 && r.ways['4'].median >= prev, 'the rows stand in the order of the plain sum\'s middles (' + r.name + ')'); prev = r.ways['4'].median;
  for (const w of A.WAYS) { const q = r.ways[w];
    must(q.p10 <= q.median && q.median <= q.p90 && q.p10 >= A.X0 && q.p90 <= A.X1 && A.x(q.p10) >= 0 && A.x(q.p90) <= 1, 'the row ' + r.name + ', fibre at ' + w + ', is in order and inside the picture (' + q.p10 + ' to ' + q.p90 + ')');
    const s = A.sayRow(r, w); must(s.startsWith(r.name + ': ' + r.n + ' foods.') && !/NaN|undefined|-\d/.test(s) && s.endsWith('.'), 'the sentence for the row ' + r.name + ', fibre at ' + w); }
  must(r.ways['4'].median >= r.ways['2'].median - 1e-9 && r.ways['2'].median >= r.ways['0'].median - 1e-9, 'counting fibre for less never raises a row\'s middle (' + r.name + ')');
}
for (const w of A.WAYS) { const a = A.DATA.all[w], s = A.sayAll(w), wi = Math.floor(a.within5 + 0.5), ov = Math.floor(a.over5 + 0.5);
  must(Math.abs(a.within5 + a.over5 + a.under5 - 100) < 0.01 && a.under5 > 0 && 100 - wi - ov >= 1, 'the three shares for fibre at ' + w + ' add up to 100 in the data, and something is left for "the rest" (' + [a.within5, a.over5, a.under5] + ')');
  must(s === A.WAY_SAY[w] + ', the sum comes within a twentieth of the table\u2019s figure for ' + wi + ' of every 100 of these foods. It is higher than that for ' + ov + ' and lower for the rest.' && !!A.WAY_NAME[w], 'the sentence over all foods, fibre at ' + w + ': ' + s); }
must(A.half(28.493) === 28 && A.half(28.5) === 29 && A.half(66.588) === 67 && A.half(11.497) === 11, 'a share is rounded once, halves up');
for (const f of A.DATA.foods) { const s = A.sayFibre(f), x = Math.min(f.fibre || 0, f.c);
  must((f.fibre >= 0.5) === (s !== '') && Math.abs(A.fib(f, 4) - A.sum(f)) < 1e-9 && Math.abs(A.fib(f, 0) - (4 * f.p + 9 * f.f + 4 * (f.c - x))) < 1e-9 && Math.abs(A.fib(f, 2) - (A.fib(f, 0) + 2 * x)) < 1e-9, 'the sums with the fibre at 2 and left out, for ' + f.name);
  if (s) must(s.includes(' g is fibre. With the fibre counted at 2 calories a gram the sum is ' + (Math.round(10 * A.fib(f, 2)) / 10) + '; with the fibre left out, ' + (Math.round(10 * A.fib(f, 0)) / 10) + '.') && A.fib(f, 0) <= A.fib(f, 2) && A.fib(f, 2) <= A.sum(f), 'the line on fibre for ' + f.name); }
{ const co = A.food('Cocoa powder'); must([4, 2, 0].every(w => A.GUESS.every(g => Math.abs(A.fib(A.food(g), w) / A.food(g).table - 1) <= Math.abs(A.fib(co, w) / co.table - 1) + 1e-12)), 'cocoa powder is the answer whichever way the fibre is counted'); }
must(Math.abs(A.x(1) - 0.5) < 1e-9 && A.x(0.5) === 0 && A.x(2) === 1, 'the picture\'s scale: the table\'s own figure stands half way across');
must(A.pct(1.004) === 'level with the table' && A.pct(1.153) === '15 per cent higher' && A.pct(0.954) === '5 per cent lower', 'the words for a distance');
console.log('TEST OF THE CORE: ' + n + ' cases, ' + bad + ' different'); process.exit(bad ? 1 : 0);
