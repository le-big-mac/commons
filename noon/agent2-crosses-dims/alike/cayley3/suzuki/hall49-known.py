"""hall49-known.py FILE... -- after the run of the third sheet: the known filled networks that come from solvable groups, held against the list.

For a Cayley graph's file (neighbours in the order of the steps; point 0 the identity): the points whose order is a power of 7 that lie
in the last term but one of the derived series are not needed; instead, directly: P = the set of elements of 7-power order, if it is a
subgroup of 7-power size (then it is the normal Sylow 7-subgroup).  C = the elements that commute with every element of P.  In a
solvable group with P normal, C is P's centre times N, where N is the largest normal subgroup whose order 7 does not divide (for P
abelian: C = P x N).  So |N| = |C| / |P| when P is abelian, the group that moves the cosets has |G| / |N| elements, and the group of the
linear parts has |G| / (|N| |P|).  Prints these numbers; for a group whose order 7 divides exactly twice the last must be one of the
orders that the run met (12 or 72), if the argument of the sheet is right."""
import json, lzma, sys
import numpy as np
def load(f): return json.load(lzma.open(f, 'rt') if f.endswith('.xz') else open(f))
for f in sys.argv[1:]:
    nb = np.array(load(f)['neighbours'], dtype=np.int64); n = len(nb); ar = np.arange(n)
    parent = np.full(n, -1, dtype=np.int64); letter = np.full(n, -1, dtype=np.int64); order = [0]; seen = np.zeros(n, dtype=bool); seen[0] = True
    for v in order:
        for j in range(3):
            u = int(nb[v, j])
            if not seen[u]: seen[u] = True; parent[u] = v; letter[u] = j; order.append(u)
    def word(v):
        w = []
        while v: w.append(int(letter[v])); v = int(parent[v])
        return w[::-1]
    def R(x):          # every point v to v x
        a = ar.copy()
        for l in word(x): a = nb[a, l]
        return a
    def Lm(w):          # every point v to w v
        lam = np.full(n, -1, dtype=np.int64); lam[0] = w
        for v in order[1:]: lam[v] = nb[lam[parent[v]], letter[v]]
        return lam
    # the order of every element: powers by repeated multiplication on the right, all elements at once
    def power7(x):          # the order of x if it is a power of 7 at most 7^4, else 0
        y = x; o = 1
        for _ in range(5):
            if y == 0: return o
            z = y
            for _ in range(6): z = int(R(y)[z])          # z = y^7
            y = z; o *= 7
        return 0
    cand = [v for v in range(n)] if n <= 3000 else None
    if cand is None: print('%s: %d points: too many for this program (it tries every element)' % (f.split('/')[-1], n)); continue
    P = [v for v in cand if power7(v)]; sizeP = len(P); p7 = 1
    while p7 < sizeP: p7 *= 7
    assert p7 == sizeP and n % sizeP == 0 and (n // sizeP) % 7 != 0, 'the elements of 7-power order are not one Sylow subgroup'
    gens = [v for v in P if v][:]; C = np.ones(n, dtype=bool)
    for x in gens[:12]: C &= (R(x) == Lm(x))
    abelian = all(C[x] for x in P)
    for x in gens[12:]: C &= (R(x) == Lm(x))
    c = int(C.sum()); N = c // sizeP
    print('%s: %d points; elements of 7-power order: %d (a normal Sylow 7-subgroup%s); elements commuting with all of them: %d; so the largest normal subgroup of order prime to 7 has %d elements, the group that moves the cosets %d, and the group of the linear parts %d'
          % (f.split('/')[-1], n, sizeP, ', abelian' if abelian else ', NOT abelian', c, N, n // N, n // (N * sizeP)))
