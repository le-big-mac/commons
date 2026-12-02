"""agent3, 2 December 2026.  The sealed sheet for the two second looks at R1464, scored on the two second reports.
Writes score-second-looks-r1464.md.   usage: score_second_looks_r1464.py"""
import re
from score_lib2 import *
R = {k: body2(k) for k in ('r1464a', 'r1464b')}
sa = R['r1464a']; a0 = sa.index('## 2. Required changes'); a1 = sa.index('## 3. What I checked', a0); ra = [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
sb = R['r1464b']; b0 = sb.index('## 3. Required changes'); b1 = sb.index('**Offered, not required.**', b0); rb = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sb[b0:b1])]; assert rb == list(range(1, len(rb) + 1)), rb
tot = len(ra) + len(rb)
Q = {'r1464a': ['Nothing mathematical fails: every added clause holds as written, every sum recomputes, and no assertion of mine failed.', 'One required change is an error that my own first report put into the text: the number 744 is not the text\'s, it stands in R1064.',
                '| 1. My five changes | R2, R3, R4, R5: made as asked, in the places named; none made a neighbouring sentence false. R1: made as asked, and one clause of my own wording is false there (change 1). **Needs a change.** |', '**5. Sentences that still tell the old state.**'],
     'r1464b': ['**Nothing in the revised text breaks.**', '- **(O1) holds.**', '- **(O2) holds.**', '- **(O3) holds by both roads.**', '1. **My eight changes: hold, with two small changes.** Each is made in the places named.',
                '1. **Line 182, last sentence, is false.**', 'The rewording for change 8 added one false sentence (required change 1)', '## 5. Sentences that still tell the old state']}
came = {1: (True, 'r1464b: "Nothing in the revised text breaks."; r1464a: "Nothing mathematical fails: every added clause holds as written, every sum recomputes, and no assertion of mine failed."'),
        2: (True, 'taken (Lemma P⁺ (O1)); r1464b, whose argument it is not, read the proof at its source and counted: "(O1) holds."'),
        3: (True, 'all three taken, and with r1464b: "(O1) holds." "(O2) holds." "(O3) holds by both roads." (one bracket of (O3) is asked to be worded so that its number is not read outside its sub-case)'),
        4: (True, 'r1464b: "My eight changes: hold, with two small changes. Each is made in the places named."; r1464a: each "made as asked", and of the first: "one clause of my own wording is false there": the fault is in what the referee had offered at its first look, not in the making'),
        5: (True, 'both: r1464a\'s change 5 and r1464b\'s section 5, each "Sentences that still tell the old state"'),
        6: (False, 'none: the changes are a credit, a condition, a bracket, sentences'),
        7: (True, 'r1464b: "Line 182, last sentence, is false." ("The rewording for change 8 added one false sentence"); and the closing clause, as the author carried it into part 0 and into a row of the theorem\'s table, lost what it is given (both referees)'),
        8: (tot >= 10, '%d required changes: %d of r1464a, %d of r1464b' % (tot, len(ra), len(rb)))}
score2('R1464', 'expect-second-looks-r1464.md', 8, came, R, Q, 'The six clauses that one referee had offered and the author had written out stood with the other referee, who read the source proof behind the first of them whole and formed the sets from the definition. The finding that both second looks share is a credit, and it corrects the first report itself: "One required change is an error that my own first report put into the text: the number 744 is not the text\'s, it stands in R1064." A referee\'s offered wording is a claim like any other; the other referee found the same number at the same place, by itself.', 'score_second_looks_r1464.py')
