# The brief's multiset through the referee's counter: the truth through the same instrument.
import time
import numpy as np
import rc_count as C

B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435,
     2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
fac = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1}
t = time.time()
cn = C.Counter(B, fac)
ds = sorted(C.divisors(fac), key=C.dval)
seen = np.zeros(0, dtype=np.int64)
least = {}
for d in ds:
    x = cn.bad_at(d)
    new = np.setdiff1d(x, seen)
    if len(new):
        least[C.dval(d)] = 2 * len(new)
    seen = np.union1d(seen, x)
print("the brief's multiset: bad signings", 2 * len(seen), "; by the least divisor", least, "; seconds %.1f" % (time.time() - t))
# a small brute-force comparison with complex arithmetic on a multiset of 11 elements
import cmath, random
rng = random.Random(5)
for trial in range(40):
    fac2 = rng.choice([{3: 2, 5: 1}, {3: 1, 5: 1, 7: 1}, {5: 2, 7: 1}, {3: 1, 7: 2}, {3: 3, 5: 1}, {3: 1, 5: 1, 11: 1}])
    n = C.dval(fac2)
    m = 11
    base = [rng.randrange(n) for _ in range(4)]
    Bs = [rng.choice(base) + rng.choice([0, 0, n // 3 if n % 3 == 0 else 0, n // 5 if n % 5 == 0 else 0, n // 7 if n % 7 == 0 else 0]) * rng.randrange(7) for _ in range(m)]
    Bs = [b % n for b in Bs]
    c2 = C.Counter(Bs, fac2)
    for d in C.divisors(fac2):
        dv = C.dval(d)
        z = [cmath.exp(2j * cmath.pi * b / dv) for b in Bs]
        got = set(int(i) for i in c2.bad_at(d))
        want = set()
        for idx in range(1 << (m - 1)):
            s = z[0]
            for j in range(1, m):
                s += -z[j] if (idx >> (j - 1)) & 1 else z[j]
            if abs(s) < 1e-9:
                want.add(idx)
        assert got == want, (Bs, fac2, dv, len(got), len(want))
print("brute force by complex numbers on 40 multisets of eleven elements, every divisor: equal sets (asserted)")
