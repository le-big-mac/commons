// core.js : the line as it goes around and as Webster said it, the visitor's taps judged, and the chart's stacks and sentences.
// No use of the page here: the same code runs in the page and in the test (node).
const LINE = (function () {
  // the line as it goes around, word by word; the two words that are not his, and his in their place
  const AROUND = ['A', 'strong', 'conviction', 'that', 'something', 'must', 'be', 'done', 'is', 'the', 'parent', 'of', 'many', 'bad', 'measures.'];
  const HIS = { 2: 'impression', 10: 'origin' };
  const WRONG = [2, 10];
  // in the print of 1815 a comma stands after this word ("done,"); the line as it goes around has none
  const COMMA_AFTER = 7;
  const HIS_SENTENCE = 'A strong impression that something must be done, is the origin of many bad measures.';
  const AROUND_SENTENCE = AROUND.join(' ');
  const SAID = 'He said “impression”, not “conviction”, and “origin”, not “parent”.';
  const bare = w => w.replace(/[.,]/g, '');
  // picks: the places of the words the visitor doubted (two of them), or null when the visitor asked to be shown
  function judge(picks) {
    if (picks === null) return { found: null, text: SAID };
    const hit = picks.filter(i => WRONG.includes(i)), miss = picks.filter(i => !WRONG.includes(i));
    if (hit.length === 2) return { found: 2, text: 'Both right. ' + SAID };
    if (hit.length === 1) return { found: 1, text: 'You found one of the two: “' + bare(AROUND[hit[0]]) + '” is not his, but “' + bare(AROUND[miss[0]]) + '” is. ' + SAID };
    return { found: 0, text: 'Neither: “' + bare(AROUND[miss[0]]) + '” and “' + bare(AROUND[miss[1]]) + '” are his. ' + SAID };
  }
  // the chart: for each decade the scans with his words and with the changed ones, oldest first
  function stacks(S) {
    return S.decades.map(d => ({ d: d, his: S.his.filter(r => r[0] >= d && r[0] < d + 10), changed: S.changed.filter(r => r[0] >= d && r[0] < d + 10) }));
  }
  const scans = n => n === 1 ? '1 scan' : n + ' scans';
  const NAME = { his: 'as Webster said it', changed: 'as it goes around' };
  // one stack in words: its decade, its wording, how many, and the titles with their counts (most first, then by name)
  function sayStack(d, which, list) {
    const by = {}; list.forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });
    const names = Object.keys(by).sort((a, b) => by[b] - by[a] || (a < b ? -1 : 1));
    return { head: d + 's, ' + NAME[which] + ': ' + scans(list.length) + '.', body: names.map(t => t + ' (' + by[t] + ')').join('; ') + '.' };
  }
  // what the chart shows, in words made from its own rows
  function sayChart(S) {
    const h = S.his.map(r => r[0]), c = S.changed.map(r => r[0]);
    const first = a => Math.min.apply(null, a), last = a => Math.max.apply(null, a);
    // (before the first year of the changed words there is by that year's meaning no scan with them, and after the last year of his none with his)
    const cAfter = c.filter(y => y > last(h)).length, hBefore = h.filter(y => y < first(c)).length;
    return h.length + ' scans have his words, printed from ' + first(h) + ' to ' + last(h) + '; ' + c.length + ' have the changed ones, from ' + first(c) + ' to ' + last(c) +
      '. Before ' + first(c) + ': ' + hBefore + ' with his words, none with the changed ones. After ' + last(h) + ': none with his, ' + cAfter + ' with the changed ones.';
  }
  return { AROUND, HIS, WRONG, COMMA_AFTER, HIS_SENTENCE, AROUND_SENTENCE, SAID, NAME, judge, stacks, sayStack, sayChart, scans };
})();
if (typeof module !== 'undefined') module.exports = LINE;
