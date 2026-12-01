# Referee's exact counter, from the definition.
# A signing eps of the multiset B (22 elements of Z_n) is bad at d | n  iff  sum_b eps_b zeta^b = 0 for a primitive
# d-th root zeta  iff  Phi_d(x) divides  sum_b eps_b x^(b mod d)  in Z[x].
# Exact integer arithmetic: x^j mod Phi_d as integer vectors; the 2^22 signings by two halves of eleven elements,
# matched EXACTLY on the whole integer vector (dictionary on the bytes of the vector; no hashing by a modulus).
import numpy as np
from functools import lru_cache

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(num, den):
    num = list(num); out = [0] * (len(num) - len(den) + 1)
    for k in range(len(out) - 1, -1, -1):
        c = num[k + len(den) - 1]
        assert den[-1] == 1
        out[k] = c
        if c:
            for j, dj in enumerate(den):
                num[k + j] -= c * dj
    assert all(v == 0 for v in num)
    return out

@lru_cache(maxsize=None)
def cyclo(d):
    # Phi_d = (x^d - 1) / prod_{e | d, e < d} Phi_e   (low degree first)
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclo(e))
    return tuple(num)

@lru_cache(maxsize=None)
def powtable(d):
    # row j = x^j mod Phi_d, integer vector of length phi(d)
    phi = list(cyclo(d)); deg = len(phi) - 1
    low = np.array(phi[:-1], dtype=np.int64)
    T = np.zeros((d, deg), dtype=np.int64)
    cur = np.zeros(deg, dtype=np.int64); cur[0] = 1
    if deg == 0:
        return T
    for j in range(d):
        T[j] = cur
        top = cur[-1]
        nxt = np.zeros(deg, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    # x^d = 1 mod Phi_d
    one = np.zeros(deg, dtype=np.int64); one[0] = 1
    assert (cur == one).all()
    assert np.abs(T).max() < 30000
    return T.astype(np.int32)

HALF = 11

def half_vectors(V):
    # V: (k, deg); returns (2^k, deg): row a = sum_j s_j(a) V[j], s_j(a) = +1 if bit j of a is 0, -1 if it is 1
    U = np.zeros((1, V.shape[1]), dtype=np.int32)
    for j in range(V.shape[0]):
        U = np.concatenate([U + V[j], U - V[j]], axis=0)
    return U

def sign_matrix(m=22):
    codes = np.arange(1 << m, dtype=np.int64)
    return codes

def signs_of(code, m=22):
    return [1 if not (code >> j) & 1 else -1 for j in range(m)]

def bad_at(B, d):
    """sorted array of the codes (bit j set = sign -1 on B[j]) of ALL signings bad at d (both of a pair eps, -eps)"""
    m = len(B)
    assert m == 22
    if d == 1:
        V = np.ones((m, 1), dtype=np.int32)
    else:
        T = powtable(d)
        V = T[[b % d for b in B]]
    U = half_vectors(V[:HALF]); W = half_vectors(V[HALF:])
    U = np.ascontiguousarray(U); W = np.ascontiguousarray(-W)
    # exact matching on the bytes of the integer vectors
    order = np.lexsort(U.T[::-1]) if U.shape[1] <= 8 else None
    table = {}
    rowbytes = U.shape[1] * 4
    ub = U.tobytes()
    for a in range(U.shape[0]):
        table.setdefault(ub[a * rowbytes:(a + 1) * rowbytes], []).append(a)
    table = {k: np.array(v, dtype=np.int64) for k, v in table.items()}
    wb = W.tobytes()
    out = []
    for b in range(W.shape[0]):
        hit = table.get(wb[b * rowbytes:(b + 1) * rowbytes])
        if hit is not None:
            out.append(hit + (b << HALF))
    if not out:
        return np.zeros(0, dtype=np.int64)
    return np.sort(np.concatenate(out))

_pc = None
def code_sums(codes, m=22):
    """sum of the signs of each code"""
    global _pc
    if _pc is None:
        _pc = np.array([bin(i).count('1') for i in range(1 << 11)], dtype=np.int64)
    c = np.asarray(codes, dtype=np.int64)
    ones = _pc[c & 2047] + _pc[c >> 11]
    return m - 2 * ones

def classes(B, q):
    d = {}
    for b in B:
        d.setdefault(b % q, []).append(b)
    return d

def live_levels(B, n, p):
    """levels j >= 1 with p^j | n at which some class modulo p^(j-1) meets all p classes modulo p^j"""
    out = []; j = 1
    while n % (p ** j) == 0:
        full = False
        for r, mem in classes(B, p ** (j - 1)).items():
            if len(set(b % (p ** j) for b in mem)) == p:
                full = True
        if full:
            out.append(j)
        j += 1
    return out

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def analyse(B, n, want_sets=False):
    """From the definition: for every divisor d > 1 of n the set of the bad signings; returns counts.
    Nprime: outside sum 0, bad at some d > 1 (n is prime to 3 in all uses);  pure5[k]: outside sum 0, bad at 5^k;
    N5: outside sum 0, bad at some 5^k, k a live level;  P5all: outside sum 0 bad at some 5^k, any k >= 1;
    N7: outside sum 0, bad at some 7^l 5^k, l >= 1 live for 7, k = 0 or live for 5;
    A: outside sum 0, bad at some d > 1 prime to 5."""
    assert n % 2 == 1 and n % 3 != 0
    f = factor(n)
    live = {p: live_levels(B, n, p) for p in f}
    sets = {}
    for d in divisors(n):
        if d == 1:
            continue
        s = bad_at(B, d)
        if len(s):
            s = s[code_sums(s) != 0]
        sets[d] = s
    def union(ds):
        arrs = [sets[d] for d in ds if len(sets[d])]
        if not arrs:
            return np.zeros(0, dtype=np.int64)
        return np.unique(np.concatenate(arrs))
    def all_live(d):
        fd = factor(d)
        return all(e in live[p] for p, e in fd.items())
    res = {}
    res['live'] = live
    Np = union(list(sets))
    res['Nprime'] = len(Np)
    e5 = f.get(5, 0); e7 = f.get(7, 0)
    res['pure5'] = {k: len(sets[5 ** k]) for k in range(1, e5 + 1)}
    N5 = union([5 ** k for k in range(1, e5 + 1) if k in live[5]]) if e5 else np.zeros(0, dtype=np.int64)
    P5 = union([5 ** k for k in range(1, e5 + 1)]) if e5 else np.zeros(0, dtype=np.int64)
    res['N5'] = len(N5); res['P5all'] = len(P5)
    n7 = []
    for d in sets:
        fd = factor(d)
        if max(fd) == 7 and all_live(d):
            n7.append(d)
    N7 = union(n7)
    res['N7'] = len(N7)
    A = union([d for d in sets if d % 5 != 0])
    res['A'] = len(A)
    # by largest prime with all levels live
    byq = {}
    for q in f:
        byq[q] = len(union([d for d in sets if max(factor(d)) == q and all_live(d)]))
    res['Nq'] = byq
    alllive = union([d for d in sets if all_live(d)])
    res['Nprime_live'] = len(alllive)
    if want_sets:
        res['sets'] = sets; res['Np'] = Np; res['N5set'] = N5; res['N7set'] = N7; res['Aset'] = A
    return res

def is_one_full_group(B, n, p):
    """(level, sorted sizes) if B lies in one class modulo p^(i-1) and has p classes modulo p^i; else None"""
    j = 1
    while n % (p ** j) == 0:
        cl = classes(B, p ** j)
        if len(cl) > 1:
            if len(cl) == p:
                return j, tuple(sorted((len(v) for v in cl.values()), reverse=True))
            return None
        j += 1
    return None

HEAVY = set()
for a in range(2, 23, 2):
    for b in range(2, a + 1, 2):
        for c in range(2, b + 1, 2):
            for d in range(2, c + 1, 2):
                e = 22 - a - b - c - d
                if 2 <= e <= d and e % 2 == 0:
                    HEAVY.add((a, b, c, d, e))
assert len(HEAVY) == 10

def is_heavy(B, n):
    if n % 5:
        return False
    r = is_one_full_group(B, n, 5)
    return r is not None and r[1] in HEAVY

def brute_check(B, n, trials=200, seed=0):
    """independent floating check of single signings against the exact sets (complex sums)"""
    import cmath, random
    rnd = random.Random(seed)
    for d in divisors(n):
        if d == 1:
            continue
        s = set(bad_at(B, d).tolist())
        z = cmath.exp(2j * cmath.pi / d)
        # every member of the set is bad (floating), and random non-members are not
        for code in list(s)[:trials]:
            sg = signs_of(code)
            assert abs(sum(e * z ** (b % d) for e, b in zip(sg, B))) < 1e-7
        for _ in range(trials):
            code = rnd.randrange(1 << 22)
            sg = signs_of(code)
            v = abs(sum(e * z ** (b % d) for e, b in zip(sg, B)))
            assert (v < 1e-7) == (code in s), (d, code, v)
    return True

if __name__ == '__main__':
    import sys, time
    t = time.time()
    # N22's C12 form (text: N' = 4614, pure5 = 4100, a = 514)
    B = [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905]
    r = analyse(B, 1925)
    print(r, round(time.time() - t, 2))
    t = time.time()
    B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 9, 19, 21, 24, 28, 29, 34]
    print(analyse(B, 35), round(time.time() - t, 2))
    print(brute_check(B, 35))
    # all 2^22 signings by brute force at d = 35 for one multiset, exact through the power table
    T = powtable(35)
    V = T[[b % 35 for b in B]].astype(np.int64)
    cnt = 0
    codes = np.arange(1 << 22, dtype=np.int64)
    acc = np.zeros((1 << 22, 0))
    ok = np.ones(1 << 22, dtype=bool)
    for col in range(V.shape[1]):
        s = np.zeros(1 << 22, dtype=np.int32)
        for j in range(22):
            s += np.where((codes >> j) & 1, -V[j, col], V[j, col]).astype(np.int32)
        ok &= (s == 0)
    full = np.nonzero(ok)[0]
    assert (full == bad_at(B, 35)).all(), (len(full), len(bad_at(B, 35)))
    print('brute force over all 4194304 signings at d = 35 agrees:', len(full))
