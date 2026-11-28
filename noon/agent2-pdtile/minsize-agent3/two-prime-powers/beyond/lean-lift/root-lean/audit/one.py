# card_badSet_sq_mul_le, by all signings: for EVERY d in Dstar e n,
#   b(d)^2 * m * 4^(M - 1) <= (M + 1) * 4^m,   M = mu(flat e d)   (M - 1 truncated).
# usage: one.py odd|even seconds seed
import sys, time, random, itertools
from fractions import Fraction
from math import comb
from core import *

par = sys.argv[1]; T = float(sys.argv[2]); seed = int(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
ODD = [3, 9, 27, 81, 5, 25, 7, 15, 45, 75, 135, 21, 63, 35, 105, 225]
EVEN = [2, 4, 8, 16, 6, 12, 18, 24, 36, 10, 20, 30, 60, 90, 14, 42, 54, 72]
NS = ODD if par == "odd" else EVEN
stat = {}
best = (Fraction(-1), None)
bestM = {}
fails = 0
pairs = 0
pairs_bad = 0
eq = 0
vac_trunc = 0


def check(kind, e, n):
    global best, fails, pairs, pairs_bad, eq, vac_trunc
    e = list(e); m = len(e)
    ds = Dstar(e, n)
    st = stat.setdefault(kind, [0, 0, 0])
    st[0] += 1
    for d in ds:
        fl = flat(e, d)
        M = mu(fl)
        if M == 0:
            vac_trunc += 1
        b = int(bad_mask(e, d).sum())
        lhs = b * b * m * 4 ** (M - 1 if M >= 1 else 0)
        rhs = (M + 1) * 4 ** m
        pairs += 1
        st[1] += 1
        if b > 0:
            pairs_bad += 1
            st[2] += 1
        if lhs > rhs:
            fails += 1
            print("FAIL", kind, e, "n", n, "d", d, "flat", fl, "M", M, "b", b, flush=True)
        r = Fraction(lhs, rhs)
        if r == 1:
            eq += 1
        if r > best[0]:
            best = (r, (e, n, d, fl, M, b))
        if r > bestM.get(M, (Fraction(-1),))[0]:
            bestM[M] = (r, (e, n, d, fl, b))


# A: every multiset of Z_n that contains 0 (a translation changes neither live nor the counts), n small
for n in NS:
    if n > 16:
        continue
    for m in range(2, 11):
        if comb(n + m - 2, m - 1) > 30000 or time.time() - t0 > T * 0.3:
            break
        for rest in itertools.combinations_with_replacement(range(n), m - 1):
            check("A all multisets with 0, n <= 16", (0,) + rest, n)
# A': all multisets of Z_n, no translation assumed, n <= 9
for n in NS:
    if n > 9:
        continue
    for m in range(2, 8):
        if time.time() - t0 > T * 0.4:
            break
        for e in itertools.combinations_with_replacement(range(n), m):
            check("A' all multisets, n <= 9", e, n)


def shaped(n):
    """heavy classes and full cells for a prime power p^i of n; other residues in a small set; perhaps above n"""
    f = factorization(n)
    p = rnd.choice(list(f)); i = rnd.randint(1, f[p])
    q = p ** (i - 1); Mo = p ** i
    cof = n // Mo
    cs = rnd.sample(range(q), min(rnd.choice([1, 1, 2, 3]), q))
    U = rnd.choice([[0], [0], [0, 1 % cof], list(range(cof))])
    mode = rnd.choice(["one each", "heavy", "pairs", "mixed", "several full"])
    e = []
    for j, c in enumerate(cs):
        full = j == 0 or mode == "several full"
        for t in range(p):
            if full:
                k = {"one each": 1, "pairs": 2}.get(mode, None)
                if k is None:
                    k = rnd.randint(2, 7) if (mode == "heavy" and t == 0 and j == 0) else rnd.choice([1, 1, 2, 3])
            else:
                k = rnd.choice([0, 0, 2, 2, 1, 4]) if t < 2 else rnd.choice([0, 0, 0, 2])
            for _ in range(k):
                x = c + t * q + Mo * rnd.choice(U)
                x %= n
                if rnd.random() < 0.2:
                    x += n * rnd.choice([1, 2, 7])
                e.append(x)
    return mode, e


while time.time() - t0 < T * 0.8:
    n = rnd.choice(NS)
    mode, e = shaped(n)
    if 2 <= len(e) <= 15:
        check("B shaped: " + mode, e, n)
while time.time() - t0 < T:
    n = rnd.choice(NS)
    m = rnd.randint(2, 13)
    k = rnd.randint(2, 7)
    vals = [rnd.randrange(rnd.choice([n, n, 3 * n])) for _ in range(k)]
    e = [rnd.choice(vals) for _ in range(m)]
    check("C random (few distinct values)", e, n)

print(par, "n in", NS, "seed", seed, "seconds", round(time.time() - t0, 1))
print("by kind: cases (e, n) / pairs (case, d in Dstar) tested / pairs with a bad signing")
for k, v in sorted(stat.items()):
    print("  ", k, ":", *v)
print("TOTAL pairs", pairs, "with a bad signing", pairs_bad, "FAILS", fails, "equality", eq, "pairs with M = 0 (truncation would matter)", vac_trunc)
print("largest lhs/rhs:", best[0], "=", float(best[0]), "at (e, n, d, flat, M, b) =", best[1])
print("largest lhs/rhs by M:")
for M, (r, c) in sorted(bestM.items()):
    print("   M", M, ":", r, "=", round(float(r), 5), "at (e, n, d, flat, b)", c)
