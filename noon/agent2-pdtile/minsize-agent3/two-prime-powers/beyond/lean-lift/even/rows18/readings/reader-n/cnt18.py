# Reader's own counter of bad signings, from the definition, in exact integer arithmetic.
#
# B: a multiset of m elements of Z_n.  A signing eps in {+1,-1}^m is bad if sum eps_b zeta^b = 0 for some
# n-th root of unity zeta.  The roots of unity of order exactly d (d a divisor of n) are the roots of the
# cyclotomic polynomial Phi_d, which is irreducible over Q; so the sum vanishes at one (and then at every)
# root of order d exactly if the polynomial sum eps_b x^(b mod d) is divisible by Phi_d, that is, exactly if
#         sum_b eps_b * (x^(b mod d) mod Phi_d) = 0   in Z^phi(d).
# The rows r_b = coefficients of x^(b mod d) mod Phi_d are integers, computed here by exact division; the
# sums are sums of at most m small integers held in int64 (the size of the entries is asserted).
#
# Index of a signing: bit k of the index is 1 exactly if element k (in the order given) has the sign -1.
import sys, time, json
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(k):
    mu, p = 1, 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0:
                return 0
            mu = -mu
        p += 1
    if k > 1:
        mu = -mu
    return mu


def cyclotomic(d):
    """Phi_d as a list of Python integers, lowest coefficient first; Phi_d = prod_{e | d} (x^e - 1)^mu(d/e)."""
    num = [1]
    den_es = []
    for e in divisors(d):
        mu = mobius(d // e)
        if mu == 1:
            # multiply by (x^e - 1)
            new = [0] * (len(num) + e)
            for i, c in enumerate(num):
                new[i + e] += c
                new[i] -= c
            num = new
        elif mu == -1:
            den_es.append(e)
    for e in den_es:
        # exact division of num by (x^e - 1): num = q * (x^e - 1), so q[i] = num[i+e] + q[i+e], from the top
        deg = len(num) - 1
        q = [0] * (deg - e + 1)
        for i in range(deg - e, -1, -1):
            q[i] = num[i + e] + (q[i + e] if i + e <= deg - e else 0)
        # check exactness
        for i in range(e):
            assert num[i] == -(q[i] if i < len(q) else 0), "division not exact"
        num = q
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    assert num[-1] == 1
    return num


def euler_phi(d):
    return sum(1 for k in range(1, d + 1) if np.gcd(k, d) == 1)


def power_rows(d, residues):
    """For each residue r in `residues` (0 <= r < d): the integer coefficients of x^r mod Phi_d."""
    phi = cyclotomic(d)
    deg = len(phi) - 1
    assert deg == euler_phi(d)
    low = np.array(phi[:deg], dtype=np.int64)  # x^deg = -low  (mod Phi_d)
    want = set(residues)
    out = {}
    cur = np.zeros(deg, dtype=np.int64)
    if deg == 0:
        raise ValueError
    cur[0] = 1
    top = max(want)
    for k in range(0, top + 1):
        if k in want:
            out[k] = cur.copy()
        # multiply by x and reduce
        lead = cur[deg - 1]
        nxt = np.empty(deg, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt[0] = 0
        if lead != 0:
            nxt -= lead * low
        cur = nxt
        assert np.abs(cur).max() < (1 << 40)
    return out


def bad_at(B, d):
    """Boolean array over all 2^m signings: bad at the roots of unity of order exactly d."""
    m = len(B)
    N = 1 << m
    res = [b % d for b in B]
    if d == 1:
        R = np.ones((m, 1), dtype=np.int64)
    else:
        rows = power_rows(d, res)
        R = np.stack([rows[r] for r in res])
    # drop columns that are zero for every element
    keep = np.nonzero(np.abs(R).sum(axis=0))[0]
    R = R[:, keep]
    if R.shape[1] == 0:
        return np.ones(N, dtype=bool)
    # first column: all 2^m sums by doubling
    s = np.zeros(1, dtype=np.int64)
    for k in range(m):
        c = R[k, 0]
        s = np.concatenate([s + c, s - c])
    alive_idx = np.nonzero(s == 0)[0]
    del s
    j, width = 1, 1
    ncol = R.shape[1]
    while j < ncol and alive_idx.size:
        cols = R[:, j:j + width]
        # sign matrix of the survivors
        bits = ((alive_idx[:, None] >> np.arange(m)[None, :]) & 1).astype(np.int64)
        E = 1 - 2 * bits
        S = E @ cols
        ok = ~np.any(S != 0, axis=1)
        alive_idx = alive_idx[ok]
        j += width
        # keep the product below about 2^26 entries
        width = max(1, min(256, (1 << 26) // max(1, alive_idx.size * 1)))
    out = np.zeros(N, dtype=bool)
    out[alive_idx] = True
    return out


def count(B, n, verbose=False):
    """Returns (number of bad signings, boolean bad array, per-divisor counts, counts by least divisor)."""
    m = len(B)
    assert all(0 <= b < n for b in B)
    bad = np.zeros(1 << m, dtype=bool)
    per = {}
    least = {}
    for d in divisors(n):
        a = bad_at(B, d)
        per[d] = int(a.sum())
        new = a & ~bad
        k = int(new.sum())
        if k:
            least[d] = k
        bad |= a
        if verbose:
            print(f"   d={d}: bad there {per[d]}, new {k}", flush=True)
    return int(bad.sum()), bad, per, least


def first_split(B, n):
    """Sizes (largest first) of the classes modulo 3^j at the first level j (3^j dividing n) at which the
    elements do not all lie in one class; (m,) if there is no such level.  Also returns j."""
    j = 1
    while n % (3 ** j) == 0:
        cls = {}
        for b in B:
            cls[b % 3 ** j] = cls.get(b % 3 ** j, 0) + 1
        if len(cls) > 1:
            return tuple(sorted(cls.values(), reverse=True)), j
        j += 1
    return (len(B),), None


def naive_count(B, n):
    """For the self-test only: floating point, every n-th root of unity, tolerance 1e-9."""
    m = len(B)
    z = np.exp(2j * np.pi * np.outer(np.arange(n), np.array(B)) / n)  # n x m
    cnt = 0
    for i in range(1 << m):
        eps = np.array([1 - 2 * ((i >> k) & 1) for k in range(m)])
        v = z @ eps
        if np.abs(v).min() < 1e-9:
            cnt += 1
    return cnt


def selftest():
    rng = np.random.default_rng(20261130)
    cases = 0
    for n in [1, 2, 3, 4, 6, 8, 9, 10, 12, 15, 18, 20, 21, 30, 36, 45, 60, 105, 210]:
        for m in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
            for rep in range(3):
                B = [int(x) for x in rng.integers(0, n, size=m)]
                if rep == 2:
                    # paired elements, more bad signings
                    h = [int(x) for x in rng.integers(0, n, size=(m + 1) // 2)]
                    B = (h + h)[:m]
                c, _, _, _ = count(B, n)
                c2 = naive_count(B, n)
                assert c == c2, (B, n, c, c2)
                cases += 1
    print(f"selftest: {cases} random multisets (2 to 10 elements, 19 moduli, odd and even): exact count = "
          f"floating count at every n-th root of unity, in every case", flush=True)


CASES = [
    ("box", 2835, [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 57604),
    ("row (14,2,2)", 2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 57594),
    ("row (10,4,4)", 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 57558),
    ("row (8,6,4)", 4725, [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 57528),
    ("not nine pairs", 2835, [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604], 57604),
    ("on Z_5670", 5670, [1150, 1150, 1368, 1368, 1868, 1868, 2037, 2266, 2266, 2570, 2570, 2734, 2734, 2786, 2786, 4872, 5244, 5244], 115208),
    ("on Z_5670 reduced mod 2835", 2835, None, 57604),
    ("on Z_11340", 11340, [81, 1869, 1869, 3188, 3188, 3736, 3736, 4592, 4592, 5608, 5608, 5751, 6320, 6320, 6400, 6400, 7617, 7617], 115208),
    ("on Z_11340 reduced mod 5670", 5670, None, 95480),
    ("on Z_11340 reduced mod 2835", 2835, None, 57604),
]


def main():
    which = sys.argv[1:]
    if which and which[0] == "selftest":
        selftest()
        return
    prev = None
    results = []
    for name, n, B, theirs in CASES:
        if B is None:
            B = sorted(b % n for b in prev)
        else:
            prev = B
        if which and name not in which:
            continue
        t0 = time.time()
        c, bad, per, least = count(B, n)
        dt = time.time() - t0
        fs = first_split(B, n) if n % 2 == 1 else None
        # symmetry check: the bad set is closed under changing every sign
        N = 1 << len(B)
        assert np.array_equal(bad, bad[::-1]), "bad set not closed under global sign change"
        results.append(dict(name=name, n=n, B=B, count=c, theirs=theirs, seconds=round(dt, 1), first_split=fs,
                            least=least, m=len(B)))
        print(f"{name}: Z_{n}: {B}\n   count {c} of {N}; section's number {theirs}; "
              f"{'AGREE' if c == theirs else 'DIFFER'}; first split {fs}; {dt:.1f} s\n"
              f"   by least divisor at which bad: {least}\n"
              f"   distinct elements {len(set(B))}, pairs of equal elements {sum(1 for x in set(B) if B.count(x) == 2)}",
              flush=True)
    json.dump(results, open("cnt18-results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
