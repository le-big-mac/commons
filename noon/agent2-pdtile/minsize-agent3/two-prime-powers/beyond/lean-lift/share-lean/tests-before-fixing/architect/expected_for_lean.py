"""Expected values for the #eval lines of CheckShareAux.lean, from the mirror share_lib.py (exact)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from share_lib import *
V = [3, 5, 7, 9, 11]; n = 5; N = 32
nb = [0] * n
for (a, b) in ((3, 5), (7, 9)):
    i, j = V.index(a), V.index(b); nb[i] |= 1 << j; nb[j] |= 1 << i
g = G(V, nb)
S = lambda m: '{' + ', '.join(str(V[i]) for i in bits(m)) + '}'
M_ = lambda xs: sum(1 << V.index(x) for x in xs)
print('greedy {} =', S(g.g[0]), '; greedy {5} =', S(g.g[M_([5])]), '; greedy {9} =', S(g.g[M_([9])]), '; greedy {5, 9} =', S(g.g[M_([5, 9])]))
print('mis =', [S(U) for U in g.mis], '; number of old subsets of {5, 9, 11}:', len(g.old[M_([5, 9, 11])]))
print('lexLT {3,7,11} {3,9,11} =', lexLT(M_([3, 7, 11]), M_([3, 9, 11])), '; lexLT {5,7,11} {3,9,11} =', lexLT(M_([5, 7, 11]), M_([3, 9, 11])))
for name, s in (('all +', (1, 1, 1, 1, 1)), ('9 is -', (1, 1, 1, -1, 1)), ('9 is -, 11 not flat', (1, 1, 1, -1, 0)), ('3, 11 are -', (-1, 1, 1, 1, -1))):
    sv = svtable(V, s); of = oddflat_sets(n, s); ofs = set(of)
    vi = {sv[T] for T in of if g.indep[T]}; va = {sv[T] for T in of}
    non = sum(1 for T in of if not g.indep[T])
    Psi = sum(len({sv[T] for T in g.sub[U] if T in ofs} - {sv[T] for T in g.old[U] if T in ofs}) for U in g.mis)
    bi = bo = 0
    for T in of:
        for T2 in of:
            if T != T2 and sv[T] == sv[T2] and g.bad(T | T2, T ^ T2):
                if g.indep[T] and g.indep[T2]: bi += 1
                else: bo += 1
    print('state', name, ': values of independent sets', len(vi), '; Psi', Psi, '; values of all sets', len(va), '; odd flat non-independent', non,
          '; bad pairs', bi + bo, '(inside', bi, ', outside', bo, ')', '; mu per mis:',
          [len({sv[T] for T in g.sub[U] if T in ofs} - {sv[T] for T in g.old[U] if T in ofs}) for U in g.mis])
relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
W3 = sum(g.wtS[T] for T in range(N) if popc(T) == 3 and not g.indep[T])
Wnon = sum(g.wtS[T] for T in range(N) if popc(T) & 1 and not g.indep[T])
X = Fr(0); X1 = X2 = XB = Fr(0)
for T in range(N):
    for T2 in range(N):
        if T != T2 and popc(T) & 1 and popc(T2) & 1 and g.bad(T | T2, T ^ T2): X += g.wtS[T | T2] * relM[T ^ T2] / 2 ** popc(T ^ T2)
for Y in range(N):
    M = Y
    while M:
        if not g.indep[Y]: X1 += g.wtS[Y] * relM[M]
        if g.bad2(Y, M): X2 += g.wtS[Y] * relM[M]
        if g.bad(Y, M): XB += g.wtS[Y] * relM[M]
        M = (M - 1) & Y
print('W3 =', W3, '; Wnon =', Wnon, '; Xpairs Bad =', X, '; XYM Bad =', XB, '; XYM not-independent =', X1, '; XYM Bad2 =', X2)
print('Bad2 {3,7,11} {3,7}? ', g.bad2(M_([3, 7, 11]), M_([3, 7])), '; Bad2 {5,9,11} {5,9,11}:', g.bad2(M_([5, 9, 11]), M_([5, 9, 11])),
      '; Bad2 {5,7,11} {7,11}:', g.bad2(M_([5, 7, 11]), M_([7, 11])), '; Bad2 {5,7,11} {5,11}:', g.bad2(M_([5, 7, 11]), M_([5, 11])))
# relw and coreSum by their definitions
def wtl(xs):
    w = Fr(1)
    for p in xs: w *= wt(p)
    return w
def subsets(xs):
    for k in range(len(xs) + 1):
        for c in itertools.combinations(xs, k): yield c
def relw(R, W): return sum(rel(M) * wtl([x for x in M if x not in R]) for M in subsets(sorted(set(R) | set(W))) if M)
def core(R, W): return sum(wtl(Z) * sum(rel(M) for M in subsets(sorted(set(R) | set(Z))) if M) for Z in subsets(W))
print('relw {3,5,7} {9,11} =', relw([3, 5, 7], [9, 11]), '; coreSum {3,5,7} {9,11} =', core([3, 5, 7], [9, 11]),
      '; relw {3,5,7} {9,11,13,15} =', relw([3, 5, 7], [9, 11, 13, 15]), '; coreSum {3,5,7} {9,11,13,15} =', core([3, 5, 7], [9, 11, 13, 15]))
print('wtS {3,5,7} =', wtl([3, 5, 7]), '; rel {3,5,7,9} =', rel([3, 5, 7, 9]), '; rel {3,5,7,9,11,13} =', rel([3, 5, 7, 9, 11, 13]), '; rel {3,5,7,9,11,13,15,17} =', rel([3, 5, 7, 9, 11, 13, 15, 17]))
# the address sums addr1, addr2 for the test graph on V, by their definitions
a1 = Fr(0)
for T in itertools.combinations(V, 3):
    if not g.indep[M_(T)]:
        for s in T: a1 += wtl(T) * core(list(T), [x for x in V if x > s and x not in T])
a2 = Fr(0)
adj = lambda a, b: bool(nb[V.index(a)] >> V.index(b) & 1)
for w in V:
    for y in V:
        if not (w < y and adj(w, y)): continue
        for s in V:
            if s == w or s == y: continue
            for y2 in V:
                if w < y2 and y2 != y and y2 != s:
                    a2 += wtl([y, y2, s]) * core([y, y2, s], [x for x in V if x > s and x != y and x != y2])
print('addr1 =', a1, '; addr2 =', a2)
