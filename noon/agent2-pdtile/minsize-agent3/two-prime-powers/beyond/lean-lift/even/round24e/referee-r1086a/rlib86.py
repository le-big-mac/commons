# Referee's own counter, written from the definition (not from the author's code).
# A signing eps of a multiset is bad at d if sum_b eps_b zeta^b = 0 at the primitive d-th roots.
# Exact integer arithmetic: Z[zeta_d] is the tensor product of the Z[zeta_q], q the prime powers of d,
# and for q = p^a the powers zeta^r with r = s + t*(q/p), t < p-1, are a basis; the power with t = p-1
# is minus the sum of the others with the same s.  So every element b gets an integer vector f_b and
# eps is bad at d exactly if sum_b eps_b f_b = 0.
import numpy as np


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p
                q *= p
            out.append((p, q))
        p += 1
    if n > 1:
        out.append((n, n))
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def form_dict(b, fac):
    vec = {tuple(b % q for p, q in fac): 1}
    for i, (p, q) in enumerate(fac):
        step = q // p
        new = {}
        for key, c in vec.items():
            r = key[i]
            s = r % step
            t = r // step
            if t < p - 1:
                new[key] = new.get(key, 0) + c
            else:
                for t2 in range(p - 1):
                    k2 = key[:i] + (s + t2 * step,) + key[i + 1:]
                    new[k2] = new.get(k2, 0) - c
        vec = {k: c for k, c in new.items() if c}
    return vec


def forms(elems, d):
    m = len(elems)
    if d == 1:
        return np.ones((m, 1), dtype=np.int64)
    fac = factor(d)
    rows = [form_dict(b % d, fac) for b in elems]
    cols = {}
    for vec in rows:
        for k in vec:
            if k not in cols:
                cols[k] = len(cols)
    F = np.zeros((m, max(1, len(cols))), dtype=np.int64)
    for i, vec in enumerate(rows):
        for k, c in vec.items():
            F[i, cols[k]] = c
    return F


_S = {}


def signs(m):
    if m not in _S:
        idx = np.arange(1 << m, dtype=np.int64)
        _S[m] = np.stack([1 - 2 * ((idx >> i) & 1) for i in range(m)], axis=1)
    return _S[m]


def bad_set(elems, d):
    """bool array over the 2^m signings (bit i of the index set = sign -1 on element i)"""
    F = forms(elems, d)
    return ~((signs(len(elems)) @ F).any(axis=1))


def sums(m):
    return signs(m).sum(axis=1)


def split_level(elems, n):
    """least j >= 1 such that the elements meet two classes modulo 3^j (None if never, up to v3(n))"""
    k = v3(n)
    for j in range(1, k + 1):
        if len(set(b % 3 ** j for b in elems)) > 1:
            return j
    return None


def three_split(elems, n):
    j = split_level(elems, n)
    if j is None:
        return (len(elems),)
    cnt = {}
    for b in elems:
        cnt[b % 3 ** j] = cnt.get(b % 3 ** j, 0) + 1
    return tuple(sorted(cnt.values(), reverse=True))


def crt(pairs):
    """pairs = [(residue, modulus), ...], pairwise coprime moduli"""
    x, m = 0, 1
    for r, q in pairs:
        t = ((r - x) * pow(m, -1, q)) % q
        x += m * t
        m *= q
    return x % m
