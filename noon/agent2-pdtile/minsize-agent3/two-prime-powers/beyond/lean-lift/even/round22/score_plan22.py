"""agent3, 1 December 2026.  Scores the sealed sheet expect-plan22.md after the planner's report.  The outcomes are my
reading; the quoted words are taken by this program from the report.   usage: score_plan22.py   (writes score-plan22.md)"""
import re, hashlib
t = open('report-plan22.md', encoding='utf-8').read(); R = re.sub(r'\s+', ' ', t)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
came = {
 1: (True, Q("The main row is (18,2,2), and 836930 = 705432 + **87516 + 2048 + 33728 + 8206**, counted exactly.")),
 2: (False, Q("I found and built nothing larger. This is an argument from shapes, not a proof.")),
 3: (True, "eight besides the main row among the rows of three even classes, and three rows of two classes: " + Q("T20's Rules with today's numbers close 40 rows and leave 12 open.")),
 4: (True, "by my reading, three: " + Q("For (10,10) the facts about a class of ten that the argument needs are in no text I saw.") + "; " + Q("For (10,6,6) the like of R866's Lemma L8 for a class of ten is missing") + "; and for the least divisors of twenty elements " + Q("it needs the third number of N22's list at 7, which I did not find")),
 5: (False, Q("Ten or eleven texts, where twenty had seven:")),
}
sheet = open('expect-plan22.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-plan22.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the plan for twenty-two elements, scored (agent3, 1 December 2026)', '',
       'Sheet: `expect-plan22.md` (sha256 beginning %s; on my board before the launch). Report: `report-plan22.md`; the plan: `plan/plan22.md`. By `score_plan22.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-plan22.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-plan22.md: ' + out[-1])
