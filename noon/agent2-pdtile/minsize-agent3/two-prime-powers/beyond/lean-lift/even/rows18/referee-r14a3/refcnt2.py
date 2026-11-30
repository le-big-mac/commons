# refcnt2.py -- the referee's second counter; it shares no code with refcnt.py and uses another criterion:
# Z[Z_d] -> Z[zeta_d] factors as the tensor product over the prime powers p^a || d of Z[Z_(p^a)] -> Z[zeta_(p^a)],
# and  sum_r f(r) zeta_(p^a)^r = 0  iff  f(r0 + k p^(a-1)) does not depend on k (k = 0..p-1) for every r0.
# So b |-> the tensor product over p of the vectors  e_(r0,k) (k < p-1)  or  -sum_k' e_(r0,k') (k = p-1).
# ALL 2^m signings are gone through (no halving), with whole integer vectors and no screen.
import sys, itertools
import numpy as np


def prime_powers(d):
    out = []
    p = 2
    while d > 1:
        if d % p == 0:
            q = 1
            while d % p == 0:
                d //= p; q *= p
            out.append((p, q))
        p += 1
    return out


def vec(b, d):
    v = np.ones(1, dtype=np.int32)
    for p, q in prime_powers(d):
        r = b % q
        low = q // p
        r0, k = r % low, r // low
        w = np.zeros((low, p - 1), dtype=np.int32)
        if k < p - 1:
            w[r0, k] = 1
        else:
            w[r0, :] = -1
        v = np.kron(v, w.reshape(-1))
    return v


def all_signs(m):
    k = np.arange(1 << m, dtype=np.int64)
    E = np.empty((1 << m, m), dtype=np.int32)
    for j in range(m):
        E[:, j] = 1 - 2 * ((k >> j) & 1)
    return E


def bad_at(E, B, d):
    U = np.stack([vec(b, d) for b in B])
    ok = np.zeros(E.shape[0], dtype=bool)
    step = max(256, 6000000 // U.shape[1])
    for a in range(0, E.shape[0], step):
        ok[a:a + step] = ~(E[a:a + step] @ U).any(axis=1)
    return ok


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3; k += 1
    return k


def count(B, n):
    E = all_signs(len(B))
    sig = E.sum(axis=1)
    seen = np.zeros(E.shape[0], dtype=bool)
    least = {}
    tabs = {}
    for d in divisors(n):
        t = bad_at(E, B, d)
        tabs[d] = t
        k = int((t & ~seen).sum())
        if k:
            least[d] = k
        seen |= t
    assert (tabs[1] == (sig == 0)).all()
    return E, sig, tabs, int(seen.sum()), least


def row_pieces(B, n):
    E, sig, tabs, total, least = count(B, n)
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    cl = {}
    for i, b in enumerate(B):
        cl.setdefault(b % 3 ** j0, []).append(i)
    cl = sorted(cl.values(), key=len, reverse=True)
    sizes = tuple(len(c) for c in cl)
    F0 = sig == 0
    z = np.zeros(E.shape[0], dtype=bool)
    N = z.copy(); II = z.copy(); III = z.copy()
    for d, t in tabs.items():
        if v3(d) == 0: N |= t
        elif v3(d) == j0: II |= t
        elif v3(d) > j0: III |= t
    Np = N & ~F0
    s = [E[:, c].sum(axis=1) for c in cl]
    eq = np.ones(E.shape[0], dtype=bool)
    for a in s[1:]:
        eq &= (a == s[0])
    T = II & ~F0 & eq
    S1 = II & ~F0 & ~eq
    S = S1 & ~Np
    W = III & ~F0 & ~Np
    return {'bad': total, 'sum0': int(F0.sum()), 'outside': total - int(F0.sum()), 'split': sizes, 'j0': j0, 'T': int(T.sum()), 'S1': int(S1.sum()),
            'S': int(S.sum()), 'III': int((III & ~F0).sum()), 'W': int(W.sum()), 'NP': int(Np.sum()),
            'union': int((T | S | W | Np).sum()), 'least': least}


if __name__ == '__main__':
    n = int(sys.argv[1])
    B = [int(x) for x in sys.argv[2].split(',')]
    print('refcnt2: Z_%d %s:' % (n, B), row_pieces(B, n))
