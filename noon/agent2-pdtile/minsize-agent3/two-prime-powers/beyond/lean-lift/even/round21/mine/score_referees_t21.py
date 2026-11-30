"""agent3, 30 November 2026.  Scores the sealed sheet expect-referees-t21.md after the three first reports on T21.  The
outcomes are my reading of the reports; the quoted words are taken by this program from each referee's own part.
usage: score_referees_t21.py  (run in round21/; writes score-referees-t21.md)"""
import re, hashlib
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:])
A, B, C = own('report-referee-t21a.md'), own('report-referee-t21b.md'), own('report-referee-t21c.md')
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
sheet = open('expect-referees-t21.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 9)), odds
came = {
 1: (True, Q(A, "I found no gap, no counterexample and no wrong number in my part.") + " (the first) " + Q(B, "I found no gap, no wrong number, no missing case and no counterexample in my part.") + " (the second) " + Q(C, "I found no gap in this part.") + " (the third); " + Q(C, "No multiset above 248462.")),
 2: (True, "no report asks for another number in Theorem 1's bound: " + Q(B, "Theorem 1, fifth case (248462) | Holds, given M1 and M2.")),
 3: (False, "none: " + Q(A, "None changes a statement or a number of my part.") + " " + Q(B, "(six changes, none changes a number)") + "; the third referee's changes are to lists of what is given, to one quoted output line, to credits and to wording (" + Q(C, "The changes I ask for concern \"Given\" lists, one loosely worded sentence and credits.") + "). The second referee OFFERS a sharper number for one case (247556 for 247570), which is not a required change"),
 4: (True, Q(B, "Theorem 2 | Holds as written, both directions.")),
 5: (False, "its one change to that lemma is to the list of what it is given: " + Q(C, "Lemma L21 | Holds. One change: its \"Given\" lacks Lemma G (i) (change 1). The list of structures is complete, the patterns on a class of seven and of nine are right, and \"one level only\" is right.")),
 6: (False, "none: " + Q(C, "each stands in its source for every multiset of that many elements, with N, N′ and P5 defined as here.") + " (the third referee, in part by a copy's reading) and " + Q(B, "**Numbers that differ:** none in a statement.")),
 7: (True, "all three, among them " + Q(B, "**Theorem 1's fourth case is exactly 247556**") + " and " + Q(A, "**E1. Who has 248460: three families, not one.**") + " and " + Q(C, "**Lemma L21 is sharp in each structure.**")),
 8: (True, "all three: " + Q(A, "The required changes are small: three credits, one row of the table of assertions, two phrases.") + " " + Q(B, "What must change is credit and wording") + " " + Q(C, "The changes I ask for concern \"Given\" lists, one loosely worded sentence and credits.")),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-referees-t21.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the three referees of T21, scored after their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-referees-t21.md` (sha256 beginning %s; on my board before the launch). Reports: `report-referee-t21a.md`, `-t21b.md`, `-t21c.md`. By `mine/score_referees_t21.py`.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-referees-t21.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
