"""made_up3.py OUT WORLD : made-up files of runs to try score3.py on before the seal.  Nothing here is a result.
WORLD 1: stiff rolling takes the load's effect away in every bin (n = 0; free rolling 0.28); the emptying bins run at one rate whatever the
filling, lid or no lid.  One emptying run stands 15 time units under an arch while its filling is between 160 and 140: the scorer must take
that time out.  WORLD 2: it does so only in the bin of sheet 2: elsewhere n is 0.15 to 0.25, the emptying bins run 1.2 and 1.1 times as fast
when fuller, and the lid makes them 1.3 and 1.15 times as fast."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(31 + WORLD)
def steady(cond, r, h, seeds=4):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True)
    for s in range(1, seeds + 1):
        t = np.cumsum(rng.exponential(1 / r, 3300)); np.savetxt(d + 's%d.exits' % s, np.c_[t, np.arange(3300), np.zeros(3300), np.ones(3300), np.ones(3300)], fmt='%.5f', header='made up')
        T = np.arange(0, 180.0); np.savetxt(d + 's%d.samples' % s, np.c_[T, np.full(180, 2000), np.full(180, h), np.zeros((180, 8))], fmt='%.4f', header='made up'); open(d + 's%d.log' % s, 'w').write('made up\nended\n'); open(d + 's%d.clogs' % s, 'w').write('# made up\n')
def emptying(cond, rate_of_h, seeds=4, stop_in=None):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True)
    for s in range(1, seeds + 1):
        n = 12000.0; t = 0.0; cum = 0.0; rows = []; stops = []; stood = 0
        while n > 300:
            h = n / (60 * 1.005); rows.append((t, int(n), h, h, 0, 0, 0, n, 0, 0, int(cum)))
            if stop_in and s == 1 and not stops and h < stop_in: stops.append(t); stood = 15
            if stood > 0: stood -= 1
            else: r = rate_of_h(h) * (1 + 0.005 * rng.standard_normal()); n -= r; cum += r
            t += 1
        np.savetxt(d + 's%d.samples' % s, np.array(rows), fmt='%.4f', header='made up'); open(d + 's%d.log' % s, 'w').write('made up\nended\n')
        open(d + 's%d.clogs' % s, 'w').write('# made up\n' + ''.join('%.4f 100 9000 12\n' % x for x in stops) + '%.4f 50 300 0\n' % t)
def pair(tag, n, r0=15.0): steady(tag + '-low', r0, 50.0); steady(tag + '-high', r0 * 2 ** n, 100.0)
W = {1: dict(R1=0.0, R2a=0.0, R2b=0.28, R3a=0.0, R4a=0.0, R4b=0.28, R5=0.0, e6=1.0, l6=1.0, e7=1.0, l7=1.0), 2: dict(R1=0.15, R2a=0.2, R2b=0.28, R3a=0.25, R4a=0.1, R4b=0.28, R5=0.25, e6=1.2, l6=1.3, e7=1.1, l7=1.15)}[WORLD]
steady('S-mur0.3-high', 11.0, 98.0); steady('R1-high8', 11.0 * 2 ** W['R1'], 196.0)
pair('R2-0.3', W['R2a']); pair('R2-0', W['R2b']); pair('R3-0.3', W['R3a']); pair('R3-0', 0.3); pair('R4-0.3', W['R4a']); pair('R4-0', W['R4b']); steady('R5-low', 15.0, 50.0); steady('R5-high', 15.0 * 2 ** W['R5'], 100.0)
slope = lambda ratio: (lambda h: 20.0 * ratio ** ((h - 60.0) / 90.0))          # the rate at filling 150 is "ratio" times the rate at 60
emptying('R6', slope(W['e6']), stop_in=152.0); emptying('R6lid', lambda h: W['l6'] * slope(W['e6'])(h)); emptying('R7', slope(W['e7'])); emptying('R7lid', lambda h: W['l7'] * slope(W['e7'])(h))
print('EXPECTED, world %d: ' % WORLD + ('1 HELD, 2 HELD, 3 HELD, 4 FAILED, 5 HELD, 6 HELD, 7 FAILED, 8 HELD (the run that stood under an arch must not pull the ratio down), 9 HELD, 10 HELD, 11 HELD' if WORLD == 1 else '1 FAILED, 2 FAILED, 3 HELD, 4 HELD, 5 FAILED, 6 HELD, 7 HELD, 8 FAILED, 9 FAILED, 10 FAILED, 11 FAILED'))
