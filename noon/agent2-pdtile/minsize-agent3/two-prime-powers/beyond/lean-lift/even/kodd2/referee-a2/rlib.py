# Referee's library (second referee of road A): values of a decoration from the definition, exactly.
# A decoration is a multiset of residues modulo L (odd).  For a signing eps, Q(X) = sum eps_b X^b, and
# v_d exists and equals v iff Q(zeta_d) = -v, i.e. iff the remainder of Q modulo the cyclotomic polynomial Phi_d
# is the constant -v.  Rows: for each distinct residue x with multiplicity n the sum s_x of its signs, with
# weight C(n, (n+s)/2); Q depends on the signing through the s_x only.
# Exactness: a random integer functional of the non-constant coefficients is used as a sieve (if it is not 0 the
# remainder is not constant); every row that passes the sieve is then verified with the full integer remainder.
import numpy as np
from fractions import Fraction
from math import comb, gcd
from collections import Counter
from functools import lru_cache

rng0 = np.random.default_rng(20261128)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


@lru_cache(maxsize=None)
def cyclo(d):
    num = np.zeros(d + 1, dtype=np.int64)
    num[0] = -1
    num[d] = 1
    for e in divisors(d):
        if e < d:
            den = np.array(cyclo(e), dtype=np.int64)
            dd = len(den) - 1
            q = np.zeros(len(num) - dd, dtype=np.int64)
            num = num.copy()
            for i in range(len(num) - 1, dd - 1, -1):
                c = num[i]
                if c != 0:
                    q[i - dd] = c
                    num[i - dd:i + 1] -= c * den
            assert not num.any()
            num = q
    return tuple(int(c) for c in num)


@lru_cache(maxsize=None)
def table(d):
    """rows x = 0..d-1: coefficients of X^x mod Phi_d (int16), and the sieve functional."""
    phi = np.array(cyclo(d), dtype=np.int64)
    n = len(phi) - 1
    T = np.zeros((d, n), dtype=np.int64)
    r = np.zeros(n, dtype=np.int64)
    r[0] = 1
    T[0] = r
    low = phi[:n]
    for x in range(1, d):
        top = r[n - 1]
        r = np.roll(r, 1)
        r[0] = 0
        if top:
            r = r - top * low
        T[x] = r
    assert np.abs(T).max() < 30000
    w = rng0.integers(-2 ** 27, 2 ** 27, size=max(n - 1, 0), dtype=np.int64)
    w[w == 0] = 1
    H = T[:, 1:] @ w if n > 1 else np.zeros(d, dtype=np.int64)
    return T.astype(np.int16), H, T[:, 0].copy()


def rows_of(D, M):
    c = Counter(x % M for x in D)
    xs = sorted(c)
    return xs, [c[x] for x in xs]


def build(cs, ns):
    h = np.zeros(1, dtype=np.int64)
    for ci, n in zip(cs, ns):
        sv = np.arange(-n, n + 1, 2, dtype=np.int64)
        h = (sv[:, None] * int(ci) + h[None, :]).ravel()
    return h


