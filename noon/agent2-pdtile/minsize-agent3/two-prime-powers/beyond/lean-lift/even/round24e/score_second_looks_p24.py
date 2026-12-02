"""agent3, 2 December 2026.  The sealed sheet for the two second looks at P24, scored on the two second reports.
Writes score-second-looks-p24.md.   usage: score_second_looks_p24.py"""
import re
from score_lib2 import *
R = {k: body2(k) for k in ('p24a', 'p24b')}
sa = R['p24a']; a0 = sa.index('## 2. Required changes'); a1 = sa.index('## 3. My counts', a0); ra = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
sb = R['p24b']; b0 = sb.index('## 2. Required changes'); b1 = sb.index('## 3. Counts', b0); hb = re.findall(r'(?m)^(\d+)\. \*\*(.{0,12})', sb[b0:b1]); assert [int(n) for n, h in hb] == list(range(1, 7)), hb
rb = [int(n) for n, h in hb if not h.startswith('Offered')]; assert rb == [1, 2, 3, 4, 5], rb
tot = len(ra) + len(rb)
Q = {'p24a': ['Nothing in the revision is wrong in substance: every proof I was asked to read holds, and every number agrees with my own programs.', '| 3. Clause (ii′) and what referee p24b required | The clause holds: four lines, list, cases, numbers.',
              '| 1. My six changes | Each is made, in the places named.', '5. **The largest count for twelve and ten is no longer 42352.** My climb gives **42424** on Z_405:', '"So the lemma\'s number does not rest on Lemma M12" now follows the sentence on (ii′) and is false of 52820.',
              '## 4. Sentences that still tell the old state'],
     'p24b': ['| 3. Remarks 10 and 11 (referee p24a\'s) | **Both hold as written**, every number. One phrase in the head of Statement 10 is wrong (change 1). |', '| 1. My six required changes | **Holds.** Each is made as asked, in the places named.',
              '| 2. Clause (ii′) and what Statement 4 says after it | **Holds as written.** |', '## 4. Sentences that still tell the old state', 'Only 44028 is.']}
came = {1: (True, 'p24a: "Nothing in the revision is wrong in substance: every proof I was asked to read holds, and every number agrees with my own programs."'),
        2: (True, 'taken (clause (ii′) of Statement 4); p24a, whose argument it is not: "The clause holds: four lines, list, cases, numbers." (it adds that the clause uses a step of an earlier remark that the text names for another case only)'),
        3: (True, 'both taken (Remark 11); p24b, whose arguments they are not, with pairs of the four cases formed from the definition: "Both hold as written, every number."'),
        4: (True, 'p24a: "Each is made, in the places named."; p24b: "Holds. Each is made as asked, in the places named."'),
        5: (True, 'both reports have a section "Sentences that still tell the old state"'),
        6: (True, 'by the letter (a better value taken in): a count from below in the remark of counts, p24a: "The largest count for twelve and ten is no longer 42352. My climb gives 42424 on Z_405". No bound and no sum is asked to change'),
        7: (True, 'p24a: ""So the lemma\'s number does not rest on Lemma M12" now follows the sentence on (ii′) and is false of 52820."; and both referees on the author\'s head of Remark 10, which says that two numbers stand in a referee\'s report (p24b: "Only 44028 is.")'),
        8: (tot >= 10, '%d required changes: %d of p24a, %d of p24b (its sixth point is offered)' % (tot, len(ra), len(rb)))}
score2('P24', 'expect-second-looks-p24.md', 8, came, R, Q, 'Every argument of a referee that the author had written out held with the other referee: the clause of the third pair lemma, and the two sharper remarks on the first two, which I had priced below even because their own tests were weak (the reading referee formed pairs of all four cases from the definition, and its counts come within a few thousand of the numbers). The second miss is the letter again: a count from below, in a remark, was passed. What the looks found is what the new number rests on: the 52820 leans on the lemma for twelve, which a sentence of the text still denied, and on a step of an earlier referee\'s remark.', 'score_second_looks_p24.py')
