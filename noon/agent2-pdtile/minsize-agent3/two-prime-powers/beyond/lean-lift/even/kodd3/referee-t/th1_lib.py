# Referee's own library for the test of Theorem 1 (equality case of Lemma R).  Written from the definitions.
# Points of Z_g (g odd squarefree, primes ps) are coordinate tuples (y mod p for p in ps).
# Q(omega) = tensor product of the Q(eta_p); basis prod eta_p^(x_p), 0 <= x_p <= p-2; eta_p^(p-1) = -(1 + ... + eta_p^(p-2)).
# So omega^y has integer coordinates 0, +1, -1.
# Exactness of ranks: a rank modulo a prime P never exceeds the rank over Q, and equals it as soon as P exceeds the
# absolute value of one nonzero r x r minor (r the true rank); by Hadamard a minor of a 0,+-1 matrix of size r is at most
# r^(r/2) in absolute value.  With P = 2^61 - 1 this holds for r <= 24 (24^12 < 2^61).  rank() asserts #vectors <= 24
# or dimension <= 24.
import itertools
from fractions import Fraction

P = (1 << 61) - 1
assert 24 ** 12 < P

def tvec(pt, ps):
    vec = [1]
    for x, p in zip(pt, ps):
        if x < p - 1:
            f = [0] * (p - 1); f[x] = 1
        else:
            f = [-1] * (p - 1)
        vec = [a * b for a in vec for b in f]
    return vec

_tv = {}
def tv(pt, ps):
    k = (pt, ps)
    v = _tv.get(k)
    if v is None:
        v = _tv[k] = tvec(pt, ps)
    return v

def reduce_modp(v, basis):
    # basis: list of (pivot, vector) with vector[pivot] = 1 and zeros at the pivots of the earlier ones
    for piv, b in basis:
        c = v[piv]
        if c:
            v = [(x - c * y) % P for x, y in zip(v, b)]
    return v

def rank_vecs(vecs):
    if not vecs:
        return 0
    assert min(len(vecs), len(vecs[0])) <= 24, "Hadamard bound not available"
    basis = []
    for v in vecs:
        v = reduce_modp([x % P for x in v], basis)
        for i, x in enumerate(v):
            if x:
                inv = pow(x, P - 2, P)
                basis.append((i, [(y * inv) % P for y in v]))
                break
    return len(basis)

_rk = {}
def rank(O, ps):
    """rk_g(O) for a collection O of coordinate tuples; exact (see the head of the file)."""
    k = (ps, frozenset(O))
    r = _rk.get(k)
    if r is None:
        r = _rk[k] = rank_vecs([tv(pt, ps) for pt in sorted(k[1])])
    return r

def rank_exact_fraction(vecs):
    # plain elimination in fractions, for cross-checks
    rows = [[Fraction(x) for x in v] for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pr = rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / pr[c]
                rows[i] = [a - f * b for a, b in zip(rows[i], pr)]
        r += 1
    return r

def slices(O, i, p):
    """the p slices of O in the direction of coordinate i: list over x of sets of tuples without coordinate i"""
    sl = [set() for _ in range(p)]
    for pt in O:
        sl[pt[i]].add(pt[:i] + pt[i + 1:])
    return sl

def A_by_ranks(O, ps, rk=None):
    """A(O) by: p in A(O) iff sum over the slices x of rk_(g/p)(O_x) > rk_g(O)  (step (i) of Lemma R's proof:
    rk = sum u_x - m, and m >= 1 iff p in A(O))."""
    if rk is None:
        rk = rank(O, ps)
    A = []
    for i, p in enumerate(ps):
        rest = ps[:i] + ps[i + 1:]
        tot = sum(rank(s, rest) for s in slices(O, i, p) if s)
        assert tot >= rk
        if tot > rk:
            A.append(p)
    return tuple(A)

def kernel_fraction(O, ps):
    """a basis of K_g ∩ Q^O (relations supported on O) in fractions; O a sorted list"""
    O = list(O)
    vecs = [tv(pt, ps) for pt in O]
    n = len(O); dim = len(vecs[0])
    # matrix with columns vecs; row-reduce
    M = [[Fraction(vecs[j][i]) for j in range(n)] for i in range(dim)]
    pivcols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, dim):
            if M[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [a / pv for a in M[r]]
        for i in range(dim):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        pivcols.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivcols]
    ker = []
    for fcol in free:
        a = [Fraction(0)] * n
        a[fcol] = Fraction(1)
        for row, pc in enumerate(pivcols):
            a[pc] = -M[row][fcol]
        ker.append(dict(zip(O, a)))
    return ker

def A_direct(O, ps):
    """A(O) from the definition: p in A(O) iff some relation on O has a nonzero p-common value.  The common value is
    linear in the relation, so it is enough to look at a basis.  Also checks (1.3): all slice values are equal."""
    ker = kernel_fraction(sorted(O), ps)
    A = []
    for i, p in enumerate(ps):
        rest = ps[:i] + ps[i + 1:]
        dimr = 1
        for q in rest:
            dimr *= q - 1
        found = False
        for a in ker:
            vals = []
            for x in range(p):
                val = [Fraction(0)] * dimr
                for pt, c in a.items():
                    if pt[i] == x and c != 0:
                        t = tv(pt[:i] + pt[i + 1:], rest)
                        val = [u + c * w for u, w in zip(val, t)]
                vals.append(val)
            assert all(v == vals[0] for v in vals), "slice values of a relation differ"
            if any(u != 0 for u in vals[0]):
                found = True
        if found:
            A.append(p)
    return tuple(A), len(ker)

def all_points(ps):
    return list(itertools.product(*[range(p) for p in ps]))

def lines(ps):
    """for each prime index i: the list of p-lines (cosets of the subgroup of order p: the points that differ in
    coordinate i only), each a frozenset of points"""
    res = []
    for i, p in enumerate(ps):
        rest = [range(q) for j, q in enumerate(ps) if j != i]
        L = []
        for t in itertools.product(*rest):
            L.append(frozenset(t[:i] + (x,) + t[i:] for x in range(p)))
        res.append(L)
    return res

def connected(ls):
    """can the lines be ordered so that each meets the union of the earlier ones?"""
    n = len(ls)
    seen = {0}
    union = set(ls[0])
    changed = True
    while changed:
        changed = False
        for j in range(n):
            if j not in seen and (ls[j] & union):
                seen.add(j); union |= ls[j]; changed = True
    return len(seen) == n

def trees_minus(ps):
    """dict: frozenset O -> list of (lines, N) with O = T \\ N, over all trees of lines T on Z_g and all sets N of
    multiple points of T.  Purely from the definition."""
    res = {}
    ntrees = 0
    for ls in itertools.product(*lines(ps)):
        if not connected(ls):
            continue
        ntrees += 1
        T = set().union(*ls)
        mult = [z for z in T if sum(1 for l in ls if z in l) >= 2]
        for k in range(len(mult) + 1):
            for N in itertools.combinations(mult, k):
                O = frozenset(T - set(N))
                res.setdefault(O, []).append((ls, N))
    return res, ntrees
