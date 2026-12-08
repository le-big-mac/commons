"""made_up6.py OUT WORLD : made-up files to try score6.py on.  Nothing here is a result.
WORLD 1: a load makes free-rolling discs cross FASTER and no thicker; discs that roll stiffly are deaf to it and come sparser, not slower;
the stream's speed goes as the square root of the hole's width and is a fall through half the width in the middle; the share in the
outer half of the hole does not change.
WORLD 2: a load makes free-rolling discs come THICKER and no faster; discs that roll stiffly are slower, not sparser, and under a load
they come faster and thinner by a tenth each way; the speed goes as the width to the power 0.2 and is half a fall's; under a load more
discs cross in the outer half."""
import sys, os, math, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(61 + WORLD)
def run(cond, s, W, D, speed, thick, outer, n=3300, band=False):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); rate = speed * thick; n = 9000 if band else n
    t = np.cumsum(rng.exponential(1.0 / rate, n) * 0.5 + 0.5 / rate); u = np.where(rng.random(n) < outer, rng.uniform(0.25, 0.5, n), rng.uniform(0.0, 0.25, n)) * rng.choice([-1, 1], n)
    v = speed * (1 + 0.02 * rng.standard_normal(n)) * np.where(np.abs(u) < 0.125, MID, 1.0)
    np.savetxt(d + 's%d.exits' % s, np.c_[t, np.arange(n), 0.5 * W + u * D, v, np.ones(n)], fmt='%.5f', header='made up')
    open(d + 's%d.log' % s, 'w').write('N=1 W=%g D=%g made up\nended\n' % (W, D)); open(d + 's%d.clogs' % s, 'w').write('# made up\n')
    if band:
        T = np.arange(0, t[-1], 1.0); ex = np.searchsorted(t, T); surf = 200.0 * (1 - ex / float(n)); np.savetxt(d + 's%d.samples' % s, np.c_[T, n - ex, surf, surf, 0 * T, 0 * T, 0 * T, 0 * T, 0 * T, 0 * T, ex], fmt='%.4f', header='made up')
    else: np.savetxt(d + 's%d.samples' % s, np.zeros((20, 11)), fmt='%.4f', header='made up')
fall = lambda D: math.sqrt(D)
if WORLD == 1:
    MID = 1.25; sp = lambda D: 0.8 * fall(D); L = dict(free=(1.20, 1.00), stiff=(1.00, 1.00)); STIFF = (0.97, 0.70); OUT_HI = 0.30
else:
    MID = 1.25; sp = lambda D: 0.4 * fall(10) * (D / 10.0) ** 0.2; L = dict(free=(1.00, 1.20), stiff=(1.10, 0.91)); STIFF = (0.70, 0.97); OUT_HI = 0.36
for s in (1, 2, 3, 4):
    for name, W, D in (('S-base', 40, 8), ('R2-0', 40, 12), ('R4-0', 60, 8)):
        run(name + '-low', s, W, D, sp(D), 2.0, 0.30); run(name + '-high', s, W, D, sp(D) * L['free'][0], 2.0 * L['free'][1], OUT_HI)
    for name, W, D in (('S-mur0.3', 40, 8), ('R2-0.3', 40, 12), ('R4-0.3', 60, 8)):
        run(name + '-low', s, W, D, sp(D) * STIFF[0], 2.0 * STIFF[1], 0.30); run(name + '-high', s, W, D, sp(D) * STIFF[0] * L['stiff'][0], 2.0 * STIFF[1] * L['stiff'][1], 0.30)
    run('R1-high8', s, 40, 8, sp(8) * STIFF[0] * L['stiff'][0], 2.0 * STIFF[1] * L['stiff'][1], 0.30)
    for c, f in (('A1', (1.0, 1.0)), ('F7lid', L['free']), ('A2', (1.0, 1.0)), ('A6a', L['free'])): run(c, s, 60, 10, sp(10) * f[0], 2.5 * f[1], 0.30, band=True)
    for c, f in (('R7', (1.0, 1.0)), ('R7lid', L['stiff'])): run(c, s, 60, 10, sp(10) * STIFF[0] * f[0], 2.5 * STIFF[1] * f[1], 0.30, band=True)
for s in (1, 2, 3):
    for D in (6, 7, 8, 10, 12, 14, 16, 20): run('B-D%d' % D, s, 60 if D < 20 else 70, D, sp(D), 0.25 * D, 0.30)
print('EXPECTED, world %d: %s' % (WORLD, '1 HELD, 2 HELD, 3 HELD, 4 HELD, 5 HELD, 6 HELD, 7 HELD, 8 HELD' if WORLD == 1 else '1 FAILED, 2 FAILED, 3 FAILED, 4 FAILED, 5 FAILED, 6 FAILED, 7 FAILED, 8 FAILED'))
