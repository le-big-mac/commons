# Copy B of the referee: an exact counter of my own (from the definition: the signed sum vanishes at the primitive
# d-th roots exactly if the polynomial sum eps_b x^(b mod d) is divisible by the d-th cyclotomic polynomial;
# integer arithmetic carried in float64 with small integers, exact), and two built families for O21's Lemma S21:
#   fam A: 3-split (17,3,1) on Z_105, C_17 + u = an eighteen-multiset with many signings in N', C_3 congruent to u mod 35
#   fam B: 3-split (15,3,3) on Z_105, C_15 + C_3 and C_15 + C_3' eighteen-multisets with many signings in N'
# ASSERTS for every multiset: |II| <= the column II of O21's row, |N| <= 62838, count <= the row, Bad = N u II (9 does not divide 105).
import sys, random
import numpy as np
from math import comb

def polydiv_exact(num, den):
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = num[i + len(den) - 1] // den[-1]
        for j, dj in enumerate(den):
            num[i + j] -= q[i] * dj
    assert all(v == 0 for v in num)
    return q
_cyc = {}
def cyclo(d):
    if d not in _cyc:
        p = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0:
                p = polydiv_exact(p, cyclo(e))
        _cyc[d] = p
    return _cyc[d]
def red_matrix(d):
    """rows j = 0..d-1: the coefficients of x^j modulo the d-th cyclotomic polynomial"""
    phi = cyclo(d); k = len(phi) - 1
    rows = []; cur = [1] + [0] * (k - 1) if k > 0 else []
    for j in range(d):
        rows.append(list(cur))
        # multiply by x and reduce
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for t in range(k):
                cur[t] -= top * phi[t]
    return np.array(rows, dtype=np.float64)
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
def bad_sets(B, n):
    """dict d -> boolean array over the signings with first sign +1 (index bits = signs of the other elements)"""
    m = len(B); half = 1 << (m - 1)
    out = {}
    mats = {}
    for d in divisors(n):
        if d == 1:
            mats[d] = np.ones((m, 1))
        else:
            R = red_matrix(d)
            mats[d] = np.array([R[b % d] for b in B])
        out[d] = np.zeros(half, dtype=bool)
    CH = 1 << 16
    ar = np.arange(m - 1)
    for start in range(0, half, CH):
        idx = np.arange(start, min(half, start + CH), dtype=np.int64)
        S = np.empty((len(idx), m), dtype=np.float64)
        S[:, 0] = 1.0
        S[:, 1:] = 1.0 - 2.0 * ((idx[:, None] >> ar) & 1)
        for d, A in mats.items():
            out[d][start:start + len(idx)] = ~np.any(S @ A, axis=1)
    return out
def analyse(B, n, j0=1):
    bs = bad_sets(B, n)
    half = len(next(iter(bs.values())))
    N = np.zeros(half, bool); II = np.zeros(half, bool); III = np.zeros(half, bool)
    for d, s in bs.items():
        v = 0; dd = d
        while dd % 3 == 0:
            dd //= 3; v += 1
        if v == 0: N |= s
        elif v == j0: II |= s
        elif v > j0: III |= s
        else: raise SystemExit("level below the split level")
    return dict(N=2 * int(N.sum()), II=2 * int(II.sum()), III=2 * int(III.sum()), IIoutN=2 * int((II & ~N).sum()),
                bad=2 * int((N | II | III).sum()), F0=2 * int(bs[1].sum()),
                Nprime=2 * int((N & ~bs[1]).sum()))
def crt(r3, r35):
    for x in range(105):
        if x % 3 == r3 and x % 35 == r35:
            return x
def eighteen(rng):
    """an eighteen-multiset on Z_35: nine pairs, (4,4,4,4,2) modulo 5 and (4,4,2,2,2,2,2) modulo 7, matched at random"""
    r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4]; r7 = [0, 0, 1, 1, 2, 3, 4, 5, 6]
    rng.shuffle(r5); rng.shuffle(r7)
    pairs = []
    for a, c in zip(r5, r7):
        x = [t for t in range(35) if t % 5 == a and t % 7 == c][0]
        pairs += [x, x]
    return pairs
