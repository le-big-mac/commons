# r_u1.py -- referee's test of Lemma U1 (a), (c) and Corollary U2, signing by signing, from the definitions.
# Q_eps(zeta_d) = sum eps_b x^b reduced modulo the cyclotomic polynomial Phi_d (integer arithmetic);
# v_d exists iff all non-constant coefficients of the remainder vanish, and then v_d = -(constant coefficient).
# usage: r_u1.py seed seconds
import sys, random, itertools, time
from math import gcd
from fractions import Fraction as Fr
import numpy as np
if __name__ == '__main__':
    seed = int(sys.argv[1]); TLIM = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()

def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def polydiv_exact(a, b):                # a / b, b monic, lists low->high
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1]; q[i] = c
        if c:
            for j, y in enumerate(b): a[i + j] -= c * y
    assert not any(a)
    return q
_phi = {}
def Phi(d):
    if d in _phi: return _phi[d]
    p = [-1] + [0] * (d - 1) + [1]
    for k in range(1, d):
        if d % k == 0: p = polydiv_exact(p, Phi(k))
    _phi[d] = p
    return p
_red = {}
def redmat(d):
    """rows j = 0..d-1: coefficients of x^j mod Phi_d"""
    if d in _red: return _red[d]
    ph = Phi(d); m = len(ph) - 1
    R = np.zeros((d, m), dtype=np.int64)
    cur = [1] + [0] * (m - 1)
    for j in range(d):
        R[j] = cur
        top = cur[-1]; cur = [0] + cur[:-1]         # multiply by x
        if top:
            for i in range(m): cur[i] -= top * ph[i]
    _red[d] = R
    return R
def divisors(L): return [d for d in range(1, L + 1) if L % d == 0]
def primes_of(L): return [p for p in range(2, L + 1) if L % p == 0 and all(p % q for q in range(2, p))]

def all_values(D, L):
    """dict d -> (exists[bool array over signings], v[int array]); signings: first sign +, the others by the bits"""
    r = len(D); ns = 1 << (r - 1)
    E = np.ones((ns, r), dtype=np.int64)
    idx = np.arange(ns, dtype=np.int64)
    for t in range(1, r): E[:, t] = 1 - 2 * ((idx >> (t - 1)) & 1)
    out = {}
    for d in divisors(L):
        R = redmat(d) if d > 1 else np.ones((1, 1), dtype=np.int64)
        M = R[[b % d for b in D]] if d > 1 else np.ones((r, 1), dtype=np.int64)
        ex = np.empty(ns, dtype=bool); v = np.empty(ns, dtype=np.int64)
        CH = 1 << 12
        for s in range(0, ns, CH):
            C = E[s:s + CH] @ M
            ex[s:s + CH] = ~(C[:, 1:] != 0).any(axis=1)
            v[s:s + CH] = -C[:, 0]
        out[d] = (ex, v)
    return E, out

def crt_residue(res, mods):
    x = 0; M = 1
    for a, m in zip(res, mods):
        while x % m != a: x += M
        M *= m
    return x, M

