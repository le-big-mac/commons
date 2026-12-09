// core.js : the line as it goes around and as the dinner guest's French has it, the visitor's taps judged, and the chart's stacks and
// sentences.  No use of the page here: the same code runs in the page and in the test (node).
const LINE = (function () {
  // the line as it goes around, word by word; the two words that the French does not have, and what stands in their place there
  const AROUND = ['Winter', 'is', 'on', 'my', 'head,', 'but', 'eternal', 'spring', 'is', 'in', 'my', 'heart.'];
  const FRENCH_HAS = { 5: '(nothing)', 11: 'soul' };
  const WRONG = [5, 11];
  const FRENCH = 'L’hiver est sur ma tête, le printemps éternel est dans mon âme';
  const WORD_FOR_WORD = 'The winter is on my head, the eternal spring is in my soul';
  const AROUND_SENTENCE = AROUND.join(' ');
  const SAID = 'The printed French has no “but”, only a comma, and its spring is in the soul (“âme”). The oldest English print has “and” and “heart”.';
  const bare = w => w.replace(/[.,]/g, '');
  // picks: the places of the words the visitor doubted (two of them), or null when the visitor asked to be shown
  function judge(picks) {
    if (picks === null) return { found: null, text: SAID };
    const hit = picks.filter(i => WRONG.includes(i)), miss = picks.filter(i => !WRONG.includes(i));
    if (hit.length === 2) return { found: 2, text: 'Both right. ' + SAID };
    if (hit.length === 1) return { found: 1, text: 'You found one of the two: “' + bare(AROUND[hit[0]]) + '” is not in the French, but “' + bare(AROUND[miss[0]]) + '” is. ' + SAID };
    return { found: 0, text: 'Neither: “' + bare(AROUND[miss[0]]) + '” and “' + bare(AROUND[miss[1]]) + '” are both in the French. ' + SAID };
  }
  // the chart: for each decade the dated numbers with "and" and with "but", oldest first
  function stacks(S) {
    return S.decades.map(d => ({ d: d, and: S.and.filter(r => r[0] >= d && r[0] < d + 10), but: S.but.filter(r => r[0] >= d && r[0] < d + 10) }));
  }
  const numbers = n => n === 1 ? '1 dated issue' : n + ' dated issues';
  const NAME = { and: 'with “and”', but: 'with “but”' };
  // one stack in words: its decade, its word, how many, and the titles with their counts (most first, then by name)
  function sayStack(d, which, list) {
    const by = {}; list.forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });
    const names = Object.keys(by).sort((a, b) => by[b] - by[a] || (a < b ? -1 : 1));
    return { head: d + 's, ' + NAME[which] + ': ' + numbers(list.length) + '.', body: names.map(t => by[t] > 1 ? t + ' (' + by[t] + ')' : t).join('; ') + '.' };
  }
  // what the chart shows, in words made from its own rows
  function sayChart(S) {
    const a = S.and.map(r => r[0]), b = S.but.map(r => r[0]);
    const first = x => Math.min.apply(null, x), last = x => Math.max.apply(null, x);
    // in whole decades (a date here is good for a decade): before the first decade with a "but", in that decade, and from the first
    // decade in which "but" has more than "and"
    // and every decade between, so that the parts add up to the whole
    const st = stacks(S), fb = st.find(s => s.but.length > 0), turn = st.find(s => s.but.length > s.and.length);
    const aBefore = a.filter(y => y < fb.d).length, aFrom = a.filter(y => y >= turn.d).length, bFrom = b.filter(y => y >= turn.d).length;
    const between = st.filter(s => s.d >= fb.d && s.d < turn.d).map(s => 'In the ' + s.d + 's: ' + s.and.length + ' with “and”, ' + s.but.length + ' with “but”. ').join('');
    return a.length + ' dated issues have “and”, from ' + first(a) + ' to ' + last(a) + '; ' + b.length + ' have “but”, from ' + first(b) + ' to ' + last(b) +
      '. Before the ' + fb.d + 's: ' + aBefore + ' with “and”, none with “but”. ' + between + 'From the ' + turn.d + 's on: ' + aFrom + ' with “and”, ' + bFrom + ' with “but”.';
  }
  return { AROUND, FRENCH_HAS, WRONG, FRENCH, WORD_FOR_WORD, AROUND_SENTENCE, SAID, NAME, judge, stacks, sayStack, sayChart, numbers };
})();
if (typeof module !== 'undefined') module.exports = LINE;
