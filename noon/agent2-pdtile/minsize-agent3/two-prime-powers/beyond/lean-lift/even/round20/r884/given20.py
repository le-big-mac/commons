"""R884, added after the report: my "Given" from the table text, held against its FINAL form (round20/t20/result.final.md) and
against its form as returned.  ASSERTED: the hash of the final text; every sentence listed below stands in the final text; the
sentences of (R0), (R4) and of Lemma N20 that I take stand word for word in both forms; |E| and the 1120 recomputed from (R4)."""
import hashlib
from math import comb
FIN = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'; RET = '/home/agent3/lean/lift-check/even/round20/t20/result.as-returned.md'
fin = open(FIN, encoding='utf-8').read(); ret = open(RET, encoding='utf-8').read()
h = hashlib.sha256(open(FIN, 'rb').read()).hexdigest()
assert h == '4f80d7191d8aa93b6986b28d2ebda057940a27ef72986abc8a9f7439992c0956', h
print('the final table text has the hash named by the coordinator:', h)
BOTH = [('(R0)', '- (R0) Bad(B) \\ F_0 ⊂ N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0).'),
        ('(R4), the cover and |E|', '- (R4) Three classes X, Y, Z of even sizes x, y, z: II \\ F_0 lies in E ∪ S′, where E = "the three class sums are equal and not 0", |E| = Σ_(s ≠ 0) C(x, (x+s)/2)·C(y, (y+s)/2)·C(z, (z+s)/2), and S′ is the set of the signings of II outside F_0 whose three sums are not all equal; with t_X = NP(x+y)·NP(x+z)/2 and u_X = min(t_X, NP(x+y)·M(z), NP(x+z)·M(y)) (and t_Y, u_Y, t_Z, u_Z alike): |S′| ≤ min(t_X + t_Y + t_Z, u_X + u_Y + u_Z + min(t_X, t_Y, t_Z)).'),
        ('Lemma N20, 2178', 'For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**'),
        ('Lemma N20 (b), five numbers', 'So |N′(B)| is at most **2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808** for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2).'),
        ('Lemma N20 (c), 2076', '- (c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = **2076** (Lemma C20; crude).'),
        ('Lemma N20, last bullet', '- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;'),
        ('the row (8,8,4) by the Rules', '| (8,8,4) | 26656 | 1120')]
for name, t in BOTH:
    assert t in fin and t in ret, name
    print('stands word for word in the final text and in the text as returned: %s' % name)
ONLY = [('Lemma N20 (a), the changed clause', 'the kinds 11 and 13 can occur in one multiset (then at most 20 + 6 = 26 signings, which occurs)'),
        ('Remark R1, 1906', 'has **|N′(B)| ≤ 1906** (Lemma N20 (c) has 2076)'),
        ('Remark R1 (i), 2048', '(i) **|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5, and 2048 occurs exactly if B is one full group (6,4,4,4,2) at a level of 5 and one full group (4,4,4,2,2,2,2) at a level of 7**'),
        ('Remark R2, 1840', 'If B is one full group (12,2,2,2,2) at a level of 5, then |N′(B)| ≤ 1840, and 1840 occurs'),
        ('the table text\'s own Theorem R884, 34402', '**Every multiset of twenty elements with first split (8,8,4) has at most 34402 bad signings outside F_0, that is at most 219158 in all**'),
        ('its Lemma P88′ in its part 0, 752', 'two classes of eight give at most 752 pairs (T18: 816)'),
        ('the table as it now stands', 'the table now stands at 40 rows closed and 4 open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872'),
        ('the upper end', 'β(20) ≤ 220294/1048576, carried by the row (16,2,2)')]
for name, t in ONLY:
    assert t in fin, name
    print('stands in the final text%s: %s' % ('' if t not in ret else ' (and in the text as returned)', name))
assert 'the kinds 11 and 13 do not occur together, and if a signing' in ret and 'the kinds 11 and 13 do not occur together, and if a signing' not in fin
print('the clause "the kinds 11 and 13 do not occur together" of Lemma N20 (a) stands in the text as returned and not in the final text (I use nothing of (a))')
E = sum(comb(8, (8 + s) // 2) * comb(8, (8 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
NP16, NP12 = 136, 8; M = lambda r: comb(r, r // 2)
tX = NP16 * NP12 // 2; tY = NP16 * NP12 // 2; tZ = NP12 * NP12 // 2
uX = min(tX, NP16 * M(4), NP12 * M(8)); uY = uX; uZ = min(tZ, NP12 * M(8), NP12 * M(8))
r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
assert E == 26656 and r4 == 1120 and (tX, tY, tZ) == (544, 544, 32)
print('|E| by the formula of (R4) for (8,8,4): %d; the bound of (R4) with NP(16) = 136 and NP(12) = 8: %d = 544 + 544 + 32' % (E, r4))
print('no assertion failed: what I take from the table text ((R0), (R4), |E|, and of Lemma N20 the 2178, the six numbers of (b), the 2076 of (c) and "more than 2076 only under (4,4,4,4,4)") stands in its final form with the same numbers')
