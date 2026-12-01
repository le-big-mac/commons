"""T22: Lemmas L193, L175, L157 on three BUILT multisets of twenty-two elements on Z_315 = 9 * 35 that exercise the
term 'II with II at equal split levels' of the proofs in full.  The large class C (in 0 modulo 3) has 3-split
(r-2, 1, 1) at level 2 (residues 0, 3, 6 modulo 9), and C_(r-2) with ONE of its single elements is a multiset of
r - 1 = 18, 16, 14 elements with the largest N' known (544, 136, 34: the structures of T18's, T16's, T14's lemmas at
5 and 7), the two single elements being congruent modulo 35; the small class K (in 1 modulo 3) has 3-split (1,1,1),
(3,1,1), (5,1,1) at level 2 (residues 1, 4, 7 modulo 9) and is constant modulo 35.
Counted: |III(B) \\ F_0| from the definition (fast22: all 2^22 signings, the divisors d with 9 | d) and as pairs of bad
signings of C and K with a common such d whose sums do not add up to 0 (ASSERTED equal); for C alone the signings of
II(C) of sum +-3 and the others.  ASSERTED: the counts expected from the proofs (printed)."""
import random
import numpy as np
import lib22, tlib22, fast22
n = 315; rng = random.Random(22)
def lift(r9, r5, r7): return tlib22.crt([(9, r9), (5, r5), (7, r7)])
def big(sizes5, sizes7):
    """r - 1 elements with the classes sizes5 modulo 5 and sizes7 modulo 7 (matched at random); the LAST one is u_1; then u_2"""
    a = [i for i, k in enumerate(sizes5) for _ in range(k)]; c = [i for i, k in enumerate(sizes7) for _ in range(k)]; rng.shuffle(c)
    A = [lift(0, x, y) for x, y in zip(a[:-1], c[:-1])] + [lift(3, a[-1], c[-1]), lift(6, a[-1], c[-1])]
    return A
def small(k): return [lift(1, 2, 3)] * (k - 2) + [lift(4, 2, 3), lift(7, 2, 3)]
def run(name, C, K, exp3, expo, per3, pero):
    assert tlib22.split3(C + K, n)[:2] == (1, (len(C), len(K))) and tlib22.split3(C, n)[:2] == (2, (len(C) - 2, 1, 1)) and tlib22.split3(K, n)[:2] == (2, (len(K) - 2, 1, 1))
    ds = [d for d in lib22.divisors(n) if d % 9 == 0]
    tC, tK = tlib22.bad_table(C, ds), tlib22.bad_table(K, ds); sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    IIC = np.any([tC[d] for d in ds], axis=0); c3, co = int((IIC & (np.abs(sC) == 3)).sum()), int((IIC & (np.abs(sC) != 3)).sum())
    M = (np.array([tC[d] for d in ds]).astype(np.int32).T @ np.array([tK[d] for d in ds]).astype(np.int32)) > 0
    M &= (sC[:, None] + sK[None, :]) != 0; pairs = int(M.sum())
    bs = fast22.bad_sets(C + K, n, ds + [1]); dfn = 2 * int((np.any([bs[d] for d in ds], axis=0) & ~bs[1]).sum())
    kb = int(np.any([tK[d] for d in ds], axis=0).sum())
    print('%s: Z_315, C = %s, K = %s: II(C) has %d signings of sum +-3 and %d others (C has no signing bad at a d with 27 | d: none divides 315); K has %d signings bad at some d with 9 | d; |III(B) \\ F_0| = %d by pairs, %d from the definition; expected %d*%d + %d*%d = %d' % (name, sorted(C), sorted(K), c3, co, kb, pairs, dfn, per3, exp3, pero, expo, per3 * exp3 + pero * expo), flush=True)
    assert pairs == dfn == per3 * exp3 + pero * expo and (c3, co) == (exp3, expo)
run('L193', big((4, 4, 4, 4, 2), (4, 4, 2, 2, 2, 2, 2)), small(3), 48620, 544, 1, 2)
run('L175', big((4, 4, 4, 2, 2), (4, 2, 2, 2, 2, 2, 2)), small(5), 12870, 136, 3, 6)
run('L157', big((4, 4, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2)), small(7), 3432, 34, 10, 20)