def make(Q, L, merges, extras):
    """a decoration single at Q on Z_L: residues modulo each p in Q; random merges of elements with disjoint types"""
    els = []
    for i, p in enumerate(Q):
        for x in range(1, p):
            v = [0] * len(Q); v[i] = x; els.append(v)
    for _ in range(merges):
        a, b = rnd.sample(range(len(els)), 2)
        if all(els[a][i] == 0 or els[b][i] == 0 for i in range(len(Q))):
            els[a] = [els[a][i] + els[b][i] for i in range(len(Q))]; del els[b]
    D = []; PQ = 1
    for p in Q: PQ *= p
    for v in els:
        b0, M = crt_residue(v, Q)
        D.append((b0 + PQ * rnd.randrange(L // PQ)) % L)
    for _ in range(extras): D.append((PQ * rnd.randrange(L // PQ)) % L)
    rnd.shuffle(D)
    return D

def type_of(b, Q): return tuple(p for p in Q if b % p)

def formula_K(Q, D):
    """K_other by the statement of U2 (types only): exact expectation over the law of (flat, sign) by direct enumeration of
       the three states of each group of equal type (all +, all -, mixed)."""
    types = {}
    for b in D:
        T = type_of(b, Q)
        if T: types[T] = types.get(T, 0) + 1
    TL = list(types.items())
    edges = set()
    for T, m in TL:
        for a, b in itertools.combinations(T, 2): edges.add((a, b))
    tot = Fr(0)
    for st in itertools.product((1, -1, 0), repeat=len(TL)):
        pr = Fr(1)
        for (T, m), s in zip(TL, st): pr *= Fr(1, 2 ** m) if s else 1 - Fr(2, 2 ** m)
        if pr == 0: continue
        sign = {}
        for p in Q:
            ss = {s for (T, m), s in zip(TL, st) if p in T}
            if len(ss) == 1 and 0 not in ss: sign[p] = ss.pop()
        flat = sorted(sign)
        sums = set()
        for k in range(1, len(flat) + 1, 2):
            for S in itertools.combinations(flat, k):
                if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
                sums.add(sum(sign[p] * p for p in S))
        tot += pr * len(sums)
    return tot

def test(Q, L, D, stats):
    r = len(D); PL = primes_of(L)
    E, vals = all_values(D, L)
    ns = E.shape[0]
    v1 = vals[1][1]
    # flat primes and their signs, for every signing
    flat = {}; sgn = {}
    for p in Q:
        cols = [i for i, b in enumerate(D) if b % p]
        assert sorted(D[i] % p for i in cols) == list(range(1, p)), "not single"
        sub = E[:, cols]
        fl = (sub == sub[:, :1]).all(axis=1)
        flat[p] = fl; sgn[p] = sub[:, 0]
    shared = {(p, q) for p, q in itertools.combinations(Q, 2) if any(b % p and b % q for b in D)}
    for d in divisors(L):
        if d == 1: continue
        ex, v = vals[d]
        pd = [p for p in PL if d % p == 0]
        if any(d % (p * p) == 0 for p in Q):                      # U1 (a)
            if ex.any(): return "U1(a) fails at d=%d" % d
            stats["a_divisors"] += 1
            continue
        if all(p in Q for p in pd):                               # squarefree, primes of Q: U1 (c)
            unshared = not any((p, q) in shared for p, q in itertools.combinations(pd, 2))
            pred = np.ones(ns, dtype=bool)
            pv = v1.copy()
            for p in pd: pred &= flat[p]; pv = pv + sgn[p] * p
            if not unshared: pred[:] = False
            if not np.array_equal(pred, ex): return "U1(c) existence fails at d=%d (unshared=%s)" % (d, unshared)
            if not np.array_equal(pv[ex], v[ex]): return "U1(c) value fails at d=%d" % d
            stats["c_divisors"] += 1; stats["c_values"] += int(ex.sum()); stats["c_novalue_shared"] += (0 if unshared else 1)
    if set(Q) == set(PL):                                         # U2: K_other from the definition against the formula by types
        ds = [d for d in divisors(L) if d > 1]
        V = np.stack([np.where(vals[d][0] & ((vals[d][1] - r) % 2 != 0), vals[d][1], 10 ** 9) for d in ds], axis=1)
        V.sort(axis=1)
        cnt = (V[:, 0] != 10 ** 9).astype(np.int64) + ((V[:, 1:] != V[:, :-1]) & (V[:, 1:] != 10 ** 9)).sum(axis=1)
        K = Fr(int(cnt.sum()), ns)
        Kf = formula_K(Q, D)
        if K != Kf: return "U2 formula fails: definition %s, formula %s" % (K, Kf)
        rad = 1
        for p in Q: rad *= p
        Kfam = formula_K(Q, [x for p in Q for x in [(rad // p) * t for t in range(1, p)]])
        stats["u2"] += 1
        if shared:
            stats["u2_shared"] += 1
            if K > Kfam: return "SHARED ABOVE FAMILY: %s > %s" % (K, Kfam)
            if K == Kfam:
                stats["u2_shared_equal"] += 1
                if len(Q) >= 3: return "SHARED EQUAL TO FAMILY with three primes or more: %s" % K
        elif K != Kfam: return "unshared differs from the family: %s vs %s" % (K, Kfam)
    return None

if __name__ != '__main__':
    pass
else:
    cases = [  # (Q, L)   Q = the primes at which D is single; L may have squares and further primes
        ([3, 5], 15), ([3, 5], 45), ([3, 5], 75), ([3, 5], 225), ([3, 5], 105), ([5, 7], 105), ([3, 7], 21), ([3, 7], 63), ([3, 7], 147),
        ([3, 5, 7], 105), ([3, 5, 7], 315), ([3, 5, 7], 525), ([3, 5, 7], 735), ([5, 7], 35), ([5, 7], 175), ([5, 7], 245),
        ([3, 5, 11], 165), ([3, 5, 11], 495), ([3, 11], 33), ([3, 11], 99), ([3, 5, 13], 195), ([3, 13], 39), ([5, 11], 55),
        ([3, 5, 7, 11], 1155), ([3, 7], 105), ([3, 5], 165), ([7], 105), ([5], 105), ([3], 105), ([3, 7, 11], 231), ([3, 5, 7], 1155)]
    stats = dict(a_divisors=0, c_divisors=0, c_values=0, c_novalue_shared=0, u2=0, u2_shared=0, u2_shared_equal=0)
    ndec = 0; nshared = 0; bymod = {}; maxr = 0
    while time.time() - t0 < TLIM:
        Q, L = rnd.choice(cases)
        nfam = sum(p - 1 for p in Q)
        D = make(Q, L, rnd.randrange(0, nfam), rnd.choice([0, 0, 1, 2]))
        if set(Q) != set(primes_of(L)):                                # further elements, arbitrary but == 0 modulo the primes of Q
            pass
        if len(D) > 17 or len(D) < 2: continue
        res = test(Q, L, D, stats)
        ndec += 1; maxr = max(maxr, len(D)); bymod[(tuple(Q), L)] = bymod.get((tuple(Q), L), 0) + 1
        if any(len(type_of(b, Q)) > 1 for b in D): nshared += 1
        if res:
            print("FAILURE:", res, "Q", Q, "L", L, "D", sorted(D)); break
    print("seed", seed, "; decorations:", ndec, "; with a shared element:", nshared, "; largest size:", maxr)
    print("stats:", stats)
    print("by (Q, L):", sorted(bymod.items()))
    print("seconds %.1f" % (time.time() - t0))

