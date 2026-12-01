"""recount43.py (the reader of section 43): exact count of the bad signings of a multiset B in Z_n, n odd.

A signing eps is bad at d | n iff  sum_b eps_b zeta_d^b = 0.  Exact test used here:
Z[zeta_d] is the tensor product of the Z[zeta_q], q = p^a the prime powers of d, and Z[zeta_q] has the Z-basis
zeta_q^j, 0 <= j < phi(q); for j = phi(q) + s (0 <= s < q/p) the relation sum_{t<p} zeta_q^(s + t q/p) = 0 gives
zeta_q^j = - sum_{t<p-1} zeta_q^(s + t q/p).  So each element b becomes an integer vector (its coordinates in that
basis), and a signing is bad at d iff the signed sum of these integer vectors is the zero vector.  Only integers.
(The primitive root used is the product of the zeta_q; vanishing at one primitive d-th root is vanishing at all.)

The integer matrix M_d (rows: basis elements, columns: the m elements) is cut down to a set of rows that spans its
row space over Q (exact elimination with Fractions): M eps = 0 iff those rows vanish on eps.

Two ways to list the signings with R eps = 0, both in integers:
  mitm:   the 2^(m/2) partial sums of each half as integer vectors, joined on exact equality (numpy.unique on rows);
  direct: one row over all 2^m signings by doubling (int16), the other rows on the survivors.

usage:  recount43.py selftest
        recount43.py count  KEY  (mitm|direct)       KEY in: new24 new26 old24 old26
"""
import sys, json, time, itertools, random
from fractions import Fraction
import numpy as np

T0 = time.time()
TW = '/home/agent3/lean/lift-check/even/twenty-four/'


def factor(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            f.append((p, a))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def column(b, pps):
    """coordinates of zeta_d^b in the tensor basis: dict {index tuple: integer}"""
    terms = {(): 1}
    for p, a in pps:
        q = p ** a
        step = q // p
        phi = q - step
        j = b % q
        new = {}
        if j < phi:
            for idx, c in terms.items():
                new[idx + (j,)] = c
        else:
            s = j - phi
            for idx, c in terms.items():
                for t in range(p - 1):
                    new[idx + (s + t * step,)] = -c
        terms = new
    return terms


def matrix_rows(B, d):
    pps = factor(d)
    cols = {b: column(b, pps) for b in set(B)}
    rows = {}
    for i, b in enumerate(B):
        for idx, c in cols[b].items():
            rows.setdefault(idx, [0] * len(B))[i] += c
    return set(tuple(r) for r in rows.values())


def row_basis(rows, m):
    basis = []
    chosen = []
    for r in sorted(rows):
        v = [Fraction(x) for x in r]
        for piv, br in basis:
            if v[piv] != 0:
                f = v[piv]
                v = [x - f * y for x, y in zip(v, br)]
        nz = [i for i, x in enumerate(v) if x != 0]
        if nz:
            piv = nz[0]
            f = v[piv]
            basis.append((piv, [x / f for x in v]))
            chosen.append(r)
    return np.array(chosen, dtype=np.int64).reshape(len(chosen), m)


def signs(k):
    idx = np.arange(1 << k, dtype=np.int64)
    return 1 - 2 * ((idx[:, None] >> np.arange(k, dtype=np.int64)) & 1)


def bad_mitm(R, m):
    h = m // 2
    A = signs(h) @ R[:, :h].T
    Bm = -(signs(m - h) @ R[:, h:].T)
    u, inv = np.unique(np.concatenate([A, Bm]), axis=0, return_inverse=True)
    inv = np.asarray(inv).ravel()
    ia, ib = inv[:len(A)], inv[len(A):]
    oa, ob = np.argsort(ia, kind='stable'), np.argsort(ib, kind='stable')
    sa, sb = ia[oa], ib[ob]
    out = []
    for g in np.intersect1d(sa, sb):
        I = oa[np.searchsorted(sa, g, 'left'):np.searchsorted(sa, g, 'right')]
        J = ob[np.searchsorted(sb, g, 'left'):np.searchsorted(sb, g, 'right')]
        out.append(((J[:, None] << h) | I[None, :]).ravel())
    return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)


def bad_direct(R, m):
    k0 = int(np.argmax((R != 0).sum(axis=1)))
    r0 = R[k0]
    s = np.zeros(1, dtype=np.int16)
    for i in range(m):
        c = np.int16(r0[i])
        s = np.concatenate([s + c, s - c])
    surv = np.flatnonzero(s == 0).astype(np.int64)
    del s
    for k in range(len(R)):
        if k == k0 or len(surv) == 0:
            continue
        acc = np.zeros(len(surv), dtype=np.int64)
        for i in range(m):
            if R[k, i]:
                acc += int(R[k, i]) * (1 - 2 * ((surv >> i) & 1))
        surv = surv[acc == 0]
    return surv


def count(B, n, way, quiet=False):
    m = len(B)
    ds = divisors(n)
    assert len(ds) < 255
    least = np.full(1 << m, 255, dtype=np.uint8)
    nbad = np.zeros(1 << m, dtype=np.uint8)
    per = {}
    for k, d in enumerate(ds):
        R = row_basis(matrix_rows(B, d), m)
        idx = bad_mitm(R, m) if way == 'mitm' else bad_direct(R, m)
        assert len(np.unique(idx)) == len(idx)
        per[d] = len(idx)
        if len(idx):
            nbad[idx] += 1
            sub = idx[least[idx] == 255]
            least[sub] = k
        if not quiet and len(idx):
            print(f'  d={d} rank={len(R)} bad at d: {len(idx)}  ({time.time() - T0:.0f} s)', flush=True)
    return ds, least, nbad, per


