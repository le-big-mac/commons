"""Reader's recount, from the definition, in exact integer arithmetic.

A signing e in {+1,-1}^m of a multiset (a_1..a_m) on Z_n is BAD when sum_i e_i * w^(a_i) = 0 for some n-th root of unity w.
w is a primitive d-th root of unity for exactly one divisor d of n, and the sum vanishes there if and only if the
polynomial sum_i e_i x^(a_i mod d) is divisible by the d-th cyclotomic polynomial Phi_d.  So: for every divisor d of n,
write x^k mod Phi_d as an integer vector of length phi(d); a signing is bad at d iff the signed sum of the m vectors is 0.
Every signing (all 2^m), every divisor of n (n itself and 1 included).  int64 throughout, sizes asserted.
usage: reader_recount.py NAME   (NAME one of e14, e15, o14, o15red, o14red)
"""
import sys
import numpy as np

CASES = {
    'e14': (1890, [97, 298, 298, 500, 500, 870, 870, 1042, 1072, 1072, 1414, 1414, 1426, 1426]),
    'e15': (30030, [4950, 6440, 7590, 8580, 9303, 9870, 10017, 10731, 11010, 12870, 16590, 17160, 23170, 23310, 23604]),
    'o14': (945, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]),
}
CASES['o15red'] = (15015, sorted(a % 15015 for a in CASES['e15'][1]))
CASES['o14red'] = (945, sorted(a % 945 for a in CASES['e14'][1]))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    if n > 1:
        r = -r
    return r


def cyclotomic(d):
    """Phi_d as a list of python ints, lowest degree first: product of (x^e - 1)^mu(d/e) over e | d."""
    num = [1]
    den = []
    for e in divisors(d):
        mu = mobius(d // e)
        if mu == 1:
            new = [0] * (len(num) + e)
            for i, c in enumerate(num):
                new[i + e] += c
                new[i] -= c
            num = new
        elif mu == -1:
            den.append(e)
    for e in den:
        # exact division of num by (x^e - 1): num = q * (x^e - 1)  =>  q[i] = q[i+e]... solve from the top
        deg = len(num) - 1
        q = [0] * (deg - e + 1)
        work = num[:]
        for i in range(deg, e - 1, -1):
            c = work[i]
            q[i - e] = c
            work[i] -= c
            work[i - e] += c
        assert all(c == 0 for c in work), ('division not exact', d, e)
        num = q
    while num and num[-1] == 0:
        num.pop()
    assert num[-1] == 1
    return num


def phi(d):
    return sum(1 for k in range(1, d + 1) if np.gcd(k, d) == 1)


def powers_mod_phi(d, wanted):
    """dict k -> int64 vector of x^k mod Phi_d, for the k in wanted (k < d)."""
    P = cyclotomic(d)
    deg = len(P) - 1
    assert deg == phi(d), (d, deg)
    low = np.array(P[:-1], dtype=np.int64)        # Phi_d = x^deg + low
    out = {}
    v = np.zeros(deg, dtype=np.int64)
    if deg == 0:
        raise AssertionError
    v[0] = 1
    wanted = set(wanted)
    top = max(wanted)
    for k in range(0, top + 1):
        if k in wanted:
            out[k] = v.copy()
        # multiply by x and reduce
        c = v[-1]
        v = np.roll(v, 1)
        v[0] = 0
        if c:
            v = v - c * low
        assert np.abs(v).max() < 2 ** 40
    return out


def main(name):
    n, A = CASES[name]
    m = len(A)
    N = 1 << m
    # all signings: bit i of s set  <=>  e_i = -1
    idx = np.arange(N, dtype=np.int64)
    S = np.empty((N, m), dtype=np.int64)
    for i in range(m):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    bad_any = np.zeros(N, dtype=bool)
    print(name, 'n =', n, 'm =', m, 'multiset', A, flush=True)
    per = []
    for d in divisors(n):
        res = [a % d for a in A]
        if d == 1:
            # Phi_1 = x - 1: the sum of the signs must be 0
            bad = (S.sum(axis=1) == 0)
        else:
            tab = powers_mod_phi(d, res)
            V = np.stack([tab[r] for r in res])       # m x phi(d)
            bad = np.zeros(N, dtype=bool)
            step = max(1, (64 << 20) // (8 * V.shape[1]))   # about 64 MB a chunk
            for lo in range(0, N, step):
                T = S[lo:lo + step] @ V
                bad[lo:lo + step] = ~T.any(axis=1)
        c = int(bad.sum())
        new = int((bad & ~bad_any).sum())
        bad_any |= bad
        per.append((d, c, new))
        print('  d = %6d: bad at d %6d, new %6d, union so far %6d' % (d, c, new, int(bad_any.sum())), flush=True)
    total = int(bad_any.sum())
    print('RESULT', name, 'Z_%d' % n, 'bad signings', total, 'of', N, flush=True)
    # sums of signs of the bad signings (for the reader's own interest)
    sums = S[bad_any].sum(axis=1)
    u, cnt = np.unique(np.abs(sums), return_counts=True)
    print('  |sum of signs| among the bad:', dict(zip(u.tolist(), cnt.tolist())))


if __name__ == '__main__':
    main(sys.argv[1])
