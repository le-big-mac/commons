# Tests of author sb by exact counts: every signing, every divisor prime to 3.
# usage: sbtest.py SEED REPS MAXM
# A signing is bad at d if |S(zeta_d)| < 1e-8 (floating point; the same sets with 1e-5 are asserted to be equal).
import sys
import random
from fractions import Fraction
from math import comb
import numpy as np
from sblib import c, prime_factors, divisors, ceil_div, pat_G, pat_P, omega, three_bounds
from sbfive import fill_tables, fill_two, F2TAB, F5, GHAT, new_k

SEED, REPS, MAXM = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rnd = random.Random(SEED)
fill_tables(max(MAXM, 22))
fill_two(max(MAXM, 22))


def bad_sets(B, n, ds):
    m = len(B)
    out = {}
    for d in ds:
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        vals = np.zeros(1, dtype=np.complex128)
        for t in range(m):
            vals = np.concatenate((vals + z[t], vals - z[t]))
        a = np.abs(vals)
        bad = a < 1e-8
        assert np.array_equal(bad, a < 1e-5), "tolerance matters"
        out[d] = bad
    return out


def structure(B, n, d):
    """cells, fully live, pattern, k, N, h of the divisor d > 1 for the multiset B on Z_n (definitions of quarter/two, root/one)."""
    pf = prime_factors(d)
    g = 1
    for p in pf:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        cells.setdefault(b % d0, []).append(b)
    full = {}
    for p in pf:
        full[p] = any(len({(((b % d) - cc) // d0) % p for b in cell}) == p for cc, cell in cells.items())
    fully = all(full.values())
    cls = {}
    for b in B:
        cls[b % d] = cls.get(b % d, 0) + 1
    N, h = len(cls), max(cls.values())
    pat = None
    if fully:
        pr = []
        for p, e in pf.items():
            live = []
            vmax = prime_factors(n)[p]
            for i in range(1, vmax + 1):
                groups = {}
                for b in B:
                    groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
                if any(len(sv) == p for sv in groups.values()):
                    live.append(i)
            assert e in live, "a fully live d has a live level"
            pr.append((p, live.index(e) + 1))
        pat = tuple(sorted(pr))
    return fully, pat, len(cells), N, h


stats = {}          # pattern name -> [cases, cases with a signing, largest ratio to weight bound, largest ratio to least bound]
tot = {"multisets": 0, "with N'": 0, "largest N'/sum": Fraction(0), "largest N'/taustar-free sum": Fraction(0),
       "not fully live with a signing": 0, "double counted": 0}
five = {"k1 cases": 0, "k1 with signing": 0, "k1 largest ratio to F5": Fraction(0), "k>=2 cases": 0, "k>=2 with signing": 0,
        "k>=2 largest ratio to Lemma 4 (b)": Fraction(0), "k=2 cases": 0, "k=2 largest ratio to Lemma 4 (c)": Fraction(0)}
by_m = {}
which = {"weight (Lemma 2)": 0, "classes (Lemma 3 (c))": 0, "merged (Lemma 3 (d))": 0}
r3 = {"largest count/(Lemma 3 (c))": Fraction(0), "largest count/(Lemma 3 (d))": Fraction(0)}


def pname(pat):
    return "*".join("%d^%d" % (p, j) if j > 1 else "%d" % p for p, j in pat)


def check(B, n, label):
    m = len(B)
    assert m % 2 == 0
    L = n
    while L % 3 == 0:
        L //= 3
    ds = divisors(L)
    bad = bad_sets(B, n, ds)
    sum0 = bad[1]
    anybad = np.zeros(2 ** m, dtype=bool)
    for d in ds:
        if d > 1:
            anybad |= bad[d]
    Nprime = int(np.count_nonzero(anybad & ~sum0))
    tot["multisets"] += 1
    total_bound = Fraction(0)
    sumA = 0
    seen_patterns = set()
    for d in ds:
        if d == 1:
            continue
        lower = np.zeros(2 ** m, dtype=bool)
        for e in ds:
            if e < d and d % e == 0:
                lower |= bad[e]
        A = int(np.count_nonzero(bad[d] & ~lower))                  # bad at d and at no proper divisor of d
        lowp = np.zeros(2 ** m, dtype=bool)
        for p in prime_factors(d):
            lowp |= bad[d // p]
        Aw = int(np.count_nonzero(bad[d] & ~lowp))                  # bad at d and at no d/p: the count that N_d bounds
        fully, pat, k, N, h = structure(B, n, d)
        if not fully:
            assert A == 0 and Aw == 0, ("a signing new at a divisor that is not fully live", B, n, d)
            continue
        sumA += A
        assert pat not in seen_patterns, ("two fully live divisors with one pattern", B, n, d)      # (T6)
        seen_patterns.add(pat)
        assert k >= pat_G(pat) and N >= k - 1 + pat_P(pat) and h >= ceil_div(m, N)
        b1, b2, b3 = three_bounds(m, pat, k, N, h=h)
        least = min(b1, b2, b3)
        # the bounds with h replaced by ceil(m/N), as the table uses them
        t1, t2, t3 = three_bounds(m, pat, k, N)
        assert b1 <= t1 and b2 <= t2 and b3 == t3
        for bb in (b1, b2, b3):
            assert Aw <= bb * 2 ** m, ("bound exceeded", B, n, d, Aw, float(bb * 2 ** m))
        nm = pname(pat)
        st = stats.setdefault(nm, [0, 0, Fraction(0), Fraction(0)])
        st[0] += 1
        if Aw > 0:
            st[1] += 1
            st[2] = max(st[2], Fraction(Aw, 2 ** m) / b1)
            st[3] = max(st[3], Fraction(Aw, 2 ** m) / least)
            which["weight (Lemma 2)" if least == b1 else ("classes (Lemma 3 (c))" if least == b2 else "merged (Lemma 3 (d))")] += 1
            r3["largest count/(Lemma 3 (c))"] = max(r3["largest count/(Lemma 3 (c))"], Fraction(Aw, 2 ** m) / b2)
            r3["largest count/(Lemma 3 (d))"] = max(r3["largest count/(Lemma 3 (d))"], Fraction(Aw, 2 ** m) / b3)
        if pat == ((5, 1),):
            if k == 1:
                assert N == 5
                f5 = F5(m)[0]
                assert Aw <= f5
                five["k1 cases"] += 1
                if Aw > 0:
                    five["k1 with signing"] += 1
                    five["k1 largest ratio to F5"] = max(five["k1 largest ratio to F5"], Fraction(Aw, f5))
                least = min(least, Fraction(f5, 2 ** m))
            else:
                nk = new_k(m, k)[0]
                if k == 2:
                    assert Aw <= F2TAB[m][0] * 2 ** m, ("Lemma 4 (c) exceeded", B, n, d, Aw)
                    five["k=2 cases"] += 1
                    if Aw > 0:
                        five["k=2 largest ratio to Lemma 4 (c)"] = max(five["k=2 largest ratio to Lemma 4 (c)"], Fraction(Aw, 2 ** m) / F2TAB[m][0])
                    nk = min(nk, F2TAB[m][0])
                assert Aw <= nk * 2 ** m, ("Lemma 4 (b) exceeded", B, n, d, Aw)
                five["k>=2 cases"] += 1
                if Aw > 0:
                    five["k>=2 with signing"] += 1
                    five["k>=2 largest ratio to Lemma 4 (b)"] = max(five["k>=2 largest ratio to Lemma 4 (b)"], Fraction(Aw, 2 ** m) / nk)
                least = min(least, nk)
        total_bound += least
    assert Nprime <= sumA, "Lemma 1: N' is covered by the fully live divisors"
    if sumA > Nprime:
        tot["double counted"] += 1
    assert Nprime <= total_bound * 2 ** m
    bm = by_m.setdefault(m, [0, 0, 0, Fraction(0)])
    bm[0] += 1
    if Nprime > 0:
        tot["with N'"] += 1
        bm[1] += 1
        bm[2] = max(bm[2], Nprime)
        r = Fraction(Nprime, 2 ** m) / total_bound
        bm[3] = max(bm[3], r)
        tot["largest N'/sum"] = max(tot["largest N'/sum"], r)
    fam = fams.setdefault(label, [0, 0])
    fam[0] += 1
    fam[1] += Nprime > 0


fams = {}


def even_list(total, parts):
    """a random list of `parts` even sizes >= 2 adding up to total"""
    xs = [2] * parts
    for _ in range((total - 2 * parts) // 2):
        xs[rnd.randrange(parts)] += 2
    return xs


def lift(res, q, n):
    """a random element of Z_n congruent to res modulo q"""
    return (res + q * rnd.randrange(n // q)) % n


def gen():
    for rep in range(REPS):
        for m in range(10, MAXM + 1, 2):
            # lists modulo 5, clean and with lifts
            for n in (5, 25, 35, 55, 175, 385, 15):
                xs = even_list(m, 5)
                spread = rnd.random() < 0.5
                B = []
                for y, x in enumerate(xs):
                    e0 = y * (n // 5) % n if not spread else None
                    for _ in range(x):
                        B.append(e0 if e0 is not None else lift(y, 5, n))
                yield B, n, "lists modulo 5"
            # lists modulo 7 (m >= 14)
            if m >= 14:
                for n in (7, 35, 49, 77):
                    xs = even_list(m, 7)
                    B = []
                    for y, x in enumerate(xs):
                        for _ in range(x):
                            B.append(y * (n // 7) % n if rnd.random() < 0.6 else lift(y, 7, n))
                    yield B, n, "lists modulo 7 (a prime of [m/2, m] when m = 14)"
            # a heavy class beside singles or pairs for 5 and for 7
            for n, q in ((35, 7), (175, 7), (385, 7), (105, 7), (55, 11), (385, 11), (65, 13)):
                mult5 = rnd.choice((1, 2))
                multq = rnd.choice((0, 1, 1, 2))
                rest = [y * (n // 5) % n for y in range(1, 5) for _ in range(mult5)]
                rest += [y * (n // q) % n for y in range(1, q) for _ in range(multq)]
                h = m - len(rest)
                if h < 1:
                    continue
                x0 = rnd.randrange(n)
                heavy = [x0 if rnd.random() < 0.5 else lift(x0 % (5 * q), 5 * q, n) for _ in range(h)]
                B = heavy + [(x0 + b) % n for b in rest]
                yield B, n, "a heavy class beside singles or pairs for 5 and for 7, 11 or 13"
            # two live levels of 5: cells modulo 5 on Z_25, Z_125, Z_175, Z_75
            for n in (25, 125, 175, 75):
                u = n // 25
                B = []
                kind = rnd.randrange(5)
                if kind == 0:       # zero cell with singles, one full cell of singles, pairs elsewhere (P2's example and its like)
                    B += [5 * y * u % n for y in range(1, 5)] + [(1 + 5 * y) * u % n for y in range(5)]
                    left = m - 9
                    cellsleft = [2, 3, 4]
                    while left >= 3:
                        cc = rnd.choice(cellsleft)
                        B += [(cc + 5 * rnd.randrange(5)) * u % n] * 2
                        left -= 2
                    B += [0] * left
                elif kind == 1:     # two full cells of singles and a heavy class
                    B += [5 * y * u % n for y in range(1, 5)] + [(1 + 5 * y) * u % n for y in range(5)]
                    B += [0] * (m - 9)
                elif kind == 2:     # a full zero cell of pairs and a second cell of pairs at some places
                    B += [5 * y * u % n for y in range(1, 5) for _ in range(2)]
                    left = m - 8
                    while left >= 4:
                        B += [(rnd.choice((1, 2)) + 5 * rnd.randrange(5)) * u % n] * 2
                        left -= 2
                    B += [0] * left
                elif kind == 3:     # five cells: a full zero cell of pairs, four cells of one pair each (pattern 25 when m >= 18)
                    B += [5 * y * u % n for y in range(1, 5) for _ in range(2)]
                    for cc in range(1, 5):
                        B += [cc * u % n] * 2
                    B += [0] * (m - 16)
                    kind = 4 if m < 17 else 3
                if kind == 4 or (kind == 0 and rnd.random() < 0.3):
                    # zero cell of singles, a full cell of singles, a pair in each of the three other cells (P2's example with a heavy class)
                    B = [5 * y * u % n for y in range(1, 5)] + [(1 + 5 * y) * u % n for y in range(5)]
                    for cc in (2, 3, 4):
                        B += [(cc + 5 * rnd.randrange(5)) * u % n] * 2
                    B += [0] * (m - 15)
                if len(B) == m:
                    yield B, n, "two live levels of 5 or several cells at the first"
            # unions of cosets of subgroups of prime order, a heavy class, random other elements
            for n in (35, 55, 175, 385, 25, 49, 65):
                B = []
                ps = list(prime_factors(n))
                h = rnd.choice((0, 0, m // 3, m // 2))
                x0 = rnd.randrange(n)
                B += [x0] * h
                while len(B) < m:
                    p = rnd.choice(ps)
                    if m - len(B) >= p and rnd.random() < 0.8:
                        a = rnd.randrange(n) if rnd.random() < 0.5 else x0
                        mult = 2 if (m - len(B) >= 2 * p and rnd.random() < 0.4) else 1
                        B += [(a + y * (n // p)) % n for y in range(p) for _ in range(mult)]
                    else:
                        B.append(rnd.randrange(n))
                yield B[:m], n, "cosets of prime order, heavy class or none, random others"
            # random doubled multisets and random multisets
            for n in (35, 55, 175):
                half = [rnd.randrange(n) for _ in range(m // 2)]
                yield half + half, n, "random doubled multisets"
                yield [rnd.randrange(n) for _ in range(m)], n, "random multisets"


for B, n, label in gen():
    check(B, n, label)
if MAXM >= 18:
    # a prime of [m/2, m] with a signing: eleven pairs, m = 22, on Z_11 and lifted to Z_55 (one multiset each)
    check([y for y in range(11) for _ in range(2)], 11, "eleven pairs modulo 11, m = 22")
    check([lift(y, 11, 55) for y in range(11) for _ in range(2)], 55, "eleven pairs modulo 11, m = 22")

print("seed %d, reps %d, sizes 10..%d" % (SEED, REPS, MAXM))
print("multisets: %d, with N' not empty: %d" % (tot["multisets"], tot["with N'"]))
print("multisets in which a signing is counted at two minimal divisors: %d" % tot["double counted"])
print("largest |N'| / (sum over the fully live d of the least bound): %.4f" % float(tot["largest N'/sum"]))
print("by family (multisets, with N' not empty):")
for k_, v in sorted(fams.items()):
    print("   %-70s %6d %6d" % (k_, v[0], v[1]))
print("by size m (multisets, with N', largest |N'|, largest |N'|/sum of bounds):")
for m_, v in sorted(by_m.items()):
    print("   %3d %6d %6d %8d %.4f" % (m_, v[0], v[1], v[2], float(v[3])))
print("by pattern (fully live d met, with a signing new at d, largest count/(c_h 2^m weight), largest count/(least of the three bounds)):")
for k_, v in sorted(stats.items(), key=lambda kv: -kv[1][0]):
    print("   %-12s %6d %6d   %.4f   %.4f" % (k_, v[0], v[1], float(v[2]), float(v[3])))
print("pattern 5:", {k_: (float(v) if isinstance(v, Fraction) else v) for k_, v in five.items()})
print("which of the three bounds is the least, at the pairs with a signing (ties to the first):", which)
print({k_: round(float(v), 4) for k_, v in r3.items()})