def digits(idx, ns):
    S = np.empty((len(idx), len(ns)), dtype=np.int64)
    st = 1
    for i, n in enumerate(ns):
        S[:, i] = 2 * ((idx // st) % (n + 1)) - n
        st *= n + 1
    return S


def weights(idx, ns):
    w = np.ones(len(idx), dtype=np.int64)
    st = 1
    for n in ns:
        if n > 1:
            b = np.array([comb(n, k) for k in range(n + 1)], dtype=np.int64)
            w *= b[(idx // st) % (n + 1)]
        st *= n + 1
    return w


def values(D, M, divs=None):
    """dict d -> (idx, v): the rows (indices, increasing) at which v_d exists, with the value.  d > 1 only."""
    xs, ns = rows_of(D, M)
    out = {}
    for d in (divs if divs is not None else divisors(M)):
        if d == 1:
            continue
        T, H, A = table(d)
        res = [x % d for x in xs]
        h = build([H[x] for x in res], ns)
        idx = np.flatnonzero(h == 0)
        del h
        if len(idx) == 0:
            out[d] = (idx, np.zeros(0, dtype=np.int64))
            continue
        Td = T[res].astype(np.int64)
        nphi = Td.shape[1]
        chunk = max(1, 3_000_000 // max(nphi, len(ns)))
        keep = []
        vs = []
        for a in range(0, len(idx), chunk):
            sub = idx[a:a + chunk]
            S = digits(sub, ns)
            C = S @ Td
            ok = ~C[:, 1:].any(axis=1) if nphi > 1 else np.ones(len(sub), dtype=bool)
            keep.append(sub[ok])
            vs.append(-C[ok, 0])
        out[d] = (np.concatenate(keep), np.concatenate(vs))
    return out, xs, ns


def v1_at(idx, ns):
    return -digits(idx, ns).sum(axis=1)


def count_distinct(vals, ns, r, which, divs=None, include_v1=False):
    """sum of weights of the pairs (row, value) with value of the given parity class, over the divisors divs.
    which = 'other': v != r mod 2; 'same': v = r mod 2."""
    keys = []
    for d, (idx, v) in vals.items():
        if divs is not None and d not in divs:
            continue
        if len(idx):
            keys.append(idx.astype(np.int64) * 16384 + (v + 8192))
    if include_v1:
        N = 1
        for n in ns:
            N *= n + 1
        idx = np.arange(N, dtype=np.int64)
        keys.append(idx * 16384 + (v1_at(idx, ns) + 8192))
    if not keys:
        return 0
    u = np.unique(np.concatenate(keys))
    iu = u // 16384
    vu = u % 16384 - 8192
    odd = ((vu - r) % 2) == 1
    sel = odd if which == 'other' else ~odd
    return int(weights(iu[sel], ns).sum())


def K_other(D, M):
    vals, xs, ns = values(D, M)
    r = len(D)
    return Fraction(count_distinct(vals, ns, r, 'other'), 2 ** r)


def K_both(D, M):
    vals, xs, ns = values(D, M)
    r = len(D)
    return (Fraction(count_distinct(vals, ns, r, 'same', include_v1=True), 2 ** r),
            Fraction(count_distinct(vals, ns, r, 'other'), 2 ** r))


def new_probs(vals, ns, r, M, parity):
    """dict e -> P(v_e exists, is new at e, v_e = parity mod 2) as an integer numerator over 2^r."""
    out = {}
    for e, (idx, v) in vals.items():
        if len(idx) == 0:
            out[e] = 0
            continue
        m = ((v - parity) % 2) == 0
        for p in primes_of(e):
            f = e // p
            if f == 1:
                m &= (v1_at(idx, ns) != v)
            else:
                jf, vf = vals[f]
                if len(jf):
                    pos = np.searchsorted(jf, idx)
                    pos[pos >= len(jf)] = len(jf) - 1
                    same = (jf[pos] == idx) & (vf[pos] == v)
                    m &= ~same
        out[e] = int(weights(idx[m], ns).sum())
    return out


def f_(p):
    return Fraction(1, 2 ** (p - 2))


def SQ_of(P):
    P = sorted(P)
    prod = Fraction(1)
    for p in P:
        prod *= 1 + f_(p)
    pairs = sum(f_(P[i]) * f_(P[j]) for i in range(len(P)) for j in range(i + 1, len(P)))
    return Fraction(1, 2) + prod - 1 - Fraction(pairs) / 2


def single_structure(Do, Lp, p):
    """D-circle (a list of residues modulo Lp) has the single structure at p."""
    b = vp(Lp, p)
    pb = p ** b
    res = [x % pb for x in Do]
    vals_ = [vp(x, p) if x else b for x in res]
    j = min(vals_)
    if j >= b:
        return False
    cnt = Counter((x // p ** j) % p for x in res)
    return all(cnt.get(t, 0) == 1 for t in range(1, p))


def live_levels(Bo, Lp, p):
    b = vp(Lp, p)
    out = []
    for i in range(1, b + 1):
        occ = set(x % p ** i for x in Bo)
        par = Counter(x % p ** (i - 1) for x in occ)
        if any(c == p for c in par.values()):
            out.append(i)
    return out


def analyse_S11(D, L, full=True):
    """D of shape (S11) on Z_L (3 | L, exactly one element = 1 and one = 2 mod 3).  Returns a dict."""
    r = len(D)
    a = vp(L, 3)
    Lp = L // 3 ** a
    b1 = [x for x in D if x % 3 == 1]
    b2 = [x for x in D if x % 3 == 2]
    assert len(b1) == 1 and len(b2) == 1
    b1, b2 = b1[0], b2[0]
    P = primes_of(Lp)
    res = {'K': K_other(D, L), 'P': P, 'SQ': SQ_of(P)}
    Do = [x % Lp for x in D]
    res['single'] = {p: single_structure(Do, Lp, p) for p in P}
    res['boundE'] = res['SQ'] - sum(f_(p) for p in P if not res['single'][p]) / 4
    if not full:
        return res
    Lpp = gcd(Lp, (b1 - b2) % L)
    Ds = list(D)
    Ds.remove(b2)
    Ds = [x % Lpp for x in Ds]
    vo, xo, no = values(Do, Lp)
    A = new_probs(vo, no, r, Lp, (r + 1) % 2)
    if Lpp > 1:
        vs, xs_, ns_ = values(Ds, Lpp)
        Bn = new_probs(vs, ns_, r - 1, Lpp, (r - 1) % 2)
    else:
        vs, Bn = {}, {}
    Afr = {e: Fraction(A[e], 2 ** r) for e in A}
    Bfr = {e: Fraction(Bn.get(e, 0), 2 ** (r - 1)) for e in A}
    Bo = Do + [0]
    part, i1, hyp3, R = {}, {}, {}, set()
    comp = Fraction(0)
    for p in P:
        b = vp(Lp, p)
        pw = [p ** i for i in range(1, b + 1)]
        Op = Fraction(count_distinct(vo, no, r, 'other', divs=set(pw)), 2 ** r)
        part[p] = Op + sum(Bfr[e] for e in pw) / 2
        ll = live_levels(Bo, Lp, p)
        i1[p] = ll[0] if ll else None
        hyp3[p] = False
        if ll:
            for e in A:
                if e % p ** (ll[0] + 1) == 0:
                    if len(vo[e][0]) or (e in vs and len(vs[e][0])):
                        hyp3[p] = True
    patterns = {}
    for e in A:
        pe = primes_of(e)
        if len(pe) >= 2:
            t = Afr[e] + Bfr[e] / 2
            comp += t
            if Afr[e] + Bfr[e] > 0:
                pat = []
                for p in pe:
                    ll = live_levels(Bo, Lp, p)
                    assert vp(e, p) in ll, ('new value at a divisor that is not fully live?', D, L, e, p)
                    rank = ll.index(vp(e, p)) + 1
                    pat.append((p, rank))
                    if rank >= 2:
                        R.add(p)
                pat = tuple(pat)
                assert pat not in patterns, ('two divisors, one pattern', D, L, e)
                patterns[pat] = e
                assert Afr[e] * Bfr[e] == 0, ('alpha fails', D, L, e)
    res.update(part=part, i1=i1, hyp3=hyp3, R=R, comp=comp, patterns=patterns)
    res['acc'] = Fraction(1, 2) + sum(part.values()) + comp
    res['boundB'] = res['SQ'] - Fraction(40768, 100000) * sum(f_(p) for p in R) \
        - sum(f_(p) - part[p] for p in P if p not in R)
    return res


if __name__ == '__main__':
    print('Phi_105 has', sum(1 for c in cyclo(105) if c == -2), 'coefficient(s) -2 (x^7 and x^41)')
    print('{1,2} on Z_3:', K_both([1, 2], 3), ' known (1, 1/2)')
    print('fours on Z_3:', K_both([1, 1, 1, 1, 2, 2, 2, 2], 3), ' known K_same 145/128')
    print('{3,5,6,9,10,12} on Z_15:', K_both([3, 5, 6, 9, 10, 12], 15), ' known (17/16, 5/8)')
    print('{1,2,3,7,9,11} on Z_15:', K_both([1, 2, 3, 7, 9, 11], 15), ' known K_other 1/32')
    fam105 = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
    print('twelve on Z_105:', K_both(fam105, 105), ' known (277/256, 337/512)')
    ex = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72]
    print('fifteen on Z_105:', K_other(ex, 105), ' known 8195/16384')
