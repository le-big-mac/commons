"""agent3, 1 December 2026.  The sealed sheet for the two referees of N24, scored on their first reports
(report-referee-n24a.md, report-referee-n24b.md); what came is entered here, each held against words of the reports;
the count of required changes is made by the program.  Writes score-referees-n24.md.   usage: score_referees_n24.py"""
import re
sheet = open('expect-referees-n24.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
def body(f):
    t = open(f, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
A = body('report-referee-n24a.md'); B = body('report-referee-n24b.md')
def required(t):
    k = t.index('## 2. Required changes'); e = t.index('## 3. Recomputations'); sec = t[k:e]
    o = sec.find('**Offers'); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sec)]
ra, rb = required(A), required(B); assert ra == list(range(1, 10)) and rb == list(range(1, 8)), (ra, rb)
for x in ('found no gap that changes a number of my part', 'The step that makes 2056 (and not 2048 + 252 + 76) holds on paper', '| Lemma F24 (b) | holds as written |', 'the form ((3,2^10); 1) is missing', 'all ten numbers are attained', 'I read the text whole and the proofs of my part line by line', "T18's Lemma N18 (a)"): assert x in A, x
for x in ('I found no gap in my part: every statement holds as a bound, every table number recomputes, and no exact count of mine breaks a clause', "Lemma O24 is U20's Statement 10 (vi) one size up", 'With the refereed 8 and 32, t″ is 192 and 256, not 240 and 320', 'Lemma C24 must name Lemma E24', '**28552, 27616, 26984, 27096**', 'needs its own referee before any number is changed on its strength', 'No count of mine exceeds the four values'): assert x in B, x
came = {1: (True, 'n24a: "found no gap that changes a number of my part"; n24b: "I found no gap in my part: every statement holds as a bound, every table number recomputes, and no exact count of mine breaks a clause"'),
        2: (True, 'n24b\'s 3 (with the refereed 8 and 32 the numbers t″ are 192 and 256 for 240 and 320, and Lemma O24 has 14942 for 14946) and its 4 (t is 1536 and 2048 for 1632 and 2176); n24a\'s 4 (all ten numbers of Lemma F24 (a) are attained, where the text has four)'),
        3: (False, 'none: n24a: "The step that makes 2056 (and not 2048 + 252 + 76) holds on paper"; its change 3 is on a short form in part 0 that says of every multiset what the lemma proves under the four full groups'),
        4: (False, 'none: "Lemma F24 (b) | holds as written"; 3628 multisets with such signings in its counts, each (7,7,2^5) with exactly 64'),
        5: (len(ra) + len(rb) >= 8, '%d required changes: %d of n24a and %d of n24b' % (len(ra) + len(rb), len(ra), len(rb))),
        6: (True, 'n24b\'s 5 ("Lemma C24 must name Lemma E24") and n24a\'s 8 (the "Given" lines of Lemmas F24 and A24); n24a\'s 5 (a sentence of "The numbers" claims 252 at fifteen elements where 272 is right; no table uses it)'),
        7: (False, 'none: no count of either referee is above 30928 or above 2056'),
        8: (True, 'by its own account, with an argument "of mine that nobody has read": the four maxima are the values that the text met (28552, 27616, 26984, 27096); and with refereed numbers alone two of the bounds come down (27904, 27368)'),
        9: (True, 'n24a: "I read the text whole and the proofs of my part line by line"; n24b gives a verdict on each statement of its part and names as unread only the other referee\'s part and proofs inside earlier texts')}
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the two referees of N24, scored (agent3, 1 December 2026; by `score_referees_n24.py`)', '', 'The sheet: `expect-referees-n24.md`, sealed before the referees were started (its hash on my board). Scored on the two first reports.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Item 8 is scored on the referee\'s own account; its argument for the four maxima is unread, and it says itself that it "needs its own referee before any number is changed on its strength".']
open('score-referees-n24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
