// node test-core.js : the page's reckoning (core.js) held against the Python values (page-check.json) on every curve of data.js
const fs = require('fs'), vm = require('vm'), path = require('path');
const B = __dirname + '/'; const C = require(B + 'core.js');
const sb = {}; vm.runInNewContext(fs.readFileSync(B + 'data.js', 'utf8') + '\nthis.DATA = DATA;', sb); const DATA = sb.DATA;
const check = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8'));
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
for (const cv of DATA.curves) {
  const k = check[cv.key]; must(!!k, 'a check for ' + cv.name); if (!k) continue;
  for (const how of ['w2', 'w3', 'w4']) {
    must(Math.abs(C.warmest(cv.curve, how) - k[how][0]) <= 0.021, cv.name + ' warmest ' + how + ': page ' + C.warmest(cv.curve, how) + ', Python ' + k[how][0]);
    must(Math.abs(C.coldest(cv.curve, how) - k[how][1]) <= 0.021, cv.name + ' coldest ' + how + ': page ' + C.coldest(cv.curve, how) + ', Python ' + k[how][1]);
  }
  for (const how of ['r31', 'r15', 'r5']) {
    must(C.warmest(cv.curve, how) === k[how][0], cv.name + ' warmest ' + how + ': page ' + C.warmest(cv.curve, how) + ', Python ' + k[how][0]);
    must(C.coldest(cv.curve, how) === k[how][1], cv.name + ' coldest ' + how + ': page ' + C.coldest(cv.curve, how) + ', Python ' + k[how][1]);
  }
  for (const how of ['w2', 'w3', 'r31', 'r5']) { const t = C.top(cv.curve, how, 50), tb = C.top(cv.curve, how, 50, -1), kt = k.top[how], kb = k.bot[how];
    must(t[0] === kt[0] && t[1] === kt[1] && t[2] === kt[2] && tb[0] === kb[0] && tb[1] === kb[1] && tb[2] === kb[2], cv.name + ' the flat stretch by ' + how + ': page ' + t + ' / ' + tb + ', Python ' + kt + ' / ' + kb);
    must(t[2] - t[1] + 1 === t[0] && tb[2] - tb[1] + 1 === tb[0], cv.name + ' by ' + how + ': the stretch is unbroken'); }
  const m = C.middle(cv.curve, 1), mw = C.middle(cv.curve, -1); must(m[0] === k.mid[0] && m[1] === k.mid[1] && mw[0] === k.midw[0] && mw[1] === k.midw[1], cv.name + ' middles: page ' + m + ' ' + mw + ', Python ' + k.mid + ' ' + k.midw);
}
must(C.dateOf(171) === '21 June' && C.dateOf(354) === '21 December' && C.dateOf(0) === '1 January' && C.dateOf(364) === '31 December' && C.dateOf(58) === '28 February' && C.dateOf(59) === '1 March' && C.dateOf(365) === '1 January', 'dates of days');
must(C.dateOf(200.5) === C.dateOf(200) && C.dateOf(201.5) === C.dateOf(202), 'a half day goes to the even day, as in the study\'s programs');
must(C.lag(13, 354) === 24 && C.lag(171, 171) === 0 && C.lag(170, 171) === -1, 'lags round the year\'s end');
console.log('CORE TEST: ' + n + ' comparisons on ' + DATA.curves.length + ' curves, ' + bad + ' failed');
process.exit(bad ? 1 : 0);
