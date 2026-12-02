"""N24: exact sets of signings of a multiset B of m elements of Z_n (n odd) that are bad at each divisor d of n (copied from N22's cnt22.py, round23/n22, unchanged but for this line and the self-test at the end).
Half of the signings (first sign +), by two halves of the elements.  For each divisor d: the signed sums of g^b modulo a
prime P = 1 mod n (g of order d modulo P) pick candidates (a signing bad at d passes always); every candidate is then
tested with the whole integer vector of Z[zeta_d] (tensor form over the prime powers of d).  So the sets are exact; the
prime changes the running time only.  Written for this text (the tensor form is the one T18's library describes)."""
import numpy as np
from collections import Counter
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def ppfac(n):
    out = []; p = 3
    assert n % 2 == 1
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append((p, q))
        p += 2
    return out
def divisors(n):
    ds = [1]
    for p, q in ppfac(n):
        ds = [d * p ** k for d in ds for k in range(0, 100) if p ** k <= q]
    return sorted(ds)
_R = {}
def Rq(p, q):
    if q not in _R:
        s = q // p; phi = q - s; R = np.zeros((q, phi), dtype=np.int64)
        for j in range(q):
            if j < phi: R[j, j] = 1
            else:
                for k in range(1, p): R[j] -= R[j - k * s]
        _R[q] = R
    return _R[q]
def elem_vecs(B, d):
    V = np.ones((len(B), 1), dtype=np.int64)
    for p, q in ppfac(d):
        R = Rq(p, q)[np.array(B) % q]
        V = (V[:, :, None] * R[:, None, :]).reshape(len(B), -1)
    return V
_P = {}
def prime_for(n):
    if n not in _P:
        k = 400
        while not is_prime(k * n + 1): k += 1
        _P[n] = k * n + 1
    return _P[n]
