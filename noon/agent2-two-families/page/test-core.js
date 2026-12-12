// node test-core.js : the page's own reckoning (core.js on data.js) held against the same things worked out in Python
// (page-check.json, made by make-data.py from the table of levels).
const fs = require('fs'), path = require('path'), vm = require('vm');
const B = __dirname + path.sep; const ctx = {}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(B + 'data.js', 'utf8') + '\n' + fs.readFileSync(B + 'core.js', 'utf8') + '\nthis.DATA = DATA; this.TwoCore = TwoCore;', ctx);
const D = ctx.DATA, C = ctx.TwoCore, K = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8'));
let n = 0, bad = 0; const same = (got, want, what) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log('DIFFERS: ' + what + ': ' + JSON.stringify(got) + ' against ' + JSON.stringify(want)); } };
for (const a of Object.keys(K.widths)) {
  const i = C.info(D, +a), w = K.widths[a].info;
  for (const k of Object.keys(w)) same(i[k], w[k], 'width ' + a + ', ' + k);
  same(C.sentence(D, +a), K.widths[a].sentence, 'width ' + a + ', the sentence');
}
const c = C.counts(D); for (const k of Object.keys(K.counts)) same(c[k], K.counts[k], 'counts, ' + k);
same(C.next(D, 3000, 1, true), K.next.row2after3000, 'the next row-2 width after 3000'); same(C.next(D, 3000, 1, false), K.next.otherafter3000, 'the next other width after 3000');
same(C.next(D, 6000, 1, true), null, 'no width after the last'); same(C.info(D, 3), null, 'no bar of three columns'); same(C.info(D, 6001), null, 'no bar beyond the count'); same(C.info(D, 12.5), null, 'no half column');
same(C.share3(1, 3), '0.333', 'a third'); same(C.share3(1, 2000), '0.001', 'a half thousandth goes up'); same(C.share3(2, 3), '0.667', 'two thirds'); same(C.num(1234567), '1,234,567', 'thousands');
console.log('CORE TEST: ' + n + ' comparisons, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
