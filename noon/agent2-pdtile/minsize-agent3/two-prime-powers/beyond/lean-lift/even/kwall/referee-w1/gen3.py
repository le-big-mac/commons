"""Third generator: full groups of 5 and 7 WITHOUT single elements whose subclasses have three (or five) elements,
all at one residue modulo t (slice = an odd sum of signs), and one subclass of two, four or six elements placed at the
cube classes so that its slice can be an odd integer.  usage: gen3.py N COUNT SEED"""
import sys, random
import t6
from t6 import crt
from fractions import Fraction as Fr
def make(n, rng):
    while True:
        q = rng.choice([5, 7])
        odd = [rng.choice([3, 3, 3, 5]) for _ in range(q - 1)]
        e = n - sum(odd)
        if e in (2, 4, 6): break
    t = rng.choice([3, 9]); s = t // 3; r0 = rng.randrange(t)
    B = []
    for cl, r in enumerate(odd):
        var = rng.random() < .15
        for j in range(r):
            rr = (r0 + j * s) % t if (var and j < 3) else r0
            B.append(crt([cl, rr], [q, t]))
    last = [(r0 + s) % t, (r0 + 2 * s) % t] + [r0] * (e - 2)
    if rng.random() < .1: last = [r0] * e
    for rr in last: B.append(crt([q - 1, rr], [q, t]))
    return q * t, B
if __name__ == '__main__':
    n, count, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); best = (Fr(-1), None); npos = 0
    for it in range(count):
        M, B = make(n, rng)
        assert len(B) == n
        xbar, x3, info = t6.check(M, B, rng, 'tri')
        if xbar > 0: npos += 1
        if xbar > best[0]: best = (xbar, (M, sorted(B), 'x3=' + str(x3), info))
    R = t6.rules
    print('kind tri  n = %d  multisets %d  xbar > 0 in %d  largest xbar = %s = %.6f (bound xbar* = %s = %.6f) at %s' % (
        n, t6.STAT['multisets'], npos, best[0], float(best[0]), R.XBAR.get(n), float(R.XBAR.get(n, 0)), best[1]))
    print('  counts:', t6.STAT)
    for key in sorted(t6.MAXR, key=str):
        r = t6.MAXR[key]
        print('  largest P/bound for (q, rule, no single) = %s: %.4f  (P = %s, bound = %s, sizes %s, R = %s, n = %s)' % (key, float(r[0]), r[1], r[2], r[3], r[4], r[5]))
    print('DONE failures = %d' % t6.STAT['fail'])
