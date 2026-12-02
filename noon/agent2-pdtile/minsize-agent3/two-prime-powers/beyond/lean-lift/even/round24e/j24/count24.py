# count24.py -- an exact counter of bad signings, written from the definition.
#
# A signing eps of a multiset B of Z_n (n odd) is bad if sum_b eps_b * zeta^b = 0 for some
# n-th root of unity zeta, that is: for some divisor d of n the sum vanishes at the primitive
# d-th roots (d = 1: the signs add up to 0).
#
# Criterion used, integers only.  Let d = q_1 * ... * q_k with q_i = p_i^(a_i).  The ring
# Z[x_1..x_k] / (Phi_(q_i)(x_i), i = 1..k) is free of rank phi(d) on the monomials
# x_1^(t_1) ... x_k^(t_k), 0 <= t_i < phi(q_i), and x_i -> zeta_(q_i) maps it ONTO Z[zeta_d]
# (the product of the zeta_(q_i) is a primitive d-th root), which is free of the same rank:
# so the map is one-to-one, and sum_b eps_b zeta^b = 0 exactly if the coefficient vector of
# sum_b eps_b * prod_i x_i^(b mod q_i), reduced by
#     x^((p-1) p^(a-1) + s) = - sum_(u=0..p-2) x^(u p^(a-1) + s)      (0 <= s < p^(a-1)),
# is the zero vector.  Each element gives a sparse vector with entries +1/-1; no matrix of
# the size of the modulus is built.
#
# The 2^m signings are met in two halves: for every divisor d the half sums are formed
# (integers), and a pair (left, right) is bad at d exactly if left + right = 0 as vectors
# (rows compared as byte strings: exact).  A byte array of 2^m marks the bad signings.
#
# usage:  count24.py record            the multiset cut from the common brief of round24b
#         count24.py l996              a known count of T24's final text (Remark L996')
#         count24.py selftest          against an independent criterion (long division by Phi_d)
import re
import sys
import random
from collections import Counter, defaultdict
from itertools import product

import numpy as np

EVEN = "/home/agent3/lean/lift-check/even/"


def factor(n):
    f, p = [], 3
    assert n % 2 == 1 and n >= 1
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            f.append((p, a))
        p += 2
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def one_factor(r, p, a):
    """x^r in Z[x]/Phi_(p^a), r in [0, p^a): a list of (exponent, coefficient)."""
    top = (p - 1) * p ** (a - 1)
    if r < top:
        return [(r, 1)]
    s = r - top
    return [(u * p ** (a - 1) + s, -1) for u in range(p - 1)]


def element_vector(b, fd):
    """the reduced coefficient vector of the element b at the divisor with factorisation fd."""
    parts = [one_factor(b % (p ** a), p, a) for p, a in fd]
    vec = {}
    for combo in product(*parts):
        key = tuple(t for t, _ in combo)
        c = 1
        for _, s in combo:
            c *= s
        assert key not in vec
        vec[key] = c
    return vec


def matrix_at(B, d):
    fd = factor(d)
    vecs = [element_vector(b, fd) for b in B]
    keys = sorted(set(k for v in vecs for k in v))
    idx = {k: i for i, k in enumerate(keys)}
    M = np.zeros((len(B), len(keys)), dtype=np.int16)
    for r, v in enumerate(vecs):
        for k, c in v.items():
            M[r, idx[k]] = c
    return M


def sign_matrix(h):
    S = np.empty((1 << h, h), dtype=np.int16)
    for i in range(h):
        S[:, i] = 1 - 2 * ((np.arange(1 << h) >> i) & 1)
    return S


def count(B, n, verbose=True):
    m = len(B)
    hl = m // 2
    hr = m - hl
    SL, SR = sign_matrix(hl), sign_matrix(hr)
    bad = np.zeros(1 << m, dtype=np.uint8)   # index = left * 2^hr + right
    per_d = {}
    for d in divisors(n):
        M = matrix_at(B, d)
        L = SL @ M[:hl]
        R = -(SR @ M[hl:])
        left = defaultdict(list)
        for i in range(L.shape[0]):
            left[L[i].tobytes()].append(i)
        right = defaultdict(list)
        for j in range(R.shape[0]):
            key = R[j].tobytes()
            if key in left:
                right[key].append(j)
        cnt = 0
        for key, js in right.items():
            li = np.array(left[key], dtype=np.int64) << hr
            rj = np.array(js, dtype=np.int64)
            pos = np.add.outer(li, rj).ravel()
            bad[pos] = 1
            cnt += pos.size
        per_d[d] = cnt
        if verbose:
            print(f"  d = {d}: columns {M.shape[1]}, signings bad at d: {cnt}", flush=True)
    total = int(bad.sum())
    return total, per_d


def first_split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        c = Counter(b % (3 ** j) for b in B)
        if len(c) > 1:
            return tuple(sorted(c.values(), reverse=True)), j
        j += 1
    return (len(B),), None


