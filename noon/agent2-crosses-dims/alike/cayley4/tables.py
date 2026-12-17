"""tables.py : symmetries of a graph found from the graph alone, and the lemma's test table by table.
  automorphism(nbr, v, w)  a symmetry of the graph that takes point v to point w, or None: colour refinement after marking v on one
                           side and w on the other, the colours named in a way that does not depend on the points' numbers; where
                           the refinement leaves cells of several points, one more point is marked (every choice on the second
                           side is tried); a map found is checked to keep every edge.
  element_of_order(gens, p, n, tries)  from symmetries given as lists, a symmetry of prime order p (a power of a product of
                           generators drawn at random), or None.
  table(nbr, rho, p)       the small table B_1 of a symmetry rho of prime order p that fixes no point: its rings are rho's cycles;
                           the entry (a, b) is the sum of zeta^t over the neighbours rho^t(base_b) of ring a's base point.
  in_table(B, numbers)     are these numbers eigenvalues of B (within 1e-7)?
The lemma (the paper's Remark 12(i) for three and four layers; a form for five layers that nobody has read, see mult.py): if the graph
is packed and p does not divide certain numbers of centres, the needed numbers are eigenvalues of B_j for every j but 0; the tables
B_j are conjugate to B_1 under symmetries of the field that leave the needed numbers alone, so B_1 is enough."""
import math, random
import numpy as np
def refine(nbr, col):
    n = len(nbr); classes = len(set(col))
    while True:
        sig = [(col[v], tuple(sorted(col[u] for u in nbr[v]))) for v in range(n)]; keys = sorted(set(sig)); idx = {k: i for i, k in enumerate(keys)}; col = [idx[s] for s in sig]
        if len(keys) == classes: return col
        classes = len(keys)
def mark(col, v):
    c = list(col); c[v] = max(col) + 1; return c
def match(nbr, ca, cb, depth=0):
    n = len(nbr); cells_a = {}; cells_b = {}
    for v in range(n): cells_a.setdefault(ca[v], []).append(v); cells_b.setdefault(cb[v], []).append(v)
    if sorted((c, len(x)) for c, x in cells_a.items()) != sorted((c, len(x)) for c, x in cells_b.items()): return None
    big = sorted((len(x), c) for c, x in cells_a.items() if len(x) > 1)
    if not big:
        phi = [0] * n
        for c, x in cells_a.items(): phi[x[0]] = cells_b[c][0]
        return phi if all(sorted(phi[u] for u in nbr[v]) == sorted(nbr[phi[v]]) for v in range(n)) else None
    c = big[0][1]; a = cells_a[c][0]; ca2 = refine(nbr, mark(ca, a))
    for b in cells_b[c]:
        phi = match(nbr, ca2, refine(nbr, mark(cb, b)), depth + 1)
        if phi is not None: return phi
    return None
def automorphism(nbr, v, w):
    n = len(nbr); z = [0] * n
    return match(nbr, refine(nbr, mark(z, v)), refine(nbr, mark(z, w)))
def order_of(phi):
    n = len(phi); seen = [False] * n; lens = set()
    for s in range(n):
        if seen[s]: continue
        k = 0; v = s
        while not seen[v]: seen[v] = True; v = phi[v]; k += 1
        lens.add(k)
    return math.lcm(*lens), lens
def power(phi, e):
    n = len(phi); out = list(range(n)); base = list(phi)
    while e:
        if e & 1: out = [base[x] for x in out]
        base = [base[x] for x in base]; e >>= 1
    return out
def element_of_order(gens, p, rng, tries=400):
    n = len(gens[0]); g = list(range(n))
    for _ in range(tries):
        h = gens[rng.randrange(len(gens))]; g = [h[x] for x in g]; o, _ = order_of(g)
        if o % p == 0:
            r = power(g, o // p); o2, lens = order_of(r); assert o2 == p
            return r, lens
    return None, None
def table(nbr, rho, p):
    n = len(nbr); ring = [-1] * n; pos = [0] * n; bases = []
    for s in range(n):
        if ring[s] >= 0: continue
        v = s
        for t in range(p): ring[v] = len(bases); pos[v] = t; v = rho[v]
        assert v == s; bases.append(s)
    C = len(bases); z = np.exp(2j * np.pi / p); B = np.zeros((C, C), dtype=complex)
    for a, s in enumerate(bases):
        for u in nbr[s]: B[a, ring[u]] += z ** pos[u]
    assert np.allclose(B, B.conj().T)
    return B
def in_table(B, numbers, tol=1e-7):
    ev = np.linalg.eigvalsh(B); return [bool(np.min(np.abs(ev - x)) < tol) for x in numbers]
def generators(nbr):
    """symmetries that take point 0 to each of its neighbours (they generate a group that moves 0 to every point of a connected graph); None where there is none"""
    return [automorphism(nbr, 0, w) for w in nbr[0]]
