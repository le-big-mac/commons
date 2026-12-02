# Exact counter of bad signings, written from the definition (role J18).
# A signing eps of a multiset B of Z_n is bad at d (d | n) if sum_b eps_b zeta^b = 0 at the
# primitive d-th roots zeta, that is if the integer polynomial sum_b eps_b x^(b mod d) is
# divisible by the d-th cyclotomic polynomial Phi_d.  Integers only: Phi_d by exact division,
# x^r mod Phi_d by exact reduction, the test "eps . M_d = 0" in int64 (entries asserted small).
# No matrix of the size of the modulus: per divisor a table 18 x (at most 18) after an exact
# choice of independent columns (Fractions).
import sys, json
from fractions import Fraction
from math import comb
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(num, den):
    # num, den: lists of ints, lowest degree first; den monic; exact division asserted
    num = num[:]
    dn = len(den) - 1
    q = [0] * (len(num) - dn)
    for i in range(len(num) - 1, dn - 1, -1):
        c = num[i]
        if c:
            q[i - dn] = c
            for j in range(dn + 1):
                num[i - dn + j] -= c * den[j]
    assert all(v == 0 for v in num), "division not exact"
    return q

_phi = {}
def cyclotomic(d):
    if d in _phi:
        return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]          # x^d - 1
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclotomic(e))
    _phi[d] = num
    return num

def xpow_mod(d, residues):
    # returns dict r -> x^r mod Phi_d as a tuple of ints (length deg Phi_d)
    phi = np.array(cyclotomic(d), dtype=object)
    deg = len(phi) - 1
    out = {}
    v = np.zeros(deg, dtype=object); 
    if deg == 0:
        raise ValueError
    v[0] = 1
    want = set(residues)
    r = 0
    top = max(want)
    while True:
        if r in want:
            out[r] = tuple(int(t) for t in v)
        if r == top:
            break
        lead = v[deg - 1]
        w = np.zeros(deg, dtype=object)
        w[1:] = v[:-1]
        if lead:
            w -= lead * phi[:deg]
        v = w
        r += 1
    return out

def independent_columns(rows):
    # rows: list of m tuples (length k).  Returns a list of column indices whose columns span
    # the column space over Q (exact, Fractions).
    m = len(rows); k = len(rows[0])
    seen = set(); basis = []; cols = []
    for c in range(k):
        col = tuple(rows[i][c] for i in range(m))
        if not any(col) or col in seen:
            continue
        seen.add(col)
        v = [Fraction(t) for t in col]
        for piv, bv in basis:
            if v[piv]:
                f = v[piv] / bv[piv]
                v = [a - f * b for a, b in zip(v, bv)]
        nz = [i for i in range(m) if v[i]]
        if nz:
            basis.append((nz[0], v))
            cols.append(c)
    return cols

def all_signings(m):
    idx = np.arange(1 << m, dtype=np.int64)
    eps = np.empty((1 << m, m), dtype=np.int64)
    for j in range(m):
        eps[:, j] = 1 - 2 * ((idx >> j) & 1)
    return eps

def first_split(B, n):
    # from the definition: sizes of the classes modulo 3^j for the least j (3^j | n) at which
    # B meets more than one class; (len(B)) if no power of 3 dividing n parts B
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None

def count(B, n, eps=None):
    m = len(B)
    assert n % 2 == 1 and all(0 <= b < n for b in B)
    if eps is None:
        eps = all_signings(m)
    bad = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in divisors(n):
        res = [b % d for b in B]
        tab = xpow_mod(d, res) if d > 1 else {0: (1,)}
        rows = [tab[r] for r in res]
        assert max(abs(t) for row in rows for t in row) < 2 ** 30
        cols = independent_columns(rows)
        M = np.array([[row[c] for c in cols] for row in rows], dtype=np.int64)   # m x rank
        bd = ~np.any(eps @ M, axis=1)
        per[d] = int(bd.sum())
        bad |= bd
    s0 = (eps.sum(axis=1) == 0)
    assert per[1] == int(s0.sum()) == (comb(m, m // 2) if m % 2 == 0 else 0)
    return int(bad.sum()), int(s0.sum()), int((bad & ~s0).sum()), per

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    eps = None
    table = []
    for item in data:
        B = item["B"]; n = item["n"]
        if eps is None or eps.shape[1] != len(B):
            eps = all_signings(len(B))
        tot, s0, out, per = count(B, n, eps)
        fs, j = first_split(B, n)
        print("NAME", item["name"])
        print("  n =", n, " m =", len(B), " signings =", 1 << len(B))
        print("  first split (from the definition):", fs, " split level:", j)
        print("  bad signings:", tot, " of sum 0:", s0, " outside sum 0:", out)
        print("  bad at d, for each divisor d of n with a bad signing:", {d: c for d, c in per.items() if c})
        if "expect" in item:
            ok = (tot == item["expect"])
            print("  the text's count:", item["expect"], " AGREES" if ok else " DIFFERS")
            assert ok
        nm = item["name"].replace(" (list on Z_n has COUNT)", "").replace(" (on Z_n list: bad COUNT)", "").replace(" (Z_n list: COUNT bad signings)", "")
        nm = "; ".join(dict.fromkeys(nm.split("; ")))
        table.append("| %s | Z_%d | %s | %d | %d | %s | %s |" % (nm,
                     n, str(fs).replace(" ", ""), tot, out, item.get("expect", "—"), B))
        if "split" in item:
            assert tuple(item["split"]) == fs, (item["split"], fs)
            print("  the text's first split:", tuple(item["split"]), " AGREES")
    print("| where the list stands with its count | modulus | first split, from the definition | bad signings, my count | outside sum 0 | the count in the file | the multiset |")
    print("|---|---|---|---|---|---|---|")
    for t in table: print(t)
    print("RESULT count18: all", len(data), "multisets counted; no assertion failed")
