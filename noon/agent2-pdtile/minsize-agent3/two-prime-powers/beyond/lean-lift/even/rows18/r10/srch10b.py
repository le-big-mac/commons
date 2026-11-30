r"""R10: the search of srch10.py on whole moduli n = 3^a * m (a = 2, 3, 4), first split (10,4,4) held at level 1; the residues modulo
3^a above the class are a component of their own (t in Z_(3^(a-1)), element = class + 3t); starts: the 3-tree of the best multiset
known ((6,2,2) modulo 9, the six as (2,2,2) modulo 27, the two classes of four constant) or pairs or random, with the structures
of 5 and 7 of srch10.start.  Every count exact; the best of every modulus recounted with lib18.count and rcount.Counter.
Theorem R: at most 8962 bad signings outside sum 0, that is 57582 in all; the best known has 57558.
usage: srch10b.py SEED SECONDS 81x35,27x35,..."""
import sys, time, numpy as np
import lib18, rcount, srch10
from srch10 import CLS, crt
def elems(res, comps, p3): return [crt([CLS[i] + 3 * res[0][i]] + [r[i] for r in res[1:]], [p3] + comps[1:]) for i in range(18)]
def start3(rng, q):
    u = rng.random()
    if u < 0.7:
        d1 = [0] * 6 + [1, 1, 2, 2]; d2 = [0, 0, 1, 1, 2, 2] + [0] * 4
        t = [(a + 3 * b) % q for a, b in zip(d1, d2)] + [0] * 8
        if rng.random() < 0.3: t[10:] = [x for x in [int(rng.integers(q)) for _ in range(4)] for _ in range(2)]
    elif u < 0.9: h = [int(rng.integers(q)) for _ in range(9)]; t = [h[i // 2] for i in range(18)]
    else: t = [int(rng.integers(q)) for _ in range(18)]
    return t
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); ms = [tuple(int(y) for y in x.split('x')) for x in sys.argv[3].split(',')]
    rng = np.random.default_rng(seed); srch10.RNG = np.random.default_rng(seed + 1000); t0 = time.time(); best = {}; ncount = 0; nstart = 0
    while time.time() - t0 < secs:
        p3, m = ms[nstart % len(ms)]; n = p3 * m; mc = [q for p, q in lib18.ppfac(m)]; comps = [p3 // 3] + mc; divs = lib18.divisors(n); nstart += 1
        res = [start3(rng, p3 // 3)] + srch10.start(rng, mc); f = srch10.count(elems(res, comps, p3), n, divs); ncount += 1; T = 16.0
        while T > 0.8 and time.time() - t0 < secs:
            new = [list(r) for r in res]; srch10.move(rng, new, comps); g = srch10.count(elems(new, comps, p3), n, divs); ncount += 1
            if g >= f or rng.random() < np.exp((g - f) / T): res, f = new, g
            if f > best.get(n, (0,))[0]: best[n] = (f, sorted(elems(res, comps, p3)))
            T *= 0.975
    print('seed %d, %.0f seconds, %d starts, %d exact counts; first split (10,4,4) held at level 1; whole moduli' % (seed, time.time() - t0, nstart, ncount))
    for n in sorted(best):
        f, B = best[n]; f2 = lib18.count(B, n); f3 = rcount.Counter(n).count(B)
        assert f == f2 == f3, (f, f2, f3)
        print('  Z_%d: best %d bad signings (recounted by lib18.count: %d, by rcount: %d); outside sum 0: %d (Theorem R: at most 8962): %s' % (n, f, f2, f3, f - 48620, B))
    print('  LARGEST count met: %d (the best known: 57558; Theorem R: at most 57582; to beat: 57604)' % max(v[0] for v in best.values()))