def brute_float(B, n):
    m = len(B)
    ds = divisors(n)
    S = signs(m).astype(np.float64)
    res = {}
    for d in ds:
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        res[d] = set(np.flatnonzero(np.abs(S @ z) < 1e-9).tolist())
    return res


def selftest():
    rnd = random.Random(431)
    cases = 0
    for n in (9, 15, 27, 45, 75, 105, 135, 225, 315, 675, 1155):
        for m in (6, 9, 10, 12):
            for rep in range(3):
                base = [rnd.randrange(n) for _ in range(m)]
                if rep == 1:
                    base = sorted(base[:m // 2] * 2 + base[:m % 2])
                if rep == 2:   # structured: unions of cosets, so that many signings are bad
                    ps = [p for p, a in factor(n)]
                    base = []
                    while len(base) < m:
                        p = rnd.choice(ps)
                        s = rnd.randrange(n)
                        base += [(s + t * (n // p)) % n for t in range(p)]
                    base = base[:m]
                want = brute_float(base, n)
                for way in ('mitm', 'direct'):
                    ds = divisors(n)
                    for d in ds:
                        R = row_basis(matrix_rows(base, d), len(base))
                        got = bad_mitm(R, len(base)) if way == 'mitm' else bad_direct(R, len(base))
                        assert set(got.tolist()) == want[d], (n, m, rep, d, way)
                cases += 1
    print('selftest: cases', cases, 'all divisors, both ways, equal to the floating brute force: OK')


def load(key):
    if key.startswith('new'):
        J = json.load(open(TW + 'final43.json'))[key[3:]]
        return J['elements'], J['n'], J
    J = json.load(open(TW + 'final24.json'))[key[3:]]
    return sorted(J['pairs'] * 2), J['n'], J


def polymod(P, Phi):
    """remainder of the integer polynomial P (list, low degree first) modulo the monic Phi; exact"""
    P = P[:]
    dphi = len(Phi) - 1
    for k in range(len(P) - 1, dphi - 1, -1):
        c = P[k]
        if c:
            for j in range(dphi + 1):
                P[k - dphi + j] -= c * Phi[j]
    return P[:dphi]


def cyclo(d):
    """Phi_d over the integers, by exact division of X^d - 1 by the Phi_e, e | d, e < d"""
    def mul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] += x * y
        return r
    def div(a, b):
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for k in range(len(a) - 1, len(b) - 2, -1):
            c = a[k]
            q[k - len(b) + 1] = c
            if c:
                for j in range(len(b)):
                    a[k - len(b) + 1 + j] -= c * b[j]
        assert not any(a)
        return q
    memo = {}
    def phi(e):
        if e not in memo:
            num = [-1] + [0] * (e - 1) + [1]
            for f in divisors(e):
                if f < e:
                    num = div(num, phi(f))
            memo[e] = num
        return memo[e]
    return phi(d)


def bad_at_poly(B, eps, d, Phi):
    P = [0] * d
    for b, e in zip(B, eps):
        P[b % d] += e
    return not any(polymod(P, Phi))


def main():
    if sys.argv[1] == 'selftest':
        selftest()
        return
    key, way = sys.argv[2], sys.argv[3]
    B, n, J = load(key)
    m = len(B)
    print(f'{key} ({way}): m={m} n={n} = {factor(n)} different values {len(set(B))}', flush=True)
    ds, least, nbad, per = count(B, n, way)
    total = int((least != 255).sum())
    first = {ds[k]: int(c) for k, c in enumerate(np.bincount(least, minlength=256)[:len(ds)]) if c}
    print(f'RESULT {key} ({way}): total bad = {total} of {1 << m}')
    print(f'RESULT {key} ({way}): by least bad divisor = {first}')
    print(f'RESULT {key} ({way}): bad at d (all, d by d) = { {d: c for d, c in per.items() if c} }')
    only = {}
    for k, d in enumerate(ds):
        if per[d]:
            only[d] = int(((least == k) & (nbad == 1)).sum())
    print(f'RESULT {key} ({way}): bad at d and at no other divisor of n = {only}')
    rec = {int(a): b for a, b in J['first'].items()}
    print(f'COMPARE {key} ({way}): total equal to the file: {total == J["count"]} ({J["count"]}); split equal to the file: {first == rec}')
    np.save(f'least-{key}-{way}.npy', least)
    np.save(f'nbad-{key}-{way}.npy', nbad)
    # an independent exact look at the small divisors: polynomial division by Phi_d over the integers
    rnd = random.Random(43)
    small = [d for d in ds if d <= 1000]
    Phis = {d: cyclo(d) for d in small}
    sample = [rnd.randrange(1 << m) for _ in range(300)]
    bad_idx = np.flatnonzero(least != 255)
    sample += [int(bad_idx[rnd.randrange(len(bad_idx))]) for _ in range(300)]
    for dd in (25, 225):
        if dd in ds:
            sample += np.flatnonzero(least == ds.index(dd)).tolist()
    ok = 0
    for s in sample:
        eps = [1 - 2 * ((s >> i) & 1) for i in range(m)]
        bads = [d for d in small if bad_at_poly(B, eps, d, Phis[d])]
        want = ds[least[s]] if least[s] != 255 else None
        got = bads[0] if bads else None
        if want is not None and want > 1000:
            continue
        assert got == want, (s, got, want)
        ok += 1
    print(f'POLY {key} ({way}): {ok} signings (300 at random, 300 bad ones at random, and every one first bad at 25 or 225): '
          f'least bad divisor among the {len(small)} divisors up to 1000 by exact division by Phi_d: equal to the count: OK')
    print(f'time {time.time() - T0:.0f} s')


if __name__ == '__main__':
    main()