if __name__ == "__main__":
    seed = int(sys.argv[1]); cnt = int(sys.argv[2])
    rng = random.Random(seed)
    # the counter against a second way for small cases: complex evaluation with a tolerance
    for trial in range(3):
        n = rng.choice([15, 21, 35, 45, 105]); m = rng.choice([6, 8, 9])
        B = [rng.randrange(n) for _ in range(m)]
        bs = bad_sets(B, n)
        for d in divisors(n):
            z = np.exp(2j * np.pi / d)
            w = np.array([z ** (b % d) for b in B])
            c2 = 0
            for idx in range(1 << (m - 1)):
                s = sum(w[k] * (1 if (k == 0 or not (idx >> (k - 1)) & 1) else -1) for k in range(m))
                c2 += abs(s) < 1e-9
            assert c2 == int(bs[d].sum()), (B, n, d)
    print("counter against direct complex evaluation on 3 small multisets, every divisor: equal")
    best = {}
    stats = {"A": 0, "B": 0, "B2": 0}
    for it in range(cnt):
        A18 = eighteen(rng)
        an18 = analyse(A18, 35, j0=99) if False else None
        # N' of the eighteen on Z_35 (all divisors prime to 3)
        bs = bad_sets(A18, 35)
        Nall = np.zeros(1 << 17, bool)
        for d, s in bs.items(): Nall |= s
        np18 = 2 * int((Nall & ~bs[1]).sum()); n18 = 2 * int(Nall.sum())
        assert np18 <= 544 and n18 <= 48620 + 544, (A18, np18)
        fam = ["A", "B", "B2"][it % 3]
        if fam == "A":
            u = rng.choice(A18); rest = list(A18); rest.remove(u)
            B = [crt(0, x) for x in rest] + [crt(2, u)] + [crt(1, u)] * 3
            split = (17, 3, 1); colII = 147492; rowmax = 210330
        elif fam == "B":
            T = rng.sample(range(18), 3); Tv = [A18[i] for i in T]; rest = [A18[i] for i in range(18) if i not in T]
            B = [crt(0, x) for x in rest] + [crt(1, x) for x in Tv] + [crt(2, x) for x in Tv]
            split = (15, 3, 3); colII = 134544; rowmax = 215998
        else:
            a = rng.choice(A18); rest = list(A18)
            for _ in range(1): rest.remove(a)
            rest2 = rest[:]  # seventeen; drop two more at random to get fifteen
            rng.shuffle(rest2); C15 = rest2[:15]
            B = [crt(0, x) for x in C15] + [crt(1, a)] * 3 + [crt(2, a)] * 3
            split = (15, 3, 3); colII = 134544; rowmax = 215998
        sizes = tuple(sorted((sum(1 for b in B if b % 3 == r) for r in range(3)), reverse=True))
        assert sizes == split, sizes
        r = analyse(B, 105)
        assert r["F0"] == 0 and r["III"] == 0
        assert r["bad"] <= rowmax, (B, r)
        assert r["II"] <= colII, (B, r)
        assert r["N"] <= 62838, (B, r)
        stats[fam] += 1
        key = fam
        if key not in best or r["II"] > best[key][0]["II"]:
            best[key] = (r, np18, B)
        print("family", fam, split, "N' of the eighteen:", np18, " II:", r["II"], "(column", colII, ") N:", r["N"], " bad:", r["bad"], "(row", rowmax, ")", flush=True)
    print("multisets counted by family:", stats, " no assertion failed")
    for k, (r, np18, B) in best.items():
        print("largest II in family", k, ":", r, "N' of its eighteen:", np18, "multiset on Z_105:", sorted(B))
