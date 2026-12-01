"""T22: Lemmas L193, L175, L157 on five BUILT multisets of twenty-two elements on Z_945 = 27 * 35 that exercise the terms
of the proofs at UNEQUAL split levels (named_l22.py has equal levels):
 U1 (L157): K of 3-split (5,2) at level 2 (its class of five (3,1,1) at level 3, its pair two equal elements), C of 3-split (13,1,1) at level 3 with N' = 34 for C_13 + u_1:
            j_K < j_C, the signings of III(K) with those of II(C)
 U2 (L157): K (5,1,1) at level 3; C (13,2) at level 2, its class of thirteen (11,1,1) at level 3, its pair two equal elements: j_K > j_C, II(K) with III(C)
 U3 (L175): K (3,2) at level 2 (its class of three (1,1,1) at level 3); C (15,1,1) at level 3 with N' = 136 for C_15 + u_1: j_K < j_C, III(K) with II(C)
 U4 (L175): K (3,1,1) at level 3; C (15,2) at level 2, its class of fifteen (13,1,1) at level 3: j_K > j_C, II(K) with III(C)
 U5 (L193): T (1,1,1) at level 3; C (17,2) at level 2, its class of seventeen (15,1,1) at level 3
Counted: |III(B) \\ F_0| from the definition (fast22: all 2^22 signings, the divisors d with 9 | d) and by pairs (ASSERTED
equal); ASSERTED: the count expected from the proof's terms, and at most the number of the case."""
import random
import numpy as np
import lib22, tlib22, fast22, tables22
n = 945; rng = random.Random(23)
def el(r27, r5=2, r7=3): return tlib22.crt([(27, r27), (5, r5), (7, r7)])
def struct(sizes5, sizes7, r27s):
    """elements with the classes sizes5 modulo 5 and sizes7 modulo 7 (matched at random) and the residues r27s modulo 27, in this order; then one more element with the residues of the last one modulo 35 and the residue r27s[-1] modulo 27"""
    a = [i for i, k in enumerate(sizes5) for _ in range(k)]; c = [i for i, k in enumerate(sizes7) for _ in range(k)]; rng.shuffle(c)
    return [el(r, x, y) for r, x, y in zip(r27s[:-1], a, c)] + [el(r27s[-1], a[-1], c[-1])]
def run(name, lemma, C, K, expected, cap, want):
    assert tlib22.split3(C + K, n)[:2] == (1, (len(C), len(K))) and (tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2]) == want, (tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2])
    ds = [d for d in lib22.divisors(n) if d % 9 == 0]
    tC, tK = tlib22.bad_table(C, ds), tlib22.bad_table(K, ds); sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    M = (np.array([tC[d] for d in ds]).astype(np.int32).T @ np.array([tK[d] for d in ds]).astype(np.int32)) > 0
    M &= (sC[:, None] + sK[None, :]) != 0; pairs = int(M.sum())
    bs = fast22.bad_sets(C + K, n, ds + [1]); dfn = 2 * int((np.any([bs[d] for d in ds], axis=0) & ~bs[1]).sum())
    print('%s (%s): 3-splits %s of C and %s of K: |III(B) \\ F_0| = %d by pairs, %d from the definition; expected %s; the number of the case: %d' % (name, lemma, want[0], want[1], pairs, dfn, expected, cap), flush=True)
    assert pairs == dfn == eval(expected.split('=')[0].replace('·', '*')) <= cap
L157 = tables22.L157(2796)[1]; L175 = tables22.L175()[1]
# U1: C: thirteen in 0 modulo 27, u_1 in 9, u_2 in 18; C_13 + u_1 has (4,4,2,2,2) modulo 5 and (2^7) modulo 7
C = struct((4, 4, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2), [0] * 13 + [9, 18]); K = [el(1)] * 3 + [el(10), el(19)] + [el(4)] * 2
run('U1', 'L157', C, K, '6·3432 + 12·34 = 21000', L157[(5, 2)][0], ((3, (13, 1, 1)), (2, (5, 2))))
C = [el(0)] * 11 + [el(9), el(18)] + [el(3)] * 2; K = [el(1)] * 5 + [el(10), el(19)]
run('U2', 'L157', C, K, '10·1848 = 18480', L157[(5, 1, 1)][2], ((2, (13, 2)), (3, (5, 1, 1))))
C = struct((4, 4, 4, 2, 2), (4, 2, 2, 2, 2, 2, 2), [0] * 15 + [9, 18]); K = [el(1), el(10), el(19)] + [el(4)] * 2
run('U3', 'L175', C, K, '2·12870 + 4·136 = 26284', L175['K (3,2), j_K < j_C'], ((3, (15, 1, 1)), (2, (3, 2))))
C = [el(0)] * 13 + [el(9), el(18)] + [el(3)] * 2; K = [el(1)] * 3 + [el(10), el(19)]
run('U4', 'L175', C, K, '3·6864 = 20592', L175['K (3,1,1), j_K > j_C'], ((2, (15, 2)), (3, (3, 1, 1))))
C = [el(0)] * 15 + [el(9), el(18)] + [el(3)] * 2; K = [el(1), el(10), el(19)]
run('U5', 'L193', C, K, '1·25740 = 25740', 2 * 57346, ((2, (17, 2)), (3, (1, 1, 1))))
