// core.js : the guess and its answers, the bars' words, and the flock of 1922 (who pecks whom; three hens: a line or a circle).
// No use of the page here: the same code runs in the page and in the test (node).
const PECK = (function () {
  // the five guesses: circles in 100 trios; chance (a coin for every pair) gives 25
  const GUESSES = [{ v: 25, label: 'about 25' }, { v: 15, label: 'about 15' }, { v: 8, label: 'about 8' }, { v: 2, label: 'about 2' }, { v: 0, label: 'none at all' }];
  // D: { counted, median, pooled, bins } from the page's data.  Every answer names the nearest guess, then says the same three things:
  // the middle group, all trios together, and how the groups stand to coin tosses.
  const NEAREST = 'The nearest guess is \u201cabout 2\u201d. ';
  function judge(v, D) {
    const tail = 'Of the ' + D.counted + ' groups counted, the middle one has ' + D.median + ' circles in 100 trios, and all trios taken together have ' + D.pooled + ' in 100. ' +
      D.bins[0] + ' groups have no circle at all. None reaches the 25 that coin tosses give on average, but about one group in ten has too few trios, or stands too near 25, for this count to tell it from coin tosses.';
    if (v === 2) return { right: 'yes', text: 'Yes, about 2. ' + tail };
    if (v === 0) return { right: 'half', text: 'Half right: more than a third of the groups have none at all, but most have some. ' + NEAREST + tail };
    if (v === 25) return { right: 'no', text: 'No: that is what coin tosses would give, and real groups are far straighter. ' + NEAREST + tail };
    return { right: 'no', text: 'Fewer. ' + NEAREST + tail };
  }
  const groups = n => n === 1 ? '1 group' : n + ' groups';
  function sayBar(k, D) {
    const what = k === 0 ? 'No circle at all' : k === 1 ? 'Some, but under 2.5 circles in 100 trios' : D.labels[k].replace(' to ', ' to under ') + ' circles in 100 trios';
    return what + ': ' + groups(D.bins[k]) + '.';
  }
  function sayBars(D) {
    const high = D.bins.slice(5).reduce((a, b) => a + b, 0);
    return D.counted + ' groups. ' + D.bins[0] + ' have no circle at all, and ' + D.bins[1] + ' more have some but fewer than 2.5 in 100 trios. At the other end, ' + high + ' have 10 or more. None reaches the 25 of coin tosses.';
  }
  // the flock: does a peck b?
  function pecksFn(D) { const s = new Set(D.pecks.map(p => p[0] + '>' + p[1])); return (a, b) => s.has(a + '>' + b); }
  // three hens (their names): a line, with the order from top to bottom, or a circle, with its three pecks
  function trio(names, D) {
    const pk = pecksFn(D), [a, b, c] = names;
    const perms = [[a, b, c], [a, c, b], [b, a, c], [b, c, a], [c, a, b], [c, b, a]];
    for (const [x, y, z] of perms) if (pk(x, y) && pk(y, z) && pk(x, z)) return { kind: 'line', order: [x, y, z], text: 'A line: ' + x + ' pecks ' + y + ' and ' + z + ', and ' + y + ' pecks ' + z + '.' };
    for (const [x, y, z] of perms) if (pk(x, y) && pk(y, z) && pk(z, x)) return { kind: 'circle', order: [x, y, z], text: 'A circle: ' + x + ' pecks ' + y + ', ' + y + ' pecks ' + z + ', and ' + z + ' pecks ' + x + '.' };
    return { kind: 'open', order: names, text: 'Not settled.' };
  }
  function circles(D) {
    const h = D.hens, out = [];
    for (let i = 0; i < h.length; i++) for (let j = i + 1; j < h.length; j++) for (let k = j + 1; k < h.length; k++) if (trio([h[i], h[j], h[k]], D).kind === 'circle') out.push([h[i], h[j], h[k]]);
    return out;
  }
  const trios = n => n * (n - 1) * (n - 2) / 6;
  // how many each hen pecks, in the page's order; a straight line of n hens would give n-1, n-2, ..., 0
  function counts(D) { const pk = pecksFn(D); return D.hens.map(h => D.hens.filter(o => o !== h && pk(h, o)).length); }
  // said when the circle is found: the three hens of the circle are those that peck equally many
  function sayFound(D) {
    const c = counts(D), n = D.hens.length, line = []; for (let i = n - 1; i >= 0; i--) line.push(i);
    return ' That is the only circle among the ' + trios(n) + ' trios. In a straight line the ' + n + ' hens would peck ' + line.slice(0, -1).join(', ') + ' and ' + line[n - 1] + ' others; here they peck ' + c.slice(0, -1).join(', ') + ' and ' + c[n - 1] + '.';
  }
  return { GUESSES, judge, sayBar, sayBars, trio, circles, trios, pecksFn, groups, counts, sayFound, NEAREST };
})();
if (typeof module !== 'undefined') module.exports = PECK;
