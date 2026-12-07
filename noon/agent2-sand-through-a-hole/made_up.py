"""made_up.py OUT WORLD : made-up files of runs, to try the scorer on before the seal (the ruler).  Nothing here is a result.
WORLD 1, "as the books say": every bin empties at a steady rate down to a filling of 20, whatever the walls, the lid or the friction; rough
  walls carry half the weight; the steady rates are the published law's; discs between stops as the published fit; no setting changes the rate.
WORLD 2, "as water": the rate of every emptying bin goes as the square root of the filling; the bottom carries all the weight everywhere; the
  steady rates are 1.3 times the published law's with D - 3 in place of D - 1; discs between stops grow as exp(1.2 D); soft springs give 0.9,
  low friction 1.6 times the rate."""
import sys, os, math, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(7 + WORLD)
def mankoc(D): return 1.090 * (1 - 0.5 * math.exp(-0.23 * (D - 1))) * (D - 1) ** 1.5
def emptying(cond, W, N, rate_of_h, share, seeds=8):
    os.makedirs(OUT + cond, exist_ok=True)
    for s in range(1, seeds + 1):
        h = N / (W * 1.07); n = float(N); t = 0.0; cum = 0.0; rows = []; jit = 1 + 0.01 * rng.standard_normal()
        while n > 5 and t < 5000:
            rows.append((t, int(n), h, h + 0.5, share(h) * n, (1 - share(h)) * n, 0, n, 0.01, 0, int(cum)))
            r = rate_of_h(h) * jit; n -= r; cum += r; h = n / (W * 1.07); t += 1
        np.savetxt(OUT + cond + '/s%d.samples' % s, np.array(rows), fmt='%.4f', header='made up'); open(OUT + cond + '/s%d.exits' % s, 'w').write('# made up\n')
def steady(cond, r, seeds=3):
    os.makedirs(OUT + cond, exist_ok=True)
    for s in range(1, seeds + 1):
        t = np.cumsum(rng.exponential(1 / r, 3300)); np.savetxt(OUT + cond + '/s%d.exits' % s, np.c_[t, np.arange(3300), np.zeros(3300), np.ones(3300), np.ones(3300)], fmt='%.5f', header='made up')
        open(OUT + cond + '/s%d.samples' % s, 'w').write('# made up\n')
def stops(cond, mean, seeds=10, each=40):
    os.makedirs(OUT + cond, exist_ok=True)
    for s in range(1, seeds + 1):
        v = rng.geometric(1 / (mean + 1), each) - 1; np.savetxt(OUT + cond + '/s%d.clogs' % s, np.c_[np.arange(each), v, np.full(each, 2000), np.full(each, 5)], fmt='%d', header='made up')
        open(OUT + cond + '/s%d.samples' % s, 'w').write('# made up\n')
R10 = mankoc(10)
if WORLD == 1:
    flat = lambda h: R10 * min(1.0, 0.3 + 0.7 * h / 20.0)
    for c, W, N in (('A1', 60, 12000), ('A2', 60, 12000), ('A6a', 60, 12000), ('A3', 60, 12000), ('A4', 60, 12000), ('A5', 60, 12000), ('N1', 24, 4800), ('N2', 24, 4800)):
        emptying(c, W, N, flat, (lambda h: 0.5) if c in ('A1', 'N1') else (lambda h: 0.97))
    for D in (6, 7, 8, 10, 12, 14, 16, 20): steady('B-D%g' % D, mankoc(D))
    for D in (2, 2.5, 3, 3.5, 4): stops('C-D%g' % D, 1.1e11 / (8.5 - D) ** 12.7)
    for c in ('D-kn1e4', 'D-kn4000', 'D-kn1e6', 'D-en0.9', 'D-poly0.1', 'D-mu0.2', 'D-mu0.8', 'D-dt100'): steady(c, R10, 1)
    print('EXPECTED: 1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 HELD, 6 HELD, 7 FAILED, 8 HELD, 9 FAILED, 10 FAILED, 11 HELD, 12 HELD, 13 HELD, 14 (the fit says), 15 (the fit says), 16 HELD, 17 HELD, 18 (the fit says), 19 HELD, 20 FAILED, 21 FAILED')
else:
    water = lambda h: R10 * math.sqrt(max(h, 0.0) / 100.0)
    for c, W, N in (('A1', 60, 12000), ('A2', 60, 12000), ('A6a', 60, 12000), ('A3', 60, 12000), ('A4', 60, 12000), ('A5', 60, 12000), ('N1', 24, 4800), ('N2', 24, 4800)):
        emptying(c, W, N, (lambda h: 1.5 * water(h)) if c in ('A3', 'A6a') else water, lambda h: 0.97)
    for D in (6, 7, 8, 10, 12, 14, 16, 20): steady('B-D%g' % D, 1.3 * 1.090 * (D - 3) ** 1.5)
    for D in (2, 2.5, 3, 3.5, 4): stops('C-D%g' % D, math.exp(1.2 * D))
    for c, f in (('D-kn1e4', 1), ('D-kn4000', 0.9), ('D-kn1e6', 1), ('D-en0.9', 1), ('D-poly0.1', 1), ('D-mu0.2', 1.6), ('D-mu0.8', 1), ('D-dt100', 1)): steady(c, f * 1.3 * 1.090 * 7 ** 1.5, 1)
    print('EXPECTED: 1 FAILED, 2 FAILED, 3 FAILED, 4 FAILED, 5 HELD, 6 FAILED, 7 HELD, 8 FAILED, 9 HELD, 10 HELD, 11 FAILED, 12 HELD (seven of the eight are within 20 in 100: worked out after the first try, where I had written FAILED without working it out), 13 FAILED, 14 HELD (a = 1.5), 15 FAILED (k = 3), 16 HELD (37), 17 FAILED (3.3), 18 FAILED, 19 FAILED, 20 FAILED (1.6), 21 HELD (1.5)')
