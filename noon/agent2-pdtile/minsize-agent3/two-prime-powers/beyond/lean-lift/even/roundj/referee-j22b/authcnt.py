# Exact counter of bad signings, written from the definition (role J22).  Integers only.
#
# Definition: B a multiset of m elements of Z_n, n odd; a signing eps is bad at d (d | n) if
#   sum_b eps_b * z^b = 0 at the primitive d-th roots of unity z; bad if bad at some d | n (d = 1 included).
#
# Criterion used (integers only).  Put f(r) = sum of eps_b over the b congruent to r modulo d, a function on Z_d.
# For the distinct primes p_1..p_k of d let K = prod_i (delta_0 - delta_{d/p_i}) (convolution on Z_d).
# The Fourier transform of f*K at k is fhat(k) * prod_i (1 - w^(k*d/p_i)), w = exp(2 pi i/d); the i-th factor is 0
# exactly if p_i | k.  So f*K = 0 (as an integer function on Z_d)  <=>  fhat(k) = 0 for every k prime to d
# <=>  the sum vanishes at the primitive d-th roots.  f*K is linear in eps: f*K = sum_b eps_b * w_b, where w_b is
# K moved by b: 2^k entries +-1.  So "bad at d" is: sum_b eps_b w_b = 0, an identity of integer vectors.
#
# Counting: two halves of the multiset; the vectors of the first half are put into a table, those of the second
# looked up with the sign changed; a bit per signing collects the union over the divisors.
import sys, itertools
import numpy as np


def factor(n):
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
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def wvectors(B, d):
    """the integer vectors w_b on Z_d (as a dense matrix over the positions that occur)"""
    ps = sorted(factor(d))
    cols = {}
    rows = []
    for b in B:
        r = {}
        for S in itertools.product((0, 1), repeat=len(ps)):
            pos = (b + sum(d // p for p, s in zip(ps, S) if s)) % d
            sg = -1 if sum(S) % 2 else 1
            r[pos] = r.get(pos, 0) + sg
        rows.append(r)
        for pos in r:
            cols.setdefault(pos, len(cols))
    W = np.zeros((len(B), len(cols)), dtype=np.int64)
    for i, r in enumerate(rows):
        for pos, v in r.items():
            W[i, cols[pos]] = v
    return W


def signs(k):
    """all 2^k sign vectors; row index i has sign -1 at place t exactly if bit t of i is set"""
    idx = np.arange(1 << k, dtype=np.int64)[:, None]
    bits = (idx >> np.arange(k, dtype=np.int64)[None, :]) & 1
    return 1 - 2 * bits


def bad_at(B, d, h=None):
    """boolean array over the 2^m signings (index = i1 + (i2 << h)): bad at d"""
    m = len(B)
    if h is None:
        h = m // 2
    W = wvectors(B, d)
    V1 = signs(h) @ W[:h]
    V2 = signs(m - h) @ W[h:]
    out = np.zeros(1 << m, dtype=bool)
    table = {}
    for i in range(V1.shape[0]):
        table.setdefault(V1[i].tobytes(), []).append(i)
    table = {k: np.array(v, dtype=np.int64) for k, v in table.items()}
    V2n = -V2
    for j in range(V2n.shape[0]):
        hit = table.get(V2n[j].tobytes())
        if hit is not None:
            out[hit + (j << h)] = True
    return out


def sums(m, h=None):
    """the sum of the signs of every signing, in the same indexing"""
    if h is None:
        h = m // 2
    s1 = signs(h).sum(axis=1)
    s2 = signs(m - h).sum(axis=1)
    return (s1[None, :] + s2[:, None]).reshape(-1)


def first_split(B, n):
    """from the definition: sizes of the classes modulo 3^j at the least j (3^j | n) with more than one class"""
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None


def count(B, n, verbose=False):
    m = len(B)
    s = sums(m)
    tot = np.zeros(1 << m, dtype=bool)
    prime3 = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in divisors(n):
        bd = bad_at(B, d)
        per[d] = int(bd.sum())
        tot |= bd
        if d % 3:
            prime3 |= bd
        if verbose:
            print("  d = %6d: bad at d: %8d" % (d, per[d]), flush=True)
    zero = (s == 0)
    res = dict(bad=int(tot.sum()), sum0=int(zero.sum()), outside=int((tot & ~zero).sum()),
               sum0_all_bad=bool((tot | ~zero).all()), nprime=int((prime3 & ~zero).sum()), per=per)
    return res


if __name__ == "__main__":
    pass
