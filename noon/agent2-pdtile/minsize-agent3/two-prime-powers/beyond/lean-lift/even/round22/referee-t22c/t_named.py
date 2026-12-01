# Built pairs of classes and built classes of ten (referee's constructions), counted from the definition.
import refcnt as R, refgen as G
def lift(base, A, n):
    """the multiset A of Z_base on Z_n (base | n): the same residues at the prime powers of base, the higher digits 0"""
    M = G.getmod(n); fb = R.factor(base)
    return sorted(G.elem(M, {p: (a % p ** fb.get(p, 0) if p in fb else 0) for p in M.f}) for a in A)
def three(n, x3, others=None):
    M = G.getmod(n); base = {p: 0 for p in M.f if p != 3} if others is None else dict(others)
    return sorted(G.elem(M, {**base, 3: x}) for x in x3)
def show(tag, n, C, K, sizes):
    S, T = G.stat(n, C), G.stat(n, K); v = R.pair_count(S, T); cap, name = G.CASE[sizes][0](S, T)
    assert v <= cap
    print("%s: Z_%d C = %s (level %s, 3-split %s, |O_C| = %d), K = %s (level %s, 3-split %s, |O_K| = %d): %d pairs; its case '%s' has %d; the lemma %d" % (tag, n, C, S.j, S.sp, S.nO, K, T.j, T.sp, T.nO, v, name, cap, G.CASE[sizes][1]))
    return v
T14 = [97,97,127,127,298,298,469,469,481,481,500,500,870,870]; T12 = [5,5,22,22,26,26,27,27,29,29,38,38]; N10 = [2,9,15,18,20,21,22,31,33,39]
# P146
C = lift(945, T14, 2835)
show("P146 a (six equal)", 2835, C, three(2835, [0]*6), (14, 6))
show("P146 b (K = (2,2,2) below every level of C)", 2835, C, three(2835, [0,0,27,27,54,54]), (14, 6))
show("P146 c (K = (2,2,2) at level 3)", 2835, C, three(2835, [0,0,9,9,18,18]), (14, 6))
show("P146 d (K = (2,2,2) at level 1, C one class modulo 3)", 2835, sorted(3 * c for c in T14), three(2835, [0,0,1,1,2,2]), (14, 6))
C5 = lift(945, T14, 8505)
show("P146 e (K = (3,3) at level 4, threes (1,1,1) at level 5)", 8505, C5, three(8505, [0,81,162,27,108,189]), (14, 6))
show("P146 f (K = (2,2,2) at level 4, pairs split at level 5)", 8505, C5, three(8505, [0,81,27,108,54,135]), (14, 6))
# P128
C = lift(45, T12, 405)
show("P128 a (eight equal)", 405, C, three(405, [0]*8), (12, 8))
show("P128 b (K = (4,2,2) below every level of C)", 405, C, three(405, [0,0,0,0,27,27,54,54]), (12, 8))
show("P128 c (the author's best)", 1215, [135,135,594,594,702,702,729,729,783,783,1026,1026], [495,495,945,945,945,945,990,990], (12, 8))
C = lift(45, T12, 1215)
show("P128 d (K = (4,2,2) at level 4, four (2,2) at level 5)", 1215, C, three(1215, [0,0,81,81,27,27,54,54]), (12, 8))
# P1010
C = lift(45, N10, 405)
show("P1010 a (ten equal)", 405, C, three(405, [0]*10), (10, 10))
show("P1010 b (K = (6,2,2) at level 3, six (2,2,2) at level 4)", 405, C, three(405, [0,0,27,27,54,54,9,9,18,18]), (10, 10))
Cp = sorted(2 * [G.elem(G.getmod(405), {3: x, 5: y}) for x, y in zip([0,3,6,1,2], [0,1,2,3,4])])
show("P1010 c (C five pairs; K as in b)", 405, Cp, three(405, [0,0,27,27,54,54,9,9,18,18]), (10, 10))
show("P1010 d (K = (6,2,2) at level 1, six (2,2,2) at level 2; C = 9 * N1's ten)", 405, sorted(9 * c for c in N10), three(405, [0,0,3,3,6,6,1,1,2,2]), (10, 10))
C5 = lift(45, N10, 1215)
show("P1010 e (K = (6,2,2) at level 3, six (2,2,2) at level 4, pairs split at 5)", 1215, C5, three(1215, [0,81,27,108,54,135,9,9,18,18]), (10, 10))
# classes of ten for Lemma M10 (b)
for tag, n, A in [("(7,3): seven (5,1,1) and three (1,1,1) at one level", 9, [0,0,0,0,0,3,6,1,4,7]),
                  ("(5,5): two classes (3,1,1), each with five residues modulo 5", 45, [G.elem(G.getmod(45), {3: x, 5: y}) for x, y in zip([0,0,0,3,6,1,1,1,4,7], [0,1,2,3,4,0,1,2,3,4])]),
                  ("(5,3,2)", 27, [0,0,0,9,18,1,10,19,2,2]), ("(4,3,3)", 27, [0,0,0,0,1,10,19,2,11,20])]:
    S = G.stat(n, sorted(A)); print("M10 %s: Z_%d %s: 3-split %s, Z>= %d (in II %d, in III %d); the lemma's number %d; |O| = %d" % (tag, n, sorted(A), S.sp, S.nZge, S.nIIz, S.nIIIz, G.M10[S.sp], S.nO))
