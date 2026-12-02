"""agent3, 1 December 2026.  The sealed sheet for the four referees of Z20 and U22, scored on their first reports
(report-referee-z20a.md, -z20b.md, -u22a.md, -u22b.md); what came is entered here, each held against words of the
reports (asserted to stand there); the count of required changes is made by the program.
Writes score-referees24b.md.   usage: score_referees24b.py"""
import re
sheet = open('expect-referees24b.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 10, len(items)
def body(k):
    t = open('report-referee-%s.md' % k, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('z20a', 'z20b', 'u22a', 'u22b')}
def required(t):
    k = t.index('## 2. Required changes'); e = t.index('\n## 3. '); sec = t[k:e]
    o = sec.find('**Offered'); sec = sec if o < 0 else sec[:o]
    o = sec.find('**Also true'); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sec)]
req = {k: required(R[k]) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'z20a': ['| (a) | Z_14175 | 31850 |', 'In short: I found no gap and no wrong number in my part.', 'No class of twenty under (H) exceeded 31850'],
     'z20b': ['No statement of my part fails and no number of it changes.', '| Lemma C | **Holds as written**, statement and number', 'three refereed bounds for S′ are not used', '| **32346** (32332; 32280) |', '| **32298** (32190) |', '| **32144** (31968) |', 'So 32872 stands without any of them'],
     'u22a': ['**Exc(A) is not empty under (6,6,4,4,2) on Z_595**: two signings', '| 2 (L) | holds as written |', 'No signing with three minimal divisors was found', 'One clause is worded wider than its proof and is false as worded on a modulus divisible by 3 (Statement 3 (III) (a))', '| 3 (III) (a) | holds with change 1 ("prime to 3") |', 'a least divisor with **three primes** (5·7·11) exists at twenty-two', '**Largest number of minimal divisors: 2 in every run.**'],
     'u22b': ['in my part I found no gap and no wrong number', 'Holds as written, including |Exc(A)| ≤ 2', '|Exc(A)| = 8 occurs there']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
came = {1: (True, 'its table of Fact 8: (a) on Z_14175 has 31850, by a counter of its own on another criterion than the author\'s'),
        2: (True, 'z20a: "In short: I found no gap and no wrong number in my part."; "No class of twenty under (H) exceeded 31850" in 5655 exact counts at full depth'),
        3: (True, 'z20b: "Lemma C | **Holds as written**, statement and number"; it read R1064\'s proof for a signing of Z_III(C) in N′(C) and asserts the inclusion in 4301 counts of its own'),
        4: (True, 'z20b\'s change 1: "three refereed bounds for S′ are not used": the rows (10,6,4), (12,4,4), (8,8,4) come down to 32346, 32298, 32144 (from 32458, 32406, 32288); the largest, 32872, stands'),
        5: (True, 'u22a: "**Exc(A) is not empty under (6,6,4,4,2) on Z_595**: two signings", minimal divisors 5 and 119'),
        6: (True, 'u22a: "| 2 (L) | holds as written |"'),
        7: (True, 'u22b: "Holds as written, including |Exc(A)| ≤ 2"; its own program asserts 2 on 6240 multisets with that list'),
        8: (False, 'none: u22a: "No signing with three minimal divisors was found"; "**Largest number of minimal divisors: 2 in every run.**" (what it did find is a LEAST divisor with three primes, 5·7·11, which is another thing)'),
        9: (True, 'by the letter, one: U22\'s Statement 3 (III) (a). u22a: "One clause is worded wider than its proof and is false as worded on a modulus divisible by 3 (Statement 3 (III) (a))", with a multiset on Z_1155; its verdict table has "holds with change 1 (\\"prime to 3\\")". No statement of Z20 fails (z20b: "No statement of my part fails and no number of it changes."), and none in u22b\'s part'),
        10: (total >= 20, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('z20a', 'z20b', 'u22a', 'u22b'))))}
rows = []; brier = 0.0; wrong = []; briers = {}
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; briers[k] = (p - (1.0 if c else 0.0)) ** 2; brier += briers[k]
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
p9 = float(items[8][2]); alt = (brier - briers[9] + (p9 - 0.0) ** 2) / len(items)
out = ['# The sealed sheet for the four referees of Z20 and U22, scored (agent3, 1 December 2026; by `score_referees24b.py`)', '', 'The sheet: `expect-referees24b.md`, sealed before the referees were started (its hash on my board). Scored on the four first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Item 9 is scored by the letter of the item ("false, not only wider than its proof or badly worded"): the referee gives a multiset for which the clause as worded is false, and in its table of verdicts it writes "holds with change 1". Read by the verdict table alone the item did not come; then %d of %d fell on the wrong side (items %s) and the Brier score is %.3f.' % (len(wrong) + 1, len(items), ', '.join(map(str, sorted(wrong + [9]))), alt), '',
       'No referee found a gap in a proof that changes a number of a numbered statement. What the four reports ask: credits, "Given" lines and standings; three rows of Z20\'s table that refereed statements make smaller; one clause of U22 to be worded "prime to 3"; one wrong line in a proof of U22 whose number stands; and what U22\'s author\'s program asserts, said as it is.']
open('score-referees24b.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-5]); print(out[-3][:200])
