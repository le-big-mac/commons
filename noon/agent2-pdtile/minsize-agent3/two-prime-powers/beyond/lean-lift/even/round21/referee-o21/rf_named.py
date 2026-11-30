# The brief's multiset (248462), Proposition X's multiset (245720), the three reductions; and a check of the counter
# against the definition by floating point on small cases (all signings, every divisor).
import sys, time, cmath, itertools, random
from rf_cnt import *
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
N = 4849845
def show(name, B, n):
    t = time.time(); c, least, _ = count(B, n)
    print(name, "on Z_%d:" % n, c, "bad signings; by least divisor:", least, "; classes:", {p: classes(B, p) for p, _ in factor(n)}, "; seconds %.1f" % (time.time() - t), flush=True)
    return c, least
# small check against the definition
rng = random.Random(5); nchk = 0
for trial in range(60):
    n = rng.choice([15, 21, 35, 45, 63, 75, 105, 9, 25, 27, 49, 315, 147, 175])
    m = rng.randint(2, 10)
    base = rng.choice([1, 1, 3, 5, 7]); B = [(rng.randrange(n) // base * base + rng.randrange(2)) % n for _ in range(m)]
    c, least, sets = count(B, n, want_sets=True)
    ds = [d for d, _ in divisors(n)]
    tot = 0
    for s in range(1 << (m - 1)):
        eps = [1 - 2 * ((s >> j) & 1) for j in range(m - 1)] + [1]
        bad = False
        for d in ds:
            z = sum(e * cmath.exp(2j * cmath.pi * (b % d) / d) for e, b in zip(eps, B))
            isbad = abs(z) < 1e-9
            mine = d in sets and bool(sets[d][s])
            assert isbad == mine, (B, n, d, eps)
            bad = bad or isbad
        tot += bad
    assert 2 * tot == c; nchk += 1
print("counter against the definition in floating point: multisets", nchk, "no difference", flush=True)
c, l = show("the brief's multiset", PIC, N); assert c == 248462
c, l = show("Proposition X's multiset", X, N); assert c == 245720
assert l == {3: 184756, 5: 48620, 7: 10296, 11: 924, 13: 252, 17: 20, 19: 6, 105: 756, 165: 70, 195: 20}, l
assert sorted(set(X) - set(PIC)) and len(set(X) & set(PIC)) == 19
print("elements of X not in the brief's multiset:", sorted(set(X) - set(PIC)), "; of the brief's not in X:", sorted(set(PIC) - set(X)))
for p, want in ((3, 62692), (5, 198828), (7, 234668)):
    n = N // p; c, l = show("the brief's multiset reduced, modulus without %d" % p, [b % n for b in PIC], n); assert c == want
for p in (3, 5, 7):
    n = N // p; c, l = show("Proposition X's multiset reduced, modulus without %d" % p, [b % n for b in X], n)
print("all assertions passed")
