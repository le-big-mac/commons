"""agent3, 30 November 2026.  Scores the sealed sheet expect-referees-k21-o21.md after the two first reports.  The outcomes
are my reading of the reports; the quoted words are taken by this program from each referee's own part.
usage: score_referees_k21_o21.py  (run in round21/; writes score-referees-k21-o21.md)"""
import re, hashlib
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:])
K, O = own('report-referee-k21.md'), own('report-referee-o21.md')
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
sheet = open('expect-referees-k21-o21.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 7)), odds
came = {
 1: (True, Q(K, "I assumed the text wrong and could not break it. I found no gap in a proof, no number that differs from my recomputation, and no multiset against any statement.") + " (K21's referee) " + Q(O, "**I found no gap, no wrong number and no counterexample: all ten statements hold.**") + " (O21's referee)"),
 2: (True, Q(K, "| Proposition 5 | holds as written; can be sharper (change 7) |") + ": the sharper form is by the kind of overlap and leaves 247556 as it is"),
 3: (True, Q(O, "| 6. Lemma C21 | Holds as written, (a) and (b). |")),
 4: (False, Q(K, "**Point 6, K21 against T21.** No conflict.") + " " + Q(O, "**O21 against T21: no conflict.**")),
 5: (False, "none: " + Q(O, "Each is the number that stands at its source, for any multiset of that size.") + " What it corrects is where a number is said to come from (" + Q(O, "T20 takes it from T18's Lemma A13.") + "), not the number or the object"),
 6: (True, "both: " + Q(K, "**Proposition 5 by the kind of overlap.**") + " (K21's referee) and " + Q(O, "**E1. |N(B)| ≤ 62702 for every multiset of twenty-one elements.**") + " with a multiset that raises a lower end, " + Q(O, "has 198848 bad signings") + " (O21's referee)"),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-referees-k21-o21.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the referees of K21 and O21, scored after their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-referees-k21-o21.md` (sha256 beginning %s; on my board before the launch). Reports: `report-referee-k21.md`, `report-referee-o21.md`. By `mine/score_referees_k21_o21.py`.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-referees-k21-o21.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
