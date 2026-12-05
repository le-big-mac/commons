// node test-core.js ../page-data.json : the core against figures reckoned here in another way from numbers.json and the page's data.
const fs = require('fs'), path = require('path');
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), num = JSON.parse(fs.readFileSync(path.join(path.dirname(process.argv[2]), 'numbers.json'), 'utf8'));
const m = { exports: {} }; new Function('module', fs.readFileSync(path.join(__dirname, 'core.js'), 'utf8').replace('/*DATA*/null/*END*/', JSON.stringify(data)))(m); const A = m.exports.COAST;
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('DIFFERENT: ' + what); } };
const th = x => Math.round(x).toLocaleString('en-US');
must(A.fmt(1234567) === '1,234,567' && A.fmt(999) === '999' && A.fmt(15345.4) === '15,345' && A.km(6019) === '6,019 km' && A.km(26.9) === '26.9 km' && A.km(0) === '0 km', 'figures are written with their commas');
must(A.STEPS.every((k, i) => Math.abs(data.rulers[k] - 0.5 * Math.pow(2, i)) < 1e-9) && A.STEPS.length === 11, 'the slider\'s openings are 0.5 km doubled ten times, exactly');
// every country: the page's rounded figures against the measurement's own, the implied opening, the sentences
for (const c of data.countries) {
  const full = num.picks[c.code];
  if (full) for (let k = 0; k < 21; k++) must(Math.abs(c.L[k] - full.L[k]) <= (full.L[k] >= 100 ? 0.5 : 0.05) + 1e-9, c.code + ' at opening ' + k + ': the page has ' + c.L[k] + ', the measurement ' + full.L[k]);
  const imp = num.imp[c.code]; must(typeof imp === 'string' ? c.imp === imp : Math.abs(c.imp - imp) <= (imp < 100 ? 0.05 : 0.5) + 1e-9, c.code + ': the implied opening ' + c.imp + ' against ' + imp);
  const s = A.sayImp(c); must(s.includes(c.name) && (c.imp === 'finer' ? /more than steps of half a kilometre give here/.test(s) : c.imp === 'coarser' ? /less than steps of 512 km give here/.test(s) : s.includes('what steps of ' + (c.imp < 10 ? c.imp.toFixed(1) : th(c.imp)) + ' km give here')), 'the sentence on the implied step of ' + c.code);
  for (const k of A.STEPS) { const t = A.sayPair(c, A.c('ESP'), k); must(c.code === 'ESP' || c.L[k] <= 0 || A.c('ESP').L[k] <= 0 || (t.includes(A.km(c.L[k])) && t.includes(A.km(A.c('ESP').L[k]))), 'the pair sentence of ' + c.code + ' and Spain at ' + k); }
}
must(data.countries.length === num.set_n && num.set_n === 152, 'the page carries the whole set');
// Finland and Spain: the crossing, the verdicts
const f = A.c('FIN'), e = A.c('ESP'), x = A.cross(f, e), want = num.cross['FIN-ESP'];
must(x.length === 1 && want.length === 1 && Math.abs(x[0] - want[0]) < 0.05, 'Finland and Spain cross once, at ' + x[0] + ' km (the figures file: ' + want[0] + ')');
must(f.L[0] > e.L[0] && f.L[14] < e.L[14] && A.STEPS.every(k => (data.rulers[k] < x[0]) === (f.L[k] > e.L[k])), 'Finland is the longer at every opening of the slider under the crossing and Spain at every one over it');
must(num.fin_esp.esp_from === 4 && Math.abs(num.fin_esp.fin_upto - 2.8284) < 1e-3 && data.rulers[5] === 2.8 && data.rulers[6] === 4, 'by the figures file Finland is the longer up to 2.8 km and Spain from 4 km');
for (const p of ['FIN', 'ESP']) { const v = A.verdict(p);
  must(v.startsWith('It depends on how finely you measure. Step round both coasts on a map with a pair of dividers (the two-pointed tool) set 0.5 km apart, and Finland’s comes to ' + th(f.L[0]) + ' km, Spain’s to ' + th(e.L[0]) + ' km. Set them 64 km apart, and Finland’s comes to ' + th(f.L[14]) + ' km, Spain’s to ' + th(e.L[14]) + ' km. You said ') &&
    v.endsWith(p === 'FIN' ? 'You said Finland: right at every step tried from 2.8 km down to 0.5 km, wrong at every one from 4 km up to 512 km.' : 'You said Spain: right at every step tried from 4 km up to 512 km, wrong at every one from 2.8 km down to 0.5 km.'), 'the verdict for ' + p + ': ' + v); }
