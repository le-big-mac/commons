"""U20: test of Statement 1 (Fact O13): a signing of thirteen elements that is bad at some divisor > 1 all of whose primes are at
least 7 has sum +-7, +-11 or +-13.  Exact (lib18.bad_at, R16a's counter); multisets on moduli prime to 15 by R16a's builders
`build` (blocks) and `build15` (gen20.py, with thirteen elements), and by three built forms: (1^13) at 13 with a common residue
elsewhere; (3,1^10) at 11 with the class of three and one single element in two pairs at 7; (1^11) at 11 and a pair outside.
ASSERTED for every signing (first sign +) that is bad at some divisor > 1: |sum| in {7, 11, 13}.
usage: o13.py SEED SECONDS"""
import sys, time
import numpy as np
from collections import Counter
import lib18, gen20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); gen20.init(seed, 13); rng = gen20.rng
AM = lib18.signs(13); SUM = AM.sum(axis=1, dtype=np.int64)
MODS = [7, 49, 77, 91, 143, 1001, 539, 637, 847, 1183, 343, 121, 169, 11, 13, 7 * 17, 11 * 17, 7 * 11 * 17]
sums = Counter(); cnt = 0; withbad = 0
def one(A, n):
    global cnt, withbad
    bad = np.zeros(len(AM), dtype=bool); by = Counter()
    for d in lib18.divisors(n):
        if d > 1:
            b = lib18.bad_at(A, d, AM); bad |= b
            for s in np.nonzero(b)[0]: by[(abs(int(SUM[s])), tuple(p for p, q in lib18.ppfac(d)))] += 1
    idx = np.nonzero(bad)[0]; cnt += 1; withbad += len(idx) > 0
    for s in idx: assert abs(int(SUM[s])) in (7, 11, 13), ('O13', A, n, int(SUM[s]))
    for k, v in by.items(): sums[k] += v
def built():
    u = rng.random()
    if u < 0.3:      # (1^13) at 13, anything at 7 and 11
        return 1001, [gen20.crt([rng.randrange(7), rng.randrange(11), t], [7, 11, 13]) for t in range(13)]
    if u < 0.65:     # (3,1^10) at 11; at 7: b0 with one of the three in one class, the two others in another class
        r11 = [0, 0, 0] + list(range(1, 11)); c = rng.sample(range(7), 2); r7 = [c[0], c[1], c[1]] + [c[0]] * 10
        return 77, [gen20.crt([a, b], [7, 11]) for a, b in zip(r7, r11)]
    r11 = list(range(11)) + [rng.randrange(11)] * 2; c = rng.randrange(7); d = rng.randrange(7); r7 = [c] * 11 + [d, d]
    return 77, [gen20.crt([a, b], [7, 11]) for a, b in zip(r7, r11)]
t0 = time.time()
while time.time() - t0 < secs:
    u = rng.random()
    if u < 0.3: n, A = built()
    else:
        n = rng.choice(MODS)
        try: A = gen20.build(n) if u < 0.65 else gen20.build15(n)
        except IndexError: continue      # R16a's `rand_sizes` can leave an empty list of parts for thirteen elements; such a draw is skipped
    one(A, n)
print('seed %d: %d multisets of thirteen elements on moduli prime to 15, %d of them with a bad signing; asserted: every bad signing has |sum| 7, 11 or 13' % (seed, cnt, withbad))
print('bad signings by (|sum|, primes of the divisor) (half counts, one for each divisor): %s' % sorted(sums.items()))
