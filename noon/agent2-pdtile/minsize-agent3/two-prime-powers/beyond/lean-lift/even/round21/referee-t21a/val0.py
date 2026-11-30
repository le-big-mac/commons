# Validation of xbad.py: (1) the brief's multiset; (2) small multisets against a floating evaluation of the definition.
import sys, time, random
import numpy as np
import xbad

B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930,
     1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
n = 4849845
t0 = time.time()
bad, ds, fac = xbad.all_bad(B, n)
mark = np.zeros(1 << 21, dtype=bool)
least = {}
for d in sorted(bad):
    new = bad[d][~mark[bad[d]]]
    if len(new):
        least[d] = len(new)
    mark[bad[d]] = True
print("the brief's multiset on Z_%d: %d bad signings; divisors %d; by the least divisor: %s; seconds %.1f" % (
    n, int(mark.sum()), len(ds), least, time.time() - t0))
assert int(mark.sum()) == 248462
assert least == {3: 184756, 5: 48620, 7: 12870, 11: 924, 13: 252, 17: 20, 19: 6, 105: 924, 165: 70, 195: 20}

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
cases = 0
divs = 0
nonempty = 0
tot = 0
t0 = time.time()
while time.time() - t0 < 60:
    n = rng.choice([15, 21, 45, 63, 75, 105, 315, 165, 225, 525, 735, 1155, 3465, 5775, 147, 441, 1575, 27, 81, 135, 405, 189, 375, 385, 1001])
    m = rng.randint(2, 12)
    kind = rng.random()
    if kind < 0.4:
        B = [rng.randrange(n) for _ in range(m)]
    else:
        # few classes at each prime power: coincidences
        fac = xbad.factorize(n)
        res = []
        for _ in range(m):
            x = 0
            mod = 1
            for p, e in fac.items():
                r = sum(rng.choice([0, 0, 1, rng.randrange(p)]) * p ** i for i in range(e))
                # CRT
                pe = p ** e
                while x % pe != r:
                    x += mod
                mod *= pe
            res.append(x % n)
        B = res
    bad, ds, fac = xbad.all_bad(B, n)
    for d, fd in ds:
        ex = bad.get(d, np.zeros(0, dtype=np.int32))
        br = xbad.brute(B, n, d)
        assert np.array_equal(ex, br), (B, n, d, len(ex), len(br))
        divs += 1
        nonempty += len(ex) > 0
        tot += len(ex)
    cases += 1
print("small multisets (2 to 12 elements): %d; divisors compared: %d (with bad signings: %d; signings summed over the divisors: %d): the exact set equals the floating set at every divisor (asserted)" % (cases, divs, nonempty, tot))
