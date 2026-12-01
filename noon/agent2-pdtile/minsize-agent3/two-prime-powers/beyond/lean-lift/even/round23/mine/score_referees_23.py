"""agent3, 30 November 2026.  Scores the sealed sheet expect-referees-23.md from the six referees' first reports.  The
outcomes are my reading; the quoted words are taken by this program from each referee's own part, the times from my files.
usage: score_referees_23.py   (run in round23/; writes score-referees-23.md)"""
import re, hashlib
def own(k):
    t = open('report-referee-%s.md' % k, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:]).replace('**', '')
R = {k: own(k) for k in ('t23a', 't23b', 't23c', 'k23', 'o23', 'n22')}
def Q(k, w):
    w = re.sub(r'\s+', ' ', w); assert w in R[k], (k, w[:90]); return '"' + w + '"'
def secs(f):
    h, m, s = open('mine/' + f).read().split()[0].split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
dur = {k: (secs('return-time-r%s.txt' % k) - secs('launch-time-r%s.txt' % k)) // 60 for k in R}; assert all(0 < d < 120 for d in dur.values()), dur
sheet = open('expect-referees-23.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == list(range(1, 10)), odds
came = {
 1: (True, 'none of the six: ' + Q('t23a', "I found no gap, no counterexample and no number that differs.") + ' (T23, the description) ' + Q('t23b', "I found no gap that changes a number or a statement of my part") + ' (T23, the maximisation) ' + Q('t23c', "No refutation, and no mathematical error found in this part.") + ' (T23, outside the setting M) ' + Q('k23', "I assumed the text wrong and could not break it.") + ' (K23) ' + Q('o23', "I found no gap, no wrong number and no counterexample: every statement of O23 holds") + ' (O23) ' + Q('n22', "I found no gap.") + ' (N22)'),
 2: (True, "T23's third referee, its required change 5: " + Q('t23c', "the largest X with 906814 + X ≤ 942240 is 35426") + " (the text has 35424 in a parenthesis of Proposition 3); and N22's referee, its required change 1, of a clause of Lemma N22 (e): " + Q('n22', "\"prime to 5: 3898\" is true but the text proves 514") + ". No bound of a main statement changes"),
 3: (True, Q('t23b', "every number I recomputed is the text's, no exact count broke anything") + ' and ' + Q('k23', "I found no gap in a proof, no number that differs from my recomputation, and no multiset against any statement.")),
 4: (True, Q('n22', "Every numbered statement holds, and ν′(22) = 8206 with its \"exactly if\" stands, given the earlier texts.")),
 5: (True, 'the same sentence; the referee adds a list of its own for 8204, which the text does not have'),
 6: (False, 'none: ' + Q('k23', "No contradiction on any number, condition, set or formula that both state.") + ' ' + Q('o23', "No contradiction in either direction.") + ' ' + Q('n22', "Nothing contradicts.") + ' The place that I named: ' + Q('t23a', "Both are right; K23 says more.")),
 7: (True, 'each of the six; for example ' + Q('o23', "237842 on a modulus prime to 3") + ' (O23\'s referee, a count) and ' + Q('k23', "in the setting M, a signing bad at a divisor with all levels live and at least two primes from 11 on lies in X(B)") + " (K23's referee, an argument of its own that nobody has read)"),
 8: (False, 'none: ' + Q('t23c', "none has more than 947100 bad signings") + ' ' + Q('t23b', "None above 947100.")),
 9: (True, 'minutes from launch to return, by my time files: ' + ', '.join('%s %d' % (k, dur[k]) for k in R)),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-referees-23.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the six referees of the round on twenty-three elements, scored from their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-referees-23.md` (sha256 beginning %s; on my board before the launch). Reports: `report-referee-t23a.md`, `-t23b.md`, `-t23c.md`, `-k23.md`, `-o23.md`, `-n22.md`. By `mine/score_referees_23.py`.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-referees-23.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1]); print(dur)
