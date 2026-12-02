"""agent3, 2 December 2026.  The sealed sheet for the two second looks at R10104, scored on the two second reports.
Writes score-second-looks-r10104.md.   usage: score_second_looks_r10104.py"""
import re
from score_lib2 import *
R = {k: body2(k) for k in ('r10104a', 'r10104b')}
sa = R['r10104a']; a0 = sa.index('## 2. Required changes'); a1 = sa.index('## 3. Counts', a0); ra = [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
sb = R['r10104b']; b0 = sb.index('## 2. Required changes'); b1 = sb.index('## 3. My counts', b0); rb = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sb[b0:b1])]; assert rb == list(range(1, len(rb) + 1)), rb
tot = len(ra) + len(rb)
Q = {'r10104a': ['**All four points need small changes of wording; no number of a numbered statement is wrong.**', '**Point 1, my five changes: made, with three changes needed.**', '- The clause of Lemma S10104⁺: holds. Both formulas hold over every marking by my program.',
                 'In (4), "the coordinator\'s has 1112 beside 30928": the coordinator\'s multiset has 30920; 30928 is the author\'s form with 11.', 'False of one walk: part 3.3 has the walk from b1\'s 3-trees on Z_2835, which has the prime 7.',
                 '## 4. Sentences that still tell the old state', 'Argument S is told as it is.'],
     'r10104b': ['| 3. Statement 1ᴿ (at most 11076 pairs, attained) | **holds as written.** I assumed it wrong and found no gap; 11076 is attained by my own count on the modulus of ten primes. Two small changes (1 and 6). |',
                 '| 1. My six changes | **made**, each in the places named; no neighbouring sentence is made false. Two small changes of wording (changes 2 and 4 below). |', '## 4. Sentences that still tell the old state',
                 'The steps (R1) to (R3) are asserted only in sub-case (iii): 3040 of the 18265', 'Argument S is named as not taken, in part 0 and in part 7.']}
came = {1: (True, 'r10104a: "no number of a numbered statement is wrong"; r10104b: Statement 1ᴿ and the two lemmas hold'),
        2: (True, 'taken (Statement 1ᴿ); r10104b, whose argument it is not: "holds as written. I assumed it wrong and found no gap; 11076 is attained by my own count on the modulus of ten primes."'),
        3: (True, 'taken as a clause; r10104a, whose bound it is not: "The clause of Lemma S10104⁺: holds. Both formulas hold over every marking by my program."'),
        4: (False, 'not taken, as asked: r10104b: "Argument S is named as not taken, in part 0 and in part 7."; r10104a: "Argument S is told as it is."'),
        5: (True, 'r10104a: "my five changes: made, with three changes needed"; r10104b: "My six changes | made, each in the places named; no neighbouring sentence is made false."'),
        6: (True, 'both reports have a section "Sentences that still tell the old state"'),
        7: (True, 'by the letter, in the remark of counts: a wrong number beside a multiset (r10104a: "In (4), "the coordinator\'s has 1112 beside 30928": the coordinator\'s multiset has 30920; 30928 is the author\'s form with 11."). No bound and no sum of the added statements is asked to change'),
        8: (True, 'in sentences that the author wrote around the referees\' counts (r10104a: "False of one walk: part 3.3 has the walk from b1\'s 3-trees on Z_2835, which has the prime 7.") and in its account of its tests (r10104b: "The steps (R1) to (R3) are asserted only in sub-case (iii): 3040 of the 18265")'),
        9: (tot >= 10, '%d required changes: %d of r10104a, %d of r10104b' % (tot, len(ra), len(rb))),
        10: (False, 'none; the three multisets were recounted by both')}
score2('R10104', 'expect-second-looks-r10104.md', 10, came, R, Q, 'The argument that makes the lemma\'s number exact at 11076 stood with the referee who had not drawn it, with the sources looked up, pairs of its sub-cases formed from the definition and the pair on ten primes counted again; the weight bound stood the other way round. The one miss is the letter once more: a count beside a multiset in a remark was wrong by 8. For the third time in this round a referee corrected a sentence of its own first report that the author had copied (a count that had lost its condition), and both referees say of the sentence on the trade of two pieces, which was the second referee\'s wording, that it is a comparison of two multisets and no rule.', 'score_second_looks_r10104.py')