must(Math.round(x[0]) === 3, 'the crossing rounds to 3 km');
// Great Britain: the sum can be done again from the figures shown; the path has a point for each step
for (const k of A.STEPS) { const w = data.gb.walks[k], s = A.sayGB(k), r = data.rulers[k], tot = Math.round(w.steps * r + w.rem);
  must(s.startsWith('Round Great Britain’s main island: ' + th(w.steps) + ' step') && s.includes(' of ' + r + ' km') && s.includes('a last gap of ' + w.rem.toFixed(1) + ' km make ' + th(tot) + ' km.') && Math.abs(tot - num.gb.walks[k].km) <= 1 && w.steps === num.gb.walks[k].steps, 'Great Britain at ' + r + ' km: ' + s);
  const p = A.path(k); must(k >= 8 ? (p && p.split(' ').length === w.steps + 1 && !/cannot be drawn/.test(s)) : (p === null && /Steps this short cannot be drawn here; the line shown is the walk with steps of 8 km/.test(s)), 'Great Britain\'s path at ' + r + ' km has a point for each step and the start'); }
must(data.gb.walks.every((w, k) => k === 0 || w.steps <= data.gb.walks[k - 1].steps) && data.gb.walks[0].steps * 0.5 < data.gb.raw, 'wider dividers take fewer steps, and the finest walk is shorter than the shoreline itself');
// the pair sentence: times, nothing, the same country
must(A.sayPair(f, e, 14) === 'With steps this long, this shoreline makes Finland’s coast ' + th(f.L[14]) + ' km and Spain’s ' + th(e.L[14]) + ' km: Spain’s is ' + (e.L[14] / f.L[14]).toFixed(1) + ' times Finland’s.', 'the pair sentence at 64 km: ' + A.sayPair(f, e, 14));
const bh = A.c('BHS'); must(bh.L[20] === 0 && /Bahamas has no piece of shore wide enough to step round, and this shoreline makes Spain’s coast /.test(A.sayPair(bh, e, 20)) && /^With steps this long, this shoreline makes Spain’s coast [\d,]+ km\.$/.test(A.sayPair(e, e, 4)), 'a country with nothing at 512 km, and a country against itself');
must(A.times(105, 100) === '1.1' && A.times(104, 100) === null && A.times(2500, 100) === '25' && A.times(999, 100) === '10', 'how many times: ' + [A.times(105, 100), A.times(104, 100), A.times(2500, 100), A.times(999, 100)].join(' '));
must(A.sayLists(f, e) === 'Two published lists: the CIA’s World Factbook prints 1,250 km for Finland and 4,964 km for Spain; the World Resources Institute, 31,119 km and 7,268 km.', 'the lists\' sentence: ' + A.sayLists(f, e));
const bb = A.bar(f, e, 0), b2 = A.bar(f, e, 14); must(bb[0] === 1 && Math.abs(bb[1] - e.L[0] / f.L[0]) < 1e-12 && b2[0] < b2[1] && b2[1] < bb[1], 'the bars are shares of the longer coast at the finest opening');
// the chart
const rows = A.chartRows(); must(rows.length === data.chart.length && rows.length === 26 && rows.every((r, i) => i === 0 || A.chartX(rows[i - 1].imp) <= A.chartX(r.imp)) && rows.filter(r => r.imp === 'finer').length === 6 && rows[rows.length - 1].code === 'BRA', 'the chart has 26 countries in the order of their openings, six of them finer than the data, Brazil last');
must(Math.abs(A.chartX(A.CHART1) - 1) < 1e-12 && A.chartX('finer') === 0 && Math.abs(A.chartX(Math.sqrt(A.CHART0 * A.CHART1)) - 0.5) < 1e-12, 'the chart\'s scale is logarithmic');
for (const r of rows) { const s = A.sayRow(r); must(s.startsWith(r.name + ': the Factbook prints ' + th(r.fb) + ' km, which is ') && (typeof r.imp === 'string' ? /more than steps of half a kilometre give on this shoreline\.$/.test(s) : s.endsWith('what steps of ' + (r.imp < 10 ? r.imp.toFixed(1) : th(r.imp)) + ' km give on this shoreline.')), 'the chart\'s sentence for ' + r.code); }
must(A.c('USA').imp > 70 && A.c('USA').imp < 85 && A.c('ITA').imp < 0.6 && A.c('BRA').imp > 170, 'three implied openings are where the write-up has them');
console.log('TEST OF THE CORE: ' + n + ' cases, ' + bad + ' different'); process.exit(bad ? 1 : 0);
