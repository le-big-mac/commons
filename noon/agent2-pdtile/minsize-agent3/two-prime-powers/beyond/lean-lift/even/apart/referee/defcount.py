# Referee's own counter, from the definition (not from the author's code).
# A signing eps of the multiset B on Z_n is bad at d (d | n) iff f(zeta) = sum_b eps_b zeta^b = 0 at the primitive d-th roots.
# f has integer coefficients, so it vanishes at one primitive d-th root iff at all, iff
#   sum over primitive d-th roots zeta of |f(zeta)|^2 = sum_{b,b'} eps_b eps_b' c_d(b - b') = 0,
# c_d the Ramanujan sum (an integer): c_d(x) = mu(d/g) phi(d)/phi(d/g), g = gcd(d, x).  Exact (integers below 2^53 in float64).
import sys, json
from math import gcd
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
        ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


def mu(n):
    f = factor(n)
    if any(a > 1 for a in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def ram(d, x):
    g = gcd(d, x % d)  # gcd(d, 0) = d
    q = d // g
    return mu(q) * phi(d) // phi(q)


_S = {}


def half_signs(m):
    # all signings with eps_0 = +1, as a float matrix (2^(m-1), m)
    if m not in _S:
        k = np.arange(1 << (m - 1), dtype=np.int64)
        S = np.ones((1 << (m - 1), m))
        for j in range(1, m):
            S[:, j] = 1.0 - 2.0 * ((k >> (j - 1)) & 1)
        _S[m] = S
    return _S[m]


def bad_mask(B, n, want_div=False):
    m = len(B)
    S = half_signs(m)
    bad = np.zeros(S.shape[0], dtype=bool)
    per = {}
    for d in divisors(n):
        C = np.array([[ram(d, B[i] - B[j]) for j in range(m)] for i in range(m)], dtype=float)
        q = ((S @ C) * S).sum(axis=1)
        z = q == 0.0
        if want_div:
            per[d] = 2 * int(z.sum())
        bad |= z
    return bad, per


def count_bad(B, n):
    bad, _ = bad_mask(B, n)
    return 2 * int(bad.sum())


def count_float(B, n, tol=1e-7):
    # second way, numerical: evaluate f at exp(2 pi i / d) for every d | n and every signing
    m = len(B)
    S = half_signs(m)
    bad = np.zeros(S.shape[0], dtype=bool)
    for d in divisors(n):
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        v = S @ z
        bad |= np.abs(v) < tol
    return 2 * int(bad.sum())


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "part0":
        B = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
        n = 15015
        bad, per = bad_mask(B, n, want_div=True)
        print("part 0 multiset, n =", n, "m =", len(B))
        print("bad signings (exact, all divisors):", 2 * int(bad.sum()), "of", 2 ** len(B))
        print("bad at d, for the d with any:", {d: c for d, c in per.items() if c})
        print("numerical second way:", count_float(B, n))
        for p in (3, 5, 7, 11, 13):
            print(" residues mod", p, [b % p for b in B])
        # the signings bad at 105 and their totals
        S = half_signs(len(B))
        d = 105
        C = np.array([[ram(d, B[i] - B[j]) for j in range(13)] for i in range(13)], dtype=float)
        z = ((S @ C) * S).sum(axis=1) == 0.0
        for row in S[z]:
            tot = int(row.sum())
            others = []
            for dd in divisors(n):
                if dd == 105:
                    continue
                Cd = np.array([[ram(dd, B[i] - B[j]) for j in range(13)] for i in range(13)], dtype=float)
                if row @ Cd @ row == 0.0:
                    others.append(dd)
            print("  bad at 105: signs", [int(x) for x in row], "total", tot, "also bad at", others)
        # the shared pattern of the records (section 17's third text, final-check.out)
        B2 = [0, 1, 2, 3, 10014, 5010, 9015, 13020, 6300, 14595, 7875, 1155, 8085]
        print("shared pattern of the records:", count_bad(B2, n), "numerical:", count_float(B2, n))
    elif what == "rows":
        rows = json.load(open(sys.argv[2]))
        ms = [int(x) for x in sys.argv[3:]]
        for r in rows:
            if r["m"] in ms:
                B = [int(x) for x in r["single_elements"]] + [0] * int(r["zeros"])
                n = int(r["modulus"])
                assert len(B) == r["m"], (len(B), r["m"])
                c = count_bad(B, n)
                print("m", r["m"], "n", n, "definition count", c, "file says", r["bad"], "EQUAL" if str(c) == str(r["bad"]) else "DIFFERENT", flush=True)
