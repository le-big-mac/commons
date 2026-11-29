"""Role N2, nine elements.  Exact counts from the definition, and the structures and bounds used in result.md.

bad_at(B, d): for a list B of integers (a multiset of residues) and a modulus d, the boolean vector over all 2^m
signings eps (signing number s gives element i the sign -1 iff bit i of s is 1) of
        sum_b eps_b zeta_d^b = 0,
tested exactly: the polynomial sum_b eps_b X^(b mod d) is divisible by Phi_d(X).  With g = rad(d), N = d/g one has
Phi_d(X) = Phi_g(X^N); writing b mod d = u + N*t (0 <= u < N) the polynomial is sum_u X^u Q_u(X^N) with
Q_u(Y) = sum_{b: u_b = u} eps_b Y^(t_b), and it is divisible by Phi_g(X^N) iff every Q_u(Y) is divisible by Phi_g(Y)
(the remainders R_u of the Q_u give sum_u X^u R_u(X^N), of degree < N*phi(g) = phi(d): the remainder modulo Phi_d).
Integer arithmetic only.  cyclo and redmat (X^t mod Phi_g as integer vectors) are imported from the tested program
/home/agent3/signspicture/eng.py, which is read and not changed.
"""
import sys
import numpy as np
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, '/home/agent3/signspicture')
from eng import cyclo, redmat


def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


_S = {}
def signs(m):
    if m not in _S:
        idx = np.arange(1 << m, dtype=np.int64)
        _S[m] = 1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)
    return _S[m]


def bad_at(B, d):
    m = len(B); g = 1
    for p in factor(d): g *= p
    N = d // g; R = redmat(g); k = R.shape[1]
    us = sorted(set((b % d) % N for b in B)); pos = {u: j for j, u in enumerate(us)}
    M = np.zeros((m, len(us) * k), dtype=np.int64)
    for i, b in enumerate(B):
        r = b % d; u = r % N; t = r // N
        M[i, pos[u] * k:(pos[u] + 1) * k] += R[t]
    return ~np.any(signs(m) @ M, axis=1)


def bad_all(B, n):
    """dict d -> vector, for every divisor d of n"""
    return {d: bad_at(B, d) for d in divisors(n)}


def union(vs, m):
    out = np.zeros(1 << m, dtype=bool)
    for v in vs: out |= v
    return out


def crt(res, mods):
    """the integer modulo prod(mods) with the given residues (mods pairwise coprime)"""
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q; x += r * Mq * pow(Mq, -1, q)
    return x % n, n


# ---------- the trees ----------
def level_groups(B, p, i):
    """groups at level i of p: list of lists of subclasses (each a list of indices into B)"""
    groups = {}
    for idx, b in enumerate(B):
        groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(idx)
    return [list(sub.values()) for sub in groups.values()]


def live_levels(B, p, a):
    return [i for i in range(1, a + 1) if any(len(g) == p for g in level_groups(B, p, i))]


def full_structure(B, p, i):
    """(sorted subclass sizes of the full group, R) for a live level i; asserts that there is exactly one full group"""
    fulls = [g for g in level_groups(B, p, i) if len(g) == p]
    assert len(fulls) == 1
    sizes = tuple(sorted((len(s) for s in fulls[0]), reverse=True))
    return sizes, len(B) - sum(sizes)


def first_split(B, p, a):
    """(level, sorted class sizes) of the first level at which B has at least two classes modulo p^i; (0, (m,)) if none"""
    for i in range(1, a + 1):
        cl = {}
        for b in B: cl[b % p ** i] = cl.get(b % p ** i, 0) + 1
        if len(cl) > 1: return i, tuple(sorted(cl.values(), reverse=True))
    return 0, (len(B),)


def canon(labels):
    seen = {}; out = []
    for x in labels:
        if x not in seen: seen[x] = len(seen)
        out.append(seen[x])
    return tuple(out)


def live_pairs(B, p, a):
    """the pairs (partition modulo p^(i-1), partition modulo p^i) of the index set at the live levels i, in order"""
    return [(canon([b % p ** (i - 1) for b in B]), canon([b % p ** i for b in B])) for i in live_levels(B, p, a)]


# ---------- the bounds of the third text, for nine elements ----------
def c(r): return Fr(comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)
def PS(r, v):
    if abs(v) > r or (r + v) % 2: return Fr(0)
    return Fr(comb(r, (r + v) // 2), 2 ** r)

E3 = {1: Fr(0), 2: Fr(0)}
def term2(r0, r1):
    if r0 in (3, 5) and r1 in (3, 5): return E3[r0] * E3[r1] / 2
    return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
def term3(r0, r1, r2):
    g = sum(PS(r0, v) * PS(r1, v) * PS(r2, v) for v in range(-9, 10) if v != 0)
    return g + (c(r0) + E3[r0]) * (c(r1) + E3[r1]) * (c(r2) + E3[r2]) - c(r0) * c(r1) * c(r2)
def splits(m):
    two = [(r0, m - r0) for r0 in range(m - 1, 0, -1) if r0 >= m - r0]
    three = [(r0, r1, m - r0 - r1) for r0 in range(m, 0, -1) for r1 in range(r0, 0, -1) if 1 <= m - r0 - r1 <= r1]
    return two, three
def T3(sizes):
    """the term of Proposition 3 of the third text for the class sizes at the first split"""
    if len(sizes) == 1: return Fr(0)
    return term2(*sizes) if len(sizes) == 2 else term3(*sizes)
for _m in range(3, 10):
    _two, _three = splits(_m)
    E3[_m] = max([term2(*s) for s in _two] + [term3(*s) for s in _three])

# exact values beta(1..8) (third text, section 4): upper bounds for the bad share of r elements
BBx = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128)}
def lam(sizes, R):
    """lambda(G, R) of Proposition 5 of the third text, for a full group with at least one subclass of one element"""
    k = sum(1 for r in sizes if r == 1); assert k >= 1
    phi = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: phi *= BBx[r + 1]
    return phi * (Fr(1) if R == 0 else Fr(0) if R == 1 else Fr(1, 2))


def partitions_into(total, parts, largest=None):
    """partitions of total into exactly `parts` positive parts, non-increasing"""
    if largest is None: largest = total
    if parts == 0:
        if total == 0: yield ()
        return
    for r in range(min(largest, total - parts + 1), 0, -1):
        for rest in partitions_into(total - r, parts - 1, r): yield (r,) + rest
