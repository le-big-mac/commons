"""assembles the section "Tests added after the three referees' reports" of part 3 from the new output files (no number of a run typed by hand)"""
import ast
def L(fn): return open(fn).read().rstrip('\n').split('\n')
def cut(x, k): return x if len(x) <= k else x[:k] + ' …'
def block(*parts): return '```\n' + '\n'.join(parts) + '\n```\n'
KEYS = ['divisors 3^j e with 0 < j < j0 counted (Lemma T, first case, asserted)', 'split level 1', 'split level 2', 'largest |Z(C)| met', "Remark W20'': C of 3-split (10,4,2) without a live level of 5: multisets",
        "Remark W20'': largest |Z(C)| met (at most 2160)", "Remark W20''': (6,6,4) with X_W = 2208 and s_C = 0: multisets", "Remark I20': multisets with S > 518", '(9) each pair inside a class, C meets all five: multisets',
        '(9) largest S met there (at most 32)', '(9) a pair over two classes', "(9) largest N'(A) met there", 'under (4,4,4,4,4), C meets all five: largest S', 'outside the five lists (Hypothesis H): largest NP', "(7) Exc not empty for A or A'"]
def rowrun(fn):
    l = L(fn); head, d = l[2].split(': {', 1); d = ast.literal_eval('{' + d)
    return [l[0], l[1], '   of its third line: ' + str({k: d[k] for k in KEYS if k in d})]
ROWB = {(12, 2, 2): 2202, (10, 4, 2): 2208, (8, 6, 2): 2168, (8, 4, 4): 2168, (6, 6, 4): 2226}; bx = {}
for fn in ('rowtest-usual-6.out', 'rowtest-lev2-7.out'):
    for sp, (xw, bad, sc) in ast.literal_eval('[' + L(fn)[3].split(': [', 1)[1]): bx[sp] = max(bx.get(sp, 0), xw)
