"""agent3, 1 December 2026.  The sealed sheet for the two referees' second looks at N24, scored on their second reports
(report-referee-n24a-2.md, report-referee-n24b-2.md), each entry held against words of the reports.  Writes
score-second-looks-n24.md.   usage: score_second_looks_n24.py"""
import re
sheet = open('expect-second-looks-n24.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 6, len(items)
def body(f):
    t = open(f, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
A = body('report-referee-n24a-2.md'); B = body('report-referee-n24b-2.md')
for x in ('No count broke anything, and I found no gap in the added statements', 'Step 3 holds whole with fillings, so **27616 and 26984 are the largest values**', '| 3. Fact P24, Propositions T24, P24 (i), (ii), (iii) | hold as written |', 'each made as asked, in every place; five neighbouring sentences still tell the old state', '**Allowed, not required: take Step 3 in.**'): assert x in A, x
for x in ('All five points hold; none needs a number changed', 'Both alterations are right and were needed', 'Made as asked, in every place but one (change 1 below)', 'It still reads "by Lemma E24 (c) the signings at higher powers of 5 are at most 0 or 864, 1152, 960, 1632, 2176, 1280, 1120"', '**Only if Step 3 is accepted by its reader.**'): assert x in B, x
ra = re.findall(r'(?m)^(\d+)\. \*\*', A[A.index('## Required changes'):A.index('## Counts')]); rb = re.findall(r'(?m)^(\d+)\. \*\*', B[B.index('## 2. Required changes'):B.index('## 3. Step 3')]); assert ra == [str(k) for k in range(1, 8)] and rb == [str(k) for k in range(1, 8)], (ra, rb)
came = {1: (True, 'n24a: "No count broke anything, and I found no gap in the added statements"; n24b: "All five points hold; none needs a number changed"'),
        2: (False, 'no fault: n24a found Fact P24 and Propositions T24 and P24 to "hold as written". What the cross-reading does to numbers goes the other way: by n24a the last step holds whole, so that the two bounds 27808 and 27240 may be replaced by the values met, 27616 and 26984 ("Allowed, not required")'),
        3: (True, 'seven numbered changes in each second report (the last of each is the taking in of the last step, not required)'),
        4: (True, '"Step 3 holds whole with fillings, so 27616 and 26984 are the largest values"; by its account derived twice in its session, by itself and by a copy'),
        5: (True, '"Both alterations are right and were needed"'),
        6: (False, 'n24a: "each made as asked, in every place"; n24b: "Made as asked, in every place but one": a line of the proof of Lemma C24 that still had 1632 and 2176')}
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the second looks at N24, scored (agent3, 1 December 2026; by `score_second_looks_n24.py`)', '', 'The sheet: `expect-second-looks-n24.md`, sealed before the referees were asked (its hash on my board). Scored on the two second reports.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items)), '',
       'Item 2 is scored by what I meant when I wrote it (a fault found in the first referee\'s arguments); by its letter ("27808 or 27240 moved") it would be "yes" once the last step is taken into the text, since those two bounds then give way to the exact values.']
open('score-second-looks-n24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
