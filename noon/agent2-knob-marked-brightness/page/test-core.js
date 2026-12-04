// node test-core.js : the core held against the standard's formula and against other arithmetic
const K = require('./core.js').KNOB; let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('DIFFERENT: ' + what); } };
for (let b = K.B_MIN; b <= K.B_MAX; b++) for (let c = K.C_MIN; c <= K.C_MAX; c++) {
  const lift = b / 100, k = 0.60 + 0.035 * c, gain = Math.pow(k, 2.4);
  for (const v of [-0.04, 0, 0.04, 0.25, 0.5, 0.75, 1]) {
    const std = gain * Math.pow(Math.max(v + lift, 0), 2.4), got = K.light(v, b, c);                      // ITU-R BT.1886: L = a (max[V + b, 0]) ^ gamma
    must(std >= 1 ? got === 1 : Math.abs(got - std) < 1e-12, 'the light of signal ' + v + ' at brightness ' + b + ', contrast ' + c);
  }
  const dark = K.STEPS.filter(v => v > 0 && v + lift <= 0).length, light = K.STEPS.filter(v => v < 1 && k * (v + lift) >= 1).length;
  must(K.lostDark(b, c) === dark && K.lostLight(b, c) === light, 'steps lost at brightness ' + b + ', contrast ' + c);
  must(K.black(b) === (b > 0 ? 'lifted' : b > -4 ? 'set' : 'crushed'), 'the word for black at ' + b);
  const left = K.shade(-0.04, b, c) !== K.shade(0, b, c), right = K.shade(0.04, b, c) !== K.shade(0, b, c);      // can each stripe be told from the black around it?
  must(left === (b > 0) && right === (b > -4), 'the two stripes at brightness ' + b + ', contrast ' + c + ' (' + left + ', ' + right + ')');
  must((K.ratio(b, c) === Infinity) === (b <= 0), 'black gives light only when lifted (' + b + ')');
  const sb = K.sayBlack(b, c), sw = K.sayWhite(b, c);
  must((b > 0 && /it should not\.$/.test(sb) && sb.startsWith('Black is grey')) || (b <= 0 && b > -4 && sb.startsWith('Black is black')) || (b <= -4 && sb.startsWith('Too far')), 'the sentence on black at ' + b);
  { let m = 0; for (let i = 0; i <= 20; i++) m += Math.min(1, gain * Math.pow(Math.max(i / 20 + lift, 0), 2.4)); must(K.mean(b, c) === Math.round(100 * m / 21), 'the staircase\'s light on average at ' + b + ', ' + c); }
  { const nx = K.next(b, c), want = b > 0 ? /^Next: turn Brightness down/ : b <= -4 ? /^Next: turn Brightness up until the right stripe/ : b < 0 ? /^Next: Brightness up a little/ : light > 0 ? /^Next: turn Contrast down/ : /^\u2713 Black is set\./;
    must(want.test(nx) && (nx === K.DONE) === K.done(b, c) && K.done(b, c) === (b === 0 && light === 0), 'what to do next at ' + b + ', ' + c + ': ' + nx); }
  must(sw.startsWith('White gives ' + Math.round(100 * Math.min(1, gain * Math.pow(Math.max(1 + lift, 0), 2.4))) + ' in 100') && (b <= 0) === sw.endsWith('Black gives none.'), 'the sentence on white at ' + b + ', ' + c);
}
// the knob marked Contrast, with black set, changes white's light and not the ratio; the knob marked Brightness changes the ratio most
must(K.ratio(0, 3) === Infinity && K.ratio(0, 11) === Infinity && K.white(0, 3) < K.white(0, 11), 'contrast moves white and leaves black black');
must(K.ratio(2, 8) > 3 * K.ratio(6, 8) && K.white(6, 8) < 1.3 * K.white(2, 8), 'brightness from 2 to 6: the ratio falls to less than a third, white rises by less than a third (' + K.ratio(2, 8) + ' to ' + K.ratio(6, 8) + '; ' + K.white(2, 8) + ' to ' + K.white(6, 8) + ')');
must(K.black(K.START.b) === 'lifted' && K.white(K.START.b, K.START.c) < 60 && !K.done(K.START.b, K.START.c), 'the page opens with black lifted and the picture dim');
must(K.done(0, 12) && K.done(0, 11) && K.done(0, 0) && !K.done(0, 13) && !K.done(1, 12) && !K.done(-1, 12), 'what counts as set: black at its mark and no step run into white, however bright white is (' + [K.white(0, 0), K.white(0, 12), K.lostLight(0, 13)] + ')');
// Brightness does brighten: the staircase's light on average rises with it (the checker's figures: 13 to 18 at Contrast 3, 32 to 40 at Contrast 12)
must(K.mean(0, 3) === 13 && K.mean(9, 3) === 18 && K.mean(0, 12) === 32 && K.mean(9, 12) === 40, 'the staircase\'s light on average, as the checker reckoned it (' + [K.mean(0, 3), K.mean(9, 3), K.mean(0, 12), K.mean(9, 12)] + ')');
{ let falls = 0; for (let c = K.C_MIN; c <= K.C_MAX; c++) for (let b = K.B_MIN; b < K.B_MAX; b++) if (K.light(0.5, b + 1, c) < K.light(0.5, b, c) || K.mean(b + 1, c) < K.mean(b, c)) falls++; must(falls === 0, 'a step of Brightness upward never dims the picture (' + falls + ' do)'); }
// no sentence at any setting counts nothing ("0 steps"), and every sentence ends with a full stop or a bracket
{ let odd = 0; for (let b = K.B_MIN; b <= K.B_MAX; b++) for (let c = K.C_MIN; c <= K.C_MAX; c++) for (const s of [K.sayBlack(b, c), K.sayWhite(b, c)]) if (/\b0 steps?\b|undefined|NaN|Infinity/.test(s) || !/[.)]$/.test(s)) odd++;
  must(odd === 0, 'no sentence counts nothing or shows a bare number that is none (' + odd + ' do)'); }
must(K.sayBlack(-4, 12) === 'Too far: both stripes have gone.' && /and the step above black is black too\.$/.test(K.sayBlack(-8, 12)) && /and the 4 steps above black are black too\.$/.test(K.sayBlack(-20, 12)) && /and so does the step below it\./.test(K.sayWhite(0, 13)) && /and so do the 4 steps below it\./.test(K.sayWhite(0, 20)), 'too far: the words count the lost steps only when there are some');
console.log('TEST OF THE CORE: ' + n + ' cases, ' + bad + ' different'); process.exit(bad ? 1 : 0);