def elt(P, d):
    primes = [p for p, q in ppfac(d)]
    for a in range(2, 5000):
        g = pow(a, (P - 1) // d, P)
        if all(pow(g, d // p, P) != 1 for p in primes): return g
    raise SystemExit('no element of order %d modulo %d' % (d, P))
def half_sums(vals, P):
    s = np.zeros(1, dtype=np.int64)
    for v in vals: s = np.concatenate([(s + v) % P, (s - v) % P])
    return s
def sign_rows(m, h1, I, J):
    """the signings (first sign +) with index pairs (I, J): rows of +-1"""
    h2 = m - 1 - h1
    S = np.ones((len(I), m), dtype=np.int64)
    for t in range(h1):   # element 1 + t: its bit in I is bit t  (half_sums doubles: the value added last is the top bit)
        S[:, 1 + t] = 1 - 2 * ((I >> t) & 1)
    for t in range(h2):
        S[:, 1 + h1 + t] = 1 - 2 * ((J >> t) & 1)
    return S
def bad_sets(B, n, divs=None):
    """dict d -> boolean array (2^h1 x 2^h2) over the signings with first sign +: bad at d (exact); d = 1: sum 0"""
    m = len(B); h1 = (m - 1) // 2; h2 = m - 1 - h1
    divs = divisors(n) if divs is None else divs
    P = prime_for(n); assert P * (m + 1) < 2 ** 62
    out = {}
    for d in divs:
        if d == 1:
            a = half_sums([1] * h1, 10 ** 9) ; a = np.where(a > 10 ** 8, a - 10 ** 9, a) + 1
            c = half_sums([1] * h2, 10 ** 9); c = np.where(c > 10 ** 8, c - 10 ** 9, c)
            out[1] = (a[:, None] + c[None, :]) == 0
            continue
        g = elt(P, d); v = [pow(g, b % d, P) for b in B]
        a = (half_sums(v[1:1 + h1], P) + v[0]) % P; c = half_sums(v[1 + h1:], P)
        # a + c = 0 mod P  <=>  c = (P - a) mod P : find by sorting, not by the full table
        need = (P - a) % P
        order = np.argsort(c, kind='stable'); cs = c[order]
        lo = np.searchsorted(cs, need, 'left'); hi = np.searchsorted(cs, need, 'right')
        ok = np.zeros((1 << h1, 1 << h2), dtype=bool)
        idx = np.nonzero(hi > lo)[0]
        if len(idx):
            I = np.repeat(idx, (hi - lo)[idx])
            J = np.concatenate([order[lo[i]:hi[i]] for i in idx])
            V = elem_vecs(B, d)
            for s in range(0, len(I), 2048):
                S = sign_rows(m, h1, I[s:s + 2048], J[s:s + 2048])
                good = ~np.any(S @ V != 0, axis=1)
                ok[I[s:s + 2048][good], J[s:s + 2048][good]] = True
        out[d] = ok
    return out
def live_levels(B, p, amax):
    """the live levels i <= amax of p for B"""
    out = []
    for i in range(1, amax + 1):
        groups = {}
        for b in B: groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in groups.values()): out.append(i)
    return out
def structure(B, p, i):
    """level i of p: the sorted list of (sizes of the group), full groups first; and the number of elements outside full groups"""
    groups = {}
    for b in B: groups.setdefault(b % p ** (i - 1), Counter())[b % p ** i] += 1
    full = sorted([tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == p], reverse=True)
    R = sum(sum(c.values()) for c in groups.values() if len(c) < p)
    return tuple(full), R
def analyse(B, n):
    """counts (all signings, doubled from the half): dict with
    F0, Nprime (outside F0, bad at some d > 1 prime to 3), by the kinds below.  n must be prime to 3 or its part prime to 3 is used."""
    n3 = n
    while n3 % 3 == 0: n3 //= 3
    divs = divisors(n3); bs = bad_sets(B, n3, divs); F0 = bs[1]
    fac = ppfac(n3); live = {p: live_levels(B, p, len([1 for k in range(1, 60) if p ** k <= q])) for p, q in fac}
    def is_live(d):
        for p, q in ppfac(d):
            a = 0
            while q % p == 0: q //= p; a += 1
            if a not in live[p]: return False
        return True
    def U(sel):
        t = np.zeros_like(F0)
        for d in divs:
            if d > 1 and sel(d): t |= bs[d]
        return t
    lp = lambda d: max(p for p, q in ppfac(d))
    res = {'F0': 2 * int(F0.sum())}
    NP = U(lambda d: True) & ~F0; res['Nprime'] = 2 * int(NP.sum())
    res['pure5'] = 2 * int((U(lambda d: set(p for p, q in ppfac(d)) == {5}) & ~F0).sum())
    A = U(lambda d: d % 5 != 0) & ~F0; res['a'] = 2 * int(A.sum())
    res['pure7'] = 2 * int((U(lambda d: set(p for p, q in ppfac(d)) == {7}) & ~F0).sum())
    for q in (5, 7, 11, 13, 17, 19, 23):
        if n3 % q == 0:
            res['N%d' % q] = 2 * int((U(lambda d: is_live(d) and lp(d) == q) & ~F0).sum())
            res['a%d' % q] = 2 * int((U(lambda d: d % 5 != 0 and is_live(d) and lp(d) == q) & ~F0).sum())
    chk = U(lambda d: is_live(d)) & ~F0
    assert (chk == NP).all(), 'F2 fails?'          # (F2): every bad signing is bad at 1 or at a live d
    res['live'] = live
    return res, bs
def nprime(B, n):
    n3 = n
    while n3 % 3 == 0: n3 //= 3
    bs = bad_sets(B, n3); t = np.zeros_like(bs[1])
    for d in bs:
        if d > 1: t |= bs[d]
    return 2 * int((t & ~bs[1]).sum())
def count_all(B, n):
    bs = bad_sets(B, n); t = np.zeros_like(bs[1])
    for d in bs: t |= bs[d]
    return 2 * int(t.sum())
def brute(B, n):
    """from the definition, slow, for small m: all signings, all divisors, whole integer vectors"""
    m = len(B); idx = np.arange(1 << (m - 1), dtype=np.int64)
    S = np.ones((len(idx), m), dtype=np.int64); S[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    t = np.zeros(len(idx), dtype=bool)
    for d in divisors(n):
        V = elem_vecs(B, d) if d > 1 else np.ones((m, 1), dtype=np.int64)
        t |= ~np.any(S @ V != 0, axis=1)
    return 2 * int(t.sum())
if __name__ == '__main__':
    import time
    rr = np.random.default_rng(11)
    k = 0
    for n in (35, 175, 245, 385, 77, 55, 91, 105, 135, 1001, 143, 121, 605):
        for m in (8, 10, 11, 12):
            for _ in range(3):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                a = count_all(B, n); b = brute(B, n); assert a == b, (B, n, a, b); k += 1
    print('count_all agrees with the count from the definition on %d random multisets (asserted)' % k)
    tests = [([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835, 219190),
             ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210)]
    for B, n, want in tests:
        t = time.time(); c = count_all(B, n); print(n, len(B), c, want, 'EQUAL' if c == want else 'DIFFERENT', '%.1f s' % (time.time() - t)); assert c == want
