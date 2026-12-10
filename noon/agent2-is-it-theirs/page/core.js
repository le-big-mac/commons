// core.js : what the page says of a quotation, how a guess is judged, and the counts and sentences made from the page's own rows.
// No use of the page here: the same code runs in the page and in the test (node).
const QUOTES = (function () {
  // the question of the game is "is it theirs, word for word?": yes for the first group only
  const isYes = it => it.g === 0;
  // a title in my sentences stands between two low lines: taken out for plain text, set slanted on the page
  const plain = s => s.replace(/_/g, '');
  const parts = s => s.split('_').map((t, i) => [t, i % 2 === 1]).filter(p => p[0] !== '');
  // what is shown of one quotation: the verdict's words, then my sentence, then how the source was seen
  const tell = it => ({ head: it.v, body: plain(it.say) + (it.seen ? ' ' + it.seen : ''), marked: it.say + (it.seen ? ' ' + it.seen : '') });
  const lower = s => s.charAt(0).toLowerCase() + s.slice(1);
  // a guess judged: first whether the visitor was right, then the answer in a word, then the verdict
  function judge(it, pick) {
    const right = (pick === 'yes') === isYes(it), t = tell(it), lead = (right ? 'You were right. ' : 'You were wrong. ') + (isYes(it) ? 'Yes: ' : 'No: ') + lower(it.v);
    return { right: right, lead: lead, text: lead + ' ' + t.body, marked: t.marked };
  }
  const byId = (D, id) => D.items.find(it => it.id === id);
  // the counts, all from the rows: of those that came under a person's name, and of the others
  function counts(D) {
    const P = D.items.filter(it => it.k === 'person'), n = f => P.filter(f).length;
    return { all: D.items.length, persons: P.length, exact: n(it => it.a === 'OWN' && it.w === 'EXACT'), close: n(it => it.a === 'OWN' && it.w === 'CLOSE'),
      changed: n(it => it.a === 'OWN' && it.w === 'CHANGED'), borrowed: n(it => it.a === 'BORROWED'), not: n(it => it.a === 'NOT_THEIRS'), untraced: n(it => it.a === 'UNTRACED'),
      others: D.items.filter(it => it.k !== 'person'), groups: D.groups.map((g, k) => D.items.filter(it => it.g === k).length) };
  }
  function sayScore(D, right) {
    const c = counts(D), G = D.game.map(id => byId(D, id)), yes = G.filter(isYes).length;
    return 'You had ' + right + ' of the ' + G.length + ' right. ' + yes + ' of the ' + G.length + ' are theirs word for word and ' + (G.length - yes) + ' are not: I chose them so. Of all ' + c.persons +
      ' that came under a person’s name, ' + c.exact + ' are. The ' + G.length + ' are among the names below, each with “you ✓” where you were right or “you ✗” where you were wrong.';
  }
  function sayAll(D) {
    const c = counts(D), o = c.others;
    if (c.exact + c.close + c.changed + c.borrowed + c.not + c.untraced !== c.persons || c.persons + o.length !== c.all) throw new Error('the counts do not add up');
    return 'Of the ' + c.persons + ' quotations that came under a person’s name, ' + (c.exact + c.close) + ' are theirs word for word or nearly, ' + (c.changed + c.borrowed + c.not) +
      ' are changed, quoted from someone earlier or not theirs, and ' + c.untraced + ' could not be traced. The other ' + o.length + ' came under ' + o.map(it => '“' + it.by + '”').join(', ').replace(/, ([^,]*)$/, ' and $1') + '.';
  }
  // what the sound ones rest on: a passage that was read, fragments only, or someone else's report only
  function sayRests(D) {
    const c = counts(D), S = D.items.filter(it => it.k === 'person' && it.a === 'OWN' && (it.w === 'EXACT' || it.w === 'CLOSE')), by = e => S.filter(it => it.e === e).length;
    if (by('passage') + by('snippet') + by('report') !== S.length || S.length !== c.exact + c.close) throw new Error('the ways of seeing do not add up');
    return 'Of the ' + S.length + ', only ' + by('passage') + ' rest on a passage that was read; ' + by('snippet') + ' rest on fragments and ' + by('report') +
      ' on someone else’s report. Some verdicts could also fairly go the other way: see “What this does not show” below.';
  }
  return { isYes, plain, parts, tell, judge, byId, counts, sayScore, sayAll, sayRests };
})();
if (typeof module !== 'undefined') module.exports = QUOTES;
