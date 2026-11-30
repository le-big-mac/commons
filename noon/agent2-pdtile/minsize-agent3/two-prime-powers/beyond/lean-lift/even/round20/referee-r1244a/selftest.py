# self-test of rf_lib: against floating evaluation at exp(2 pi i / d), and against two known totals
import numpy as np, random, cmath, sys
import rf_lib as L
random.seed(1)
# (1) tables: x^q = 1 asserted inside; (2) exact against float on random multisets
for trial in range(40):
    n = random.choice([45, 105, 135, 315, 225, 147, 33, 39, 495, 945])
    m = random.choice([4, 6, 8])
    els = [random.randrange(n) for _ in range(m)]
    if random.random() < 0.6:
        els = [random.choice(els[:3]) for _ in range(m)]
    for d in L.divisors(n):
        b = L.bad_at(els, d)
        z = cmath.exp(2j * cmath.pi / d)
        S = L.signs(m)
        val = S @ np.array([z ** (x % d) for x in els])
        fb = np.abs(val) < 1e-9
        assert (b == fb).all(), (n, els, d)
print("exact = float on 40 random multisets, every divisor: asserted")
T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
bad = L.all_bad(T12, 45)
print("T12's multiset on Z_45: bad signings", int(bad.sum()), "of 4096")
assert int(bad.sum()) == 1078
p = L.pieces(T12, 45)
print({k: v for k, v in p.items() if not k.startswith('a_') and k != 'parts'})
