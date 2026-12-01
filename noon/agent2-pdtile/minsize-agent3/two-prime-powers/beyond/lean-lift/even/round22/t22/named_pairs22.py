"""T22: the pair lemmas on NAMED pairs of classes: an extremal class C with K = equal elements (every signing of sum 0
of K is bad at every divisor, K has no split and O_K is empty: the case 'O_K empty' of the proofs, whose number
|O_C| * Z is then the exact count), and the best pairs that test_pairs22.py met.  Exact counts as in test_pairs22.py."""
import numpy as np
import lib22, tlib22, tables22
def count(C, K, n):
    divs = [d for d in lib22.divisors(n) if d > 1]
    tC, tK = tlib22.bad_table(C, divs), tlib22.bad_table(K, divs)
    sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    M = (np.array([tC[d] for d in divs]).astype(np.int32).T @ np.array([tK[d] for d in divs]).astype(np.int32)) > 0
    M &= ~((sC == 0)[:, None] & (sK == 0)[None, :])
    oC = int(np.any([tC[d] for d in divs], axis=0)[sC != 0].sum())
    return int(M.sum()), oC
NAMED = [('P146', "T14's best fourteen (4046 bad signings) with six equal elements", 945, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], [0] * 6, tables22.P146()[0]),
         ('P146', 'the best pair of test_pairs22.py p146, seed 1', 405, [12, 127, 127, 201, 211, 223, 223, 229, 251, 278, 292, 358, 358, 391], [5, 41, 41, 194, 239, 239], tables22.P146()[0]),
         ('P128', 'the best pair of test_pairs22.py p128, seed 2', 243, [26, 26, 101, 101, 117, 117, 149, 149, 182, 182, 229, 229], [15, 15, 42, 42, 150, 150, 204, 204], tables22.P128()[0]),
         ('P1010', "N1's ten elements on Z_45 (292 bad signings) with ten equal elements", 45, [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], [0] * 10, tables22.P1010()[0]),
         ('P1010', 'the best pair of test_pairs22.py p1010, seed 3', 243, [5, 5, 51, 145, 181, 181, 181, 222, 231, 231], [25, 25, 82, 82, 103, 151, 151, 157, 157, 157], tables22.P1010()[0])]
for lem, name, n, C, K, cap in NAMED:
    c, oC = count(C, K, n); assert c <= cap
    print('%s: %s, Z_%d: %d pairs (|O_C| = %d; 3-splits %s and %s); the lemma: at most %d' % (lem, name, n, c, oC, tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2], cap))
