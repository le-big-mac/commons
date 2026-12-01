"""Role O23, after the referee's report.  Writes text/metr.md: the clause table of the added statements and whether
each new constant is met, with the numbers taken from the output of the run after the report (test-o23r-41.out) and
from recount-r.out."""
import ast, re
ls = open('test-o23r-41.out').read().rstrip('\n').split('\n')
mx = ast.literal_eval([l for l in ls if l.startswith('  the largest met: ')][0][len('  the largest met: '):])
rc = open('recount-r.out').read()
assert '237842 bad signings' in rc and '|N_7(B)| (bad at 7 or at 35) = 49132' in rc and 'at 35: (1458, 1458)' in rc
def met(v, bound): return 'met' if v == bound else 'not met (the largest met in this run: %d)' % v
text = '''**What is asserted of the added statements, clause by clause.**

| statement | clause | asserted by a program? |
|---|---|---|
| Proposition R1 | 237842, by least divisor | counted (`recount_r.py`); by the report also by the referee's two counters |
| Proposition R2 | N_7(B) at most 49132; N(B) at most 199482 if not heavy at 5; (O2): the count at most 904914 + N′(D) | yes, in every multiset of the run; the multiset with 49132 counted (`recount_r.py`) |
| Proposition R3 | B heavy at 5: the part of N_7(D) that is not pure at most 3432, N′(D) at most 5400; (O3) with another structure of 7: the count at most 934398 | yes, for D = B less u_2 |
| Proposition R4 | each level of 7 of D outside sum 0 at most the number of its structure with 1458 at (4,3^6), at most 3466; where levels of 5 above the lowest have signings outside sum 0: all classes modulo 5^i of even size, and at most 544 such signings; N_5(D) outside sum 0 at most 8236; N′(D) at most 19066; (O2): the count at most 923980 | yes, for every D counted |
| Remark R5 | ((15,3,1^5); 0) with more than 933720: S_3 in T_7 and in T_5, S_5 in T_7 | yes |
| Proposition R6 | the row (15,5,3): II at most 441590, the count at most 753920 | yes |
| Remark R7 | 1458 signings bad at 35, all outside sum 0 | counted (`recount_r.py`) |
| Statement 19 | (O2) given N22's Lemma N22 | not asserted (it is given another text); no D with more than 8206 was met |

**Whether each new constant is met** (from the run above and `recount-r.out`): 237842 is met (a count); 49132 is met (the referee's multiset; in the run the largest |N_7(B)| with B heavy at 7 and not at 5 is %d); 3432 for the part of N_7(D) that is not pure is %s; 5400 is not met (the largest |N′(D)| with B heavy at 5 in this run: %d); 1458 at the shape (4,3^6) is met (the count, and in the run the largest level of that shape has %d); 544 is %s; 8236 is not met (the largest |N_5(D) outside sum 0|: %d); 19066 is not met (the largest |N′(D)|: %d); 923980 and 934398 are not met (the largest counts in (O2) and in (O3) with another structure of 7 in this run: %d and %d); 441590 is %s; 753920 and 933720 are bounds for counts and are not met as such.''' % (
    mx['N7_h7not5'], met(mx['K_rest'], 3432), mx['ND_E5'], mx['D43_level'], met(mx['D5out_higher'], 544), mx['D5out'], mx['ND'], mx['cnt_not5'], mx['cnt_o3_other'], met(mx['II_1553'], 441590))
open('text/metr.md', 'w').write(text + '\n')
print('text/metr.md written')
