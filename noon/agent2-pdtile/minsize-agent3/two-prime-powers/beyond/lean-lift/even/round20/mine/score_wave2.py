"""agent3, 30 November 2026.  Scores expect-round20-wave2.md and expect-round20-rowrefs.md.  The outcomes are my reading of
the first reports of the referees and of the four row texts as returned; each row quotes the words it rests on, taken by
program (asserted to stand in the referee's own part of the report, or in the text as returned)."""
import re, hashlib
R = '/home/agent3/lean/lift-check/even/round20/'
def flat(s): return re.sub(r'\s+', ' ', s)
REP = {}
for k in ('t20a', 't20b', 't20c', 'r16a1', 'r16a2', 'r16a3', 'r16b', 'r866a', 'r866b', 'r884', 'r1244a', 'r1244b', 'r1064a', 'r1064b'):
    t = open(R + 'report-referee-%s.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); assert i > 0, k; REP[k] = flat(t[i:])
TXT = {k: flat(open(R + k + '/result.as-returned.md', encoding='utf-8').read()) for k in ('r1064', 'r866', 'r1244', 'r884')}
NAME = {'t20a': "the table text's first referee", 't20b': "the table text's second referee", 't20c': "the table text's third referee",
        'r16a1': 'the first referee of the first text on (16,2,2)', 'r16a2': 'its second referee', 'r16a3': 'its third referee', 'r16b': 'the referee of the second text on (16,2,2)',
        'r866a': 'the first referee of (8,6,6)', 'r866b': 'the second referee of (8,6,6)', 'r884': 'the referee of (8,8,4)', 'r1244a': 'the first referee of (12,4,4)', 'r1244b': 'the second referee of (12,4,4)',
        'r1064a': 'the first referee of (10,6,4)', 'r1064b': 'the second referee of (10,6,4)', 'r1064': 'the text on (10,6,4)', 'r866': 'the text on (8,6,6)', 'r1244': 'the text on (12,4,4)', 'r884t': 'the text on (8,8,4)'}
def Q(k, w):
    src = REP[k] if k in REP else TXT[k]; assert flat(w) in src, (k, w); return '"' + w + '" (' + NAME[k] + ')'
def QT(k, w):
    assert flat(w) in TXT[k], (k, w); return '"' + w + '" (' + NAME[k if k != 'r884' else 'r884t'] + ')'
# no report of the wave names a multiset above 219190: the reports' own words
above = [Q('r884', 'No multiset of the row above 33456, none above 219190.'), Q('r1244b', 'none of twenty exceeded 219190'), Q('r1064b', 'No multiset above 219190 was met.'), Q('r866b', 'none has more than 219190 bad signings'), Q('r16a3', 'I found no gap in my part and no multiset above 219190.')]
wave2 = {
 1: (False, 'none: ' + Q('t20a', 'Everything else in my part holds as written. Every number I recomputed agrees, and no exact count of mine contradicts a statement.') + ' (the "else" is one clause on two kinds of signings, not the bound)'),
 2: (False, 'at the first looks no: the one thing false was a clause in words ("the kinds 11 and 13 do not occur together"), and no number of a numbered statement had to change: ' + Q('t20b', 'I found no gap, no wrong number and no refuting multiset in my part: all six statements hold as written.') + ' ' + Q('t20c', 'I found no gap, no wrong number and no multiset over a column or a row in my part.') + ' (At the SECOND looks a number in a remark added after the reports was corrected; that is item 3 of the sheet on the second looks, scored there.)'),
 3: (True, Q('t20a', '**R1. A multiset B of twenty elements that is not one full group with five even sizes at a level of 5 has') + ' … 1906'),
 4: (True, Q('t20b', 'bad signings outside F_0, 219158 in all, and the row is closed with 32 to spare.') + ' (the row (8,8,4))'),
 5: (True, QT('r1064', 'The row (10,6,4) of twenty elements is closed')),
 6: (True, QT('r866', 'The row (8,6,6) of twenty elements is closed')),
 7: (True, QT('r1244', 'The first split (12,4,4) of twenty elements is closed')),
 8: (True, QT('r884', 'The row (8,8,4) of twenty elements is closed')),
 9: (True, 'all four (items 5 to 8)'),
 10: (False, 'none in any text or first report of the wave: ' + '; '.join(above)),
 11: (True, Q('r16a1', '**I found no gap in my part.**') + ' ' + Q('r16a2', '**No gap and no wrong number in my part.**') + ' ' + Q('r16a3', 'I found no gap in my part and no multiset above 219190.')),
 12: (True, Q('r16a1', 'A_X does what Lemma U18 (IV) says when counted from the definition')),
 13: (True, Q('r16a3', "T20's Lemma N20 (b), (c) as returned gives Hypothesis H with 30 to spare")),
 14: (True, Q('r16b', '**I found no gap in anything R16b claims without a hypothesis.**')),
}
rowrefs = {
 1: (True, Q('r866a', 'I found no gap in my part and no wrong number.') + ' ' + Q('r866b', 'I found no gap in my part: every statement holds as written, given what it takes, and every number I recomputed agrees.')),
 2: (True, Q('r866a', 'The value 4544 recomputes by three roads and is attained.')),
 3: (False, 'neither: the two sentences of item 1 ("no wrong number"; "every number I recomputed agrees")'),
 4: (True, 'all four: (8,6,6) item 1; ' + Q('r884', '**I found no gap in a proof.**') + ' ' + Q('r1244a', 'I found no gap in my part, and no number of it changes.') + ' ' + Q('r1244b', '**No gap found.**') + ' ' + Q('r1064a', '**I found no gap in my part.**') + ' ' + Q('r1064b', 'found no gap in my part')),
 5: (True, 'a better bound, with proofs, unrefereed when brought: ' + Q('r866b', '| N20 as returned | 2524 = 448 + 2076 | 34300 (219056 in all) |') + ' where the text had 34428; and an exact number for one structure only. No referee brought the exact number of a whole row: ' + Q('r866b', '**The exact number of the row: I cannot see it.**') + ' ' + Q('r884', '**The exact number of the row is still open:**')),
}
def table(name, rows, n):
    sheet = open(R + name).read()
    odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| ([0-9.]+) \| ', sheet)}
    assert sorted(odds) == list(range(1, n + 1)), (name, sorted(odds))
    out = ['# Score of `%s` (sha256 %s), by `mine/score_wave2.py`' % (name, hashlib.sha256(sheet.encode()).hexdigest()), '',
           'The outcomes are my reading of the first reports and of the four row texts as returned; the quoted words are taken from them by the program.', '',
           '| | came? | odds | what it rests on |', '|---|---|---|---|']
    for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if rows[i][0] else 'no', odds[i], rows[i][1].replace('|', '\\|')))
    wrong = [i for i in odds if (odds[i] > 0.5) != rows[i][0] and odds[i] != 0.5]; even = [i for i in odds if odds[i] == 0.5]
    out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (i, 'came' if rows[i][0] else 'did not come') for i in even) or 'none', sum((odds[i] - (1 if rows[i][0] else 0)) ** 2 for i in odds) / len(odds))]
    open(R + 'score-' + name[len('expect-'):], 'w').write('\n'.join(out) + '\n'); print('\n'.join(l[:210] for l in out)); print()
table('expect-round20-wave2.md', wave2, 14)
table('expect-round20-rowrefs.md', rowrefs, 5)
