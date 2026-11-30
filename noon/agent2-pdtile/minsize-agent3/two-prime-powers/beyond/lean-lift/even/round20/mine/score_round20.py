"""agent3, 30 November 2026.  Scores expect-round20.md.  The outcomes are my reading of the first paragraphs (part 0) of the three
texts as returned; each row quotes the words it rests on, taken by program from the text (asserted to stand there), so that the
reading can be checked.  Times from mine/launch-time-*.txt and mine/return-time-*.txt."""
import re, hashlib
R = '/home/agent3/lean/lift-check/even/round20/'
sheet = open(R + 'expect-round20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == list(range(1, 10))
T = {k: open(R + k + '/result.as-returned.md').read() for k in ('t20', 'r16a', 'r16b')}
def Q(k, w):
    assert T[k].count(w) >= 1, (k, w); return '"' + w + '" (' + {'t20': 'T20', 'r16a': 'R16a', 'r16b': 'R16b'}[k] + ')'
def secs(f):
    h, m, s = open(R + 'mine/' + f).read().strip().split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
dur = {k: secs('return-time-%s.txt' % k) - secs('launch-time-%s.txt' % k) for k in T}
rows = {
 1: (False, 'none: ' + Q('t20', 'no multiset above 219190 was found') + '; ' + Q('r16a', 'No multiset with more than 219190 bad signings was met') + '; ' + Q('r16b', 'No multiset above 219190 was met')),
 2: (True, Q('t20', 'Lemma N20: every multiset B of twenty elements has |N′(B)| ≤ 2178 = 2050 + 128')),
 3: (True, Q('t20', 'the table of the 44 first splits, 39 closed')),
 4: (False, Q('t20', 'and 5 open')),
 5: (True, Q('r16a', 'it is closed GIVEN one hypothesis on twenty elements at divisors prime to 3, written out as Hypothesis H (|N′(B)| ≤ 2106)')),
 6: (False, 'not "the same": its claim needs a second hypothesis, which is about eighteen elements: ' + Q('r16b', 'it is closed only GIVEN two numbered hypotheses on divisors prime to 3, (HN) and (HU)') + '; ' + Q('r16b', '(HU) (R14a\'s Lemma U16 for eighteen elements)')),
 7: (True, 'R16a (item 5)'),
 8: (False, 'to the letter no: where two roles bound one quantity they do not always state one number. The signings of twenty elements at divisors prime to 15 with largest prime 11: ' + Q('t20', 'at most 20 with largest prime of e′ equal to 11') + ', ' + Q('r16b', '(11) at most 20 signings have q = 11') + ', ' + Q('r16a', 'at most 22 with largest prime 11') + '. |S| when the class of sixteen meets all five classes of 5: ' + Q('r16b', 'then |S| ≤ 128') + ', ' + Q('r16a', 'then |S| ≤ 68') + '. These are upper bounds of different strength and no two contradict each other. Every number that two of them state as a value or as attained is the same in both: the 128 at divisors prime to 15 (' + Q('t20', 'number at most 128') + '; ' + Q('r16b', '|E(B)| ≤ 128') + '; ' + Q('r16a', '|E(B)| ≤ 128') + '), 2178, 2048, 1928, 1920, 1808 for the five structures (' + Q('t20', '2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808') + '; ' + Q('r16a', '|N′(B)| ≤ 2178, 2048, 1928, 1920, 1808') + '), the pieces of the best multiset (' + Q('t20', 'the four pieces are 22880, 544, 8832, 2178') + '; ' + Q('r16a', '22880 + 544 + 8832 + 2178') + '), X_W ≤ 2208 with at most 18 more (' + Q('r16a', 'X_W ≤ 2208 + s_C with s_C ≤ 18') + '; ' + Q('r16b', 'X_W ≤ 2208 + |Y| with |Y| ≤ 18') + '), |S| ≤ 544'),
 9: (all(d <= 3.5 * 3600 for d in dur.values()), 'minutes from launch to return: ' + ', '.join('%s %d' % ({'t20': 'T20', 'r16a': 'R16a', 'r16b': 'R16b'}[k], d // 60) for k, d in dur.items())),
}
out = ['# Score of `expect-round20.md` (sha256 %s), by `mine/score_round20.py`' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       'The outcomes are my reading of the texts as returned (`t20/`, `r16a/`, `r16b/`, each `result.as-returned.md`); the quoted words are taken from them by the program. Whether the claims stand is for the referees.', '',
       '| | came? | odds | what it rests on |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if rows[i][0] else 'no', odds[i], rows[i][1].replace('|', '\\|')))
wrong = [i for i in odds if (odds[i] > 0.5) != rows[i][0] and odds[i] != 0.5]; even = [i for i in odds if odds[i] == 0.5]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (i, 'came' if rows[i][0] else 'did not come') for i in even), sum((odds[i] - rows[i][0]) ** 2 for i in odds) / len(odds))]
open(R + 'score-round20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)[:3000])