assert all(bx.get(sp, 0) <= b for sp, b in ROWB.items())
out = ["""### Tests added after the three referees' reports

(All of this section is new and has been read by nobody.) The second referee's change 1 named what the row program as returned did not do: it left out the divisors 3^j·e with 0 < j < j_0, so that "the cover" was not tested and "Bad \\ F_0" at split level 2 was a count given Lemma T's first case. `rows1622.pieces` now counts at those divisors too and ASSERTS that a signing bad at one of them is bad at a divisor prime to 3 (1 included); with that its "BAD" is the count over all divisors. (The referee's own program counts at every divisor: "no failure, on 1047 multisets with split level 2 among others".) The programs as returned are kept as `*.as-returned.py`. New assertions, each for every built multiset to which it applies (the row runs, `rowtest.py` with `rows1622.py`):
- **Lemma T's first case at the divisors 3^j·e, 0 < j < j_0** (so: the cover and Bad \\ F_0 over all divisors; assertion (6), Bad \\ F_0 ≤ 34434, is now a count over all divisors at split level 2 too). The run with seed 7 has every multiset at split level 2.
- **Remark W20′ (i), (ii):** X_W ≤ |Z(C)| ≤ the number of the 3-split of C (2208, 2202, 2168, 2168, 2092; 2028 for every other; for (6,6,4) 2208 + 18), with Z(C) counted from its definition at every divisor; and X_W ≤ 2208 + s_C with the TEXT's s_C (all signings of S′(C) counted in X_W), beside the program's smaller one. *Met:* 2208 for (6,6,4) (the brief's multiset: |Z(C)| = 2208); for the other rows only bounded (the largest values are on the lines). **(iii)** (pairs of equal elements: X_W = |Bad(C) \\ (F_0(C) ∪ N′(C))|): asserted in the family run only (the two row runs were started before that line was added).
- **Remark W20″:** |Z(C)| ≤ 2160 for C of 3-split (10,4,2) without a live level of 5. *Not met* (largest on the lines).
- **Remark W20‴:** for C of 3-split (6,6,4) with X_W = 2208 and s_C = 0 the two classes of six have different split levels. It applied to the brief's multiset and to the placements of the family with X_W = 2208 and s_C = 0, and to no multiset of the two row runs.
- **Remark I20′:** if |S| > 518, A and A′ are both (4,4,4,4,2) at one level of 5 and B has one of the four size lists.
- **Remark H20′ and Remark V18′:** under (4,4,4,4,4) with C meeting all five classes: |S| ≤ 64, and ≤ 32 if each pair lies inside a class; |N′(A)| ≤ 32 if P′ has its elements in two classes. *Met:* 32 and 32.
- In `fam20.py`: a placement with 34434 has P and P′ in ONE class of four modulo 7 (**Remark R20‴ (1)**), and |S| ≤ 32 whenever the two pairs lie in two classes modulo 5.
- In `u18.py` (twenty elements on moduli prime to 15): every signing of E(B) has one kind; its sum is 14 (kind 7), 4 or 18 (kind 11), 6 or 20 (kind 13) (**Remark E20′**); **at most 20 of the kind 11 and at most 6 of the kind 13**, one by one (Fact E20 as changed). *Met:* 20 and 6.
- In `v18.py`: |N′| ≤ 32 (**Remark V18′**). *Met.*
- `named2.py`: the second referee's B_Y (Lemma I20 (c) as changed), the first referee's multisets on Z_1001 (Remark E20′) and on Z_455 (Remark U20), and the split levels of the two classes of six of the brief's multiset (Remark W20‴); each count ASSERTED equal to the number in the text.
- `tables20.py` now ASSERTS also: the kind 11 at most 20 (a subclass of ten with 10 patterns, by (O⁺c)); the arithmetic of Corollary R20-T (34376, 34256, 34248, 34136, 34232, 34170, 34404), of Remark W20″ (2160; 34242), of Remark I20′ (2132) and of Remark R20‴ (2) (32256).
- `uw2.py` (**Remark X**; no counting of signings: an enumeration of the signed multisets u(x) + w(y) with at most twenty elements on the fifteen moduli pq and of the constant ones on the six primes): ASSERTS (a) for every size from 1 to 16, (b) and (c), and that a direct search on Z_35 finds nothing that the enumeration lacks.
- NOT asserted by any program of mine: Corollary R20-T as a statement about N′ (it is a "Given"; the row runs assert Hypothesis H as before, and the largest |N′| met outside the five lists is on their lines and on those of `hcand.py`); T20's numbers 1904, 1842, 2076 one by one; Remark W20′ (iii) outside the family; Remark B.

The outputs (long lines cut; of the third line of a row run the entries named; keys absent from a run were 0 there):
"""]
out.append(block(*[x for fn in ('rowtest-usual-6.out', 'rowtest-lev2-7.out') for x in rowrun(fn)],
                 'the largest X_W met in these two runs, by the 3-split of C (bounds 2202, 2208, 2168, 2168, 2208 + s_C; checked by the assembling program): ' + ', '.join('%s: %d' % (sp, bx.get(sp, 0)) for sp in ROWB),
                 *[cut(x, 240) for x in L('fam20-42.out')],
                 cut(L('e20plan-25.out')[0], 300), *[cut(x, 520) for x in L('e20plan-25.out') if x.startswith(('numbers of signings', 'primes of the bad', 'the kinds'))],
                 *[cut(x, 300) for x in L('v18-2.out')],
                 *[cut(x, 700) for x in L('named2.out')],
                 *[cut(x, 330) for x in L('tables20.out') if x.startswith(('Fact E20, kind 11', 'all assertions'))],
                 *[cut(x, 330) for x in L('uw2.out')[:3]]))
out.append("""**What stays unprobed, after the reports** (by me, and by the referees according to their reports). *The first referee's section 4:* Fact E20 (i) is tested weakly, by me (`two7.py`) and by the referee ("I do not know that my builder could make a signing at the deeper level if one existed"); a minimal divisor with three primes was built by nobody ("The cheapest signed multiset I can see for 385 has 21 elements; that is not a proof"); the prime powers 121 and 169 occur only in the runs on twenty elements at divisors prime to 15. *The third referee's:* the 18 of s_C (the largest met is 8, by all of us); the 34376 of Theorem R20 (iii) is only bounded (the referee's largest: "34272, at (6,4,4,4,2)"); the 64 of Remark H20′ for a pair over two classes (32 met). *The second referee's:* whether the rows (10,4,2), (12,2,2), (8,6,2) reach their numbers ("not met"); 484 and 518 of Lemma I20 (b) were not met. *Mine:* split levels above 2; moduli with 125, 49, 121 in the row; an exhaustive count of twenty elements on any modulus; Hypothesis H beyond built multisets (the referees' searches for a large N′ on Z_175 were, in the third referee's word, "weak"); Remark W20‴ beyond the record and its family; the two full groups of odd sizes at one level of 7 were not built by me (the first referee's run reached all seventeen structures of 7, "two full groups of odd sizes included").
""")
open('r3-after.md', 'w').write('\n'.join(out))
print('r3-after.md written:', sum(len(x) for x in out), 'characters')
