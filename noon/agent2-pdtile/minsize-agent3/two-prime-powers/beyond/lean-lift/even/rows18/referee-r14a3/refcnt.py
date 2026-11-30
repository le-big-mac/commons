# refcnt.py -- the referee's own exact counter, written from the definitions (no code of the author's).
# A signing eps of a multiset B in Z_n is bad at d (d | n) iff sum eps_b zeta_d^b = 0, i.e. iff
# sum eps_b x^(b mod d) == 0 modulo Phi_d(x).  Phi_d = prod_{e|d} (x^e - 1)^mu(d/e) (integer arithmetic),
# the rows x^j mod Phi_d by recurrence; a random integer functional is used as a screen only, and every
# candidate is then checked on the whole integer vector.
import sys, math, random, time
import numpy as np


def factorize(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, a in factorize(n).items():
        ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)


def mobius(n):
    f = factorize(n)
    if any(a > 1 for a in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def phi(n):
    r = n
    for p in factorize(n):
        r = r // p * (p - 1)
    return r


_cyc = {}


def cyclo(d):
    if d in _cyc:
        return _cyc[d]
    num = [1]
    den = []
    for e in divisors(d):
        mu = mobius(d // e)
        if mu == 1:
            new = [0] * (len(num) + e)
            for i, c in enumerate(num):
                if c:
                    new[i + e] += c
                    new[i] -= c
            num = new
        elif mu == -1:
            den.append(e)
    for e in den:
        # exact division by x^e - 1:  a[i] = q[i-e] - q[i]
        q = [0] * (len(num) - e)
        for i in range(len(q)):
            q[i] = (q[i - e] if i >= e else 0) - num[i]
        # check
        for i in range(len(num)):
            v = (q[i - e] if 0 <= i - e < len(q) else 0) - (q[i] if i < len(q) else 0)
            assert v == num[i]
        num = q
    while num and num[-1] == 0:
        num.pop()
    assert len(num) - 1 == phi(d) and num[-1] == 1, (d, len(num))
    f = factorize(d)
    if d > 1:
        assert sum(num) == (list(f)[0] if len(f) == 1 else 1)
    _cyc[d] = num
    return num


_rows = {}
_rng_proj = np.random.RandomState(20261130)


def rows(d):
    if d in _rows:
        return _rows[d]
    pol = cyclo(d)
    ph = len(pol) - 1
    low = np.array(pol[:ph], dtype=np.int64)
    R = np.zeros((d, ph), dtype=np.int8)
    cur = np.zeros(ph, dtype=np.int64)
    cur[0] = 1
    for j in range(d):
        assert np.abs(cur).max() <= 120
        R[j] = cur
        top = int(cur[ph - 1])
        nxt = np.zeros(ph, dtype=np.int64)
        nxt[1:] = cur[:-1]
        if top:
            nxt -= top * low
        cur = nxt
    assert cur[0] == 1 and not cur[1:].any(), d  # x^d == 1 modulo Phi_d
    r = _rng_proj.randint(-(1 << 28), 1 << 28, size=ph).astype(np.int64)
    pr = R.astype(np.int64) @ r
    _rows[d] = (R, pr)
    return _rows[d]


_signs = {}


def signs(m):
    if m not in _signs:
        k = np.arange(1 << (m - 1), dtype=np.int64)
        E = np.ones((1 << (m - 1), m), dtype=np.int64)
        for j in range(1, m):
            E[:, j] = 1 - 2 * ((k >> (j - 1)) & 1)
        _signs[m] = E
    return _signs[m]


def bad_table(B, divs):
    """for each d in divs: boolean array over the signings with first sign + : bad at d (exact)."""
    m = len(B)
    E = signs(m)
    out = {}
    for d in divs:
        R, pr = rows(d)
        idx = [b % d for b in B]
        s = E @ pr[idx]
        cand = np.flatnonzero(s == 0)
        ok = np.zeros(E.shape[0], dtype=bool)
        if len(cand):
            M = R[idx].astype(np.int64)
            step = max(1, 4000000 // max(1, M.shape[1]))
            for a in range(0, len(cand), step):
                c = cand[a:a + step]
                z = E[c] @ M
                ok[c[~z.any(axis=1)]] = True
        out[d] = ok
    return E, out


def v_p(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def nprime(B, n):
    """|N'(B)|: signings outside sum 0 bad at some divisor of n prime to 3 (full count)."""
    n3 = n // 3 ** v_p(n, 3)
    E, bad = bad_table(B, divisors(n3))
    sig = E.sum(axis=1)
    acc = np.zeros(E.shape[0], dtype=bool)
    for d, a in bad.items():
        acc |= a
    return 2 * int((acc & (sig != 0)).sum())


def split_level(B, p, start=1, maxk=12):
    """least j >= start such that B meets more than one class modulo p^j; None if none up to maxk."""
    for j in range(start, maxk + 1):
        if len(set(b % p ** j for b in B)) > 1:
            return j
    return None


def classes(B, mod):
    cl = {}
    for i, b in enumerate(B):
        cl.setdefault(b % mod, []).append(i)
    return sorted(cl.values(), key=lambda c: (-len(c), c))


def total_bad(B, n):
    E, bad = bad_table(B, divisors(n))
    acc = np.zeros(E.shape[0], dtype=bool)
    least = {}
    for d in sorted(bad):
        new = bad[d] & ~acc
        k = 2 * int(new.sum())
        if k:
            least[d] = k
        acc |= bad[d]
    return 2 * int(acc.sum()), least


def pieces(B, n):
    """all the pieces of the text for a multiset B with 3-split (14,2,2); None if the split is another."""
    k3 = v_p(n, 3)
    j0 = split_level(B, 3, 1, k3)
    if j0 is None:
        return None
    cl = classes(B, 3 ** j0)
    if tuple(len(c) for c in cl) != (14, 2, 2):
        return None
    Ci, Pi, P2i = cl
    divs = divisors(n)
    E, bad = bad_table(B, divs)
    sig = E.sum(axis=1)
    F0 = sig == 0
    assert (F0 == bad[1]).all()
    z = np.zeros(E.shape[0], dtype=bool)
    N = z.copy(); II = z.copy(); III = z.copy(); LOW = z.copy(); ALL = z.copy()
    for d in divs:
        v = v_p(d, 3)
        ALL |= bad[d]
        if v == 0:
            N |= bad[d]
        elif v < j0:
            LOW |= bad[d]
        elif v == j0:
            II |= bad[d]
        else:
            III |= bad[d]
    Np = N & ~F0
    sC = E[:, Ci].sum(axis=1); sP = E[:, Pi].sum(axis=1); sP2 = E[:, P2i].sum(axis=1)
    eq = (sC == sP) & (sP == sP2)
    T = II & ~F0 & eq
    S1 = II & ~F0 & ~eq
    S = S1 & ~Np
    W = III & ~F0 & ~Np
    BADo = ALL & ~F0
    r = {'j0': j0}
    r['lemmaT_low_in_N'] = bool((LOW & ~N).sum() == 0)
    r['cover'] = bool((BADo & ~(T | S | W | Np)).sum() == 0)
    r['T'] = 2 * int(T.sum()); r['S1'] = 2 * int(S1.sum()); r['S'] = 2 * int(S.sum())
    r['W'] = 2 * int(W.sum()); r['III'] = 2 * int((III & ~F0).sum()); r['NP'] = 2 * int(Np.sum())
    r['BAD'] = 2 * int(BADo.sum()); r['F0'] = 2 * int(F0.sum())
    r['disjoint'] = bool(r['T'] + r['S'] + r['W'] + r['NP'] == 2 * int((T | S | W | Np).sum()))
    C = [B[i] for i in Ci]; P = [B[i] for i in Pi]; P2 = [B[i] for i in P2i]
    r['nA'] = nprime(C + P, n); r['nA2'] = nprime(C + P2, n)
    # the 3-split of C
    j1 = split_level(C, 3, j0 + 1, k3)
    r['splitC'] = (14,)
    r['mQ'] = None
    if j1 is not None:
        clC = classes(C, 3 ** j1)
        r['splitC'] = tuple(len(c) for c in clC)
        if r['splitC'] == (10, 2, 2):
            C10 = [C[i] for i in clC[0]]; Q = [C[i] for i in clC[1]]; Q2 = [C[i] for i in clC[2]]
            r['nQ'] = nprime(C10 + Q, n); r['nQ2'] = nprime(C10 + Q2, n)
            r['mQ'] = min(r['nQ'], r['nQ2'])
    # the structure of 5
    k5 = v_p(n, 5)
    r['heavy'] = None; r['place'] = None
    if k5:
        i5 = split_level(B, 5, 1, k5)
        if i5 is not None:
            c5 = classes(B, 5 ** i5)
            sizes = tuple(len(c) for c in c5)
            r['lev5'] = i5
            r['sizes5'] = sizes
            if len(sizes) == 5:
                r['heavy'] = sizes
                def where(idx):
                    return sorted(t for t, c in enumerate(c5) if any(i in c for i in idx))
                wP, wP2 = where(Pi), where(P2i)
                misses = [t for t, c in enumerate(c5) if not any(i in c for i in Ci)]
                r['Cmisses'] = [sizes[t] for t in misses]
                r['Pin'] = [sizes[t] for t in wP]; r['P2in'] = [sizes[t] for t in wP2]
                r['sameclass'] = (wP == wP2 and len(wP) == 1)
    k7 = v_p(n, 7)
    if k7:
        i7 = split_level(B, 7, 1, k7)
        if i7 is not None:
            r['sizes7'] = tuple(len(c) for c in classes(B, 7 ** i7))
    return r


if __name__ == '__main__':
    n = int(sys.argv[1])
    B = [int(x) for x in sys.argv[2].split(',')]
    t = time.time()
    tb, least = total_bad(B, n)
    print('refcnt: Z_%d %s: %d bad signings of %d; by the least divisor: %s' % (n, B, tb, 2 ** len(B), least))
    print(pieces(B, n))
    print('seconds %.1f' % (time.time() - t))