# ---------- an independent criterion for the self-test: long division by Phi_d ----------
def poly_divmod_monic(num, den):
    num = num[:]
    q = [0] * max(1, len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]
        if c:
            q[i] = c
            for k, dk in enumerate(den):
                num[i + k] -= c * dk
    return q, num[: len(den) - 1]


_PHI = {}


def cyclotomic(d):
    if d in _PHI:
        return _PHI[d]
    num = [-1] + [0] * (d - 1) + [1]          # x^d - 1, low degree first
    for e in divisors(d):
        if e < d:
            num, rem = poly_divmod_monic(num, cyclotomic(e))
            assert not any(rem)
    _PHI[d] = num
    return num


def bad_by_division(B, n, eps):
    for d in divisors(n):
        co = [0] * d
        for b, e in zip(B, eps):
            co[b % d] += e
        phi = cyclotomic(d)
        if len(co) < len(phi):
            rem = co
        else:
            _, rem = poly_divmod_monic(co, phi)
        if not any(rem):
            return True
    return False


def selftest():
    rng = random.Random(20261202)
    cases = 0
    all_bad = outside = 0
    plan = [(n, 5, (6, 7, 8, 9, 10)) for n in (1, 3, 9, 15, 21, 27, 45, 63, 75, 105)]
    plan += [(n, 3, (6, 7, 8)) for n in (135, 225, 315)] + [(1155, 2, (6,))]
    for n, reps, sizes in plan:
        for _ in range(reps):
            m = rng.choice(sizes)
            B = [rng.randrange(n) for _ in range(m)]
            if rng.random() < 0.6:                # some structure: repeated elements
                B = [rng.choice(B[: max(2, m // 2)]) for _ in range(m)]
            total, per_d = count(B, n, verbose=False)
            all_bad += total
            outside += total - per_d[1]
            hl = m // 2
            hr = m - hl
            brute = 0
            for idx in range(1 << m):
                left, right = idx >> hr, idx & ((1 << hr) - 1)
                eps = [1 - 2 * ((left >> i) & 1) for i in range(hl)] + [1 - 2 * ((right >> i) & 1) for i in range(hr)]
                brute += bad_by_division(B, n, eps)
            assert total == brute, (n, B, total, brute)
            cases += 1
    print(f"selftest: {cases} multisets ({len(plan)} moduli from 1 to 1155, 6 to 10 elements): the counter and long division by Phi_d agree on every one; bad signings met: {all_bad}, of them outside sum 0: {outside}")


def flat(path):
    return re.sub(r"\s+", " ", open(path, encoding="utf-8").read())


def main():
    mode = sys.argv[1]
    if mode == "selftest":
        selftest()
        return
    if mode in ("record", "record42525"):
        src = EVEN + "round24b/brief-twenty-four-b-COMMON.md"
        t = flat(src)
        hits = re.findall(r"(\d+) bad signings of (\d+) on Z_(\d+) = Z_\(3\^5·5\^2·7·11\), that is (\d+) outside \"sum 0\", for the multiset \[([0-9, ]+)\]", t)
        assert len(hits) == 1, len(hits)
        said_total, said_all, n, said_out, lst = hits[0]
        n = int(n)
        B = [int(x) for x in lst.split(",")]
        print(f"source: {src}")
        print(f"said there: {said_total} bad signings of {said_all} on Z_{n}, {said_out} outside sum 0")
        if mode == "record42525":
            assert n % 11 == 0
            n = n // 11                       # 3^5 * 5^2 * 7
            B = [b % n for b in B]
            print(f"the record reduced modulo {n} (the modulus without its 11)")
    elif mode == "l996":
        src = EVEN + "round24e/t24/result.final.md"
        t = flat(src)
        hits = re.findall(r"on Z_(\d+) the multiset \[([0-9, ]+), nine times (\d+), nine times (\d+)\] has them", t)
        assert len(hits) == 1, len(hits)
        n, lst, x, y = hits[0]
        n = int(n)
        B = [int(v) for v in lst.split(",")] + [int(x)] * 9 + [int(y)] * 9
        said = re.findall(r"can have \*\*(\d+)\*\* signings in II, all of them in II_=", t)
        assert len(said) == 1
        print(f"source: {src} (Remark L996'): said there: {said[0]} signings in II and no other bad signing outside sum 0")
    else:
        raise SystemExit("mode?")
    assert n % 2 == 1 and len(B) == 24 and all(0 <= b < n for b in B)
    print(f"modulus {n} = {factor(n)}; {len(divisors(n))} divisors; multiset {sorted(B)}")
    print(f"first split by the definition: {first_split(B, n)[0]} at the level {first_split(B, n)[1]} of 3")
    total, per_d = count(B, n)
    print(f"RESULT {mode}: bad signings {total} of {1 << len(B)}; with sum 0 (bad at d = 1): {per_d[1]}; outside sum 0: {total - per_d[1]}")


if __name__ == "__main__":
    main()
