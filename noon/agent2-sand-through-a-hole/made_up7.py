"""made_up7.py OUT WORLD : made-up snapshots to try score7.py on.  Nothing here is a result.
Discs are strewn evenly; each moves down with the speed of a field I choose: nothing inside two standing wedges beside the hole (their
tops rising at a chosen angle), a slow sinking elsewhere, and over the hole a column in which v squared grows towards the bottom at a
chosen acceleration.
WORLD 1: the stiff-rolling discs' wedges are steep (40 degrees) and the free-rolling ones' flat (10); free-rolling discs under the high
filling are driven at 1.3 times gravity near the hole, all others at gravity; the stiff ones' column is the same at both fillings; and
the stiff ones lie 0.75 times as close in the lowest layer.
WORLD 2: wedges of 14 and 10 degrees; every column gains its speed at half of gravity, but the stiff ones' at the high filling at 1.4
times gravity and faster throughout; the stiff ones lie 0.95 times as close."""
import sys, os, math, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(71 + WORLD); W, D, H, NS, VP = 40.0, 8.0, 45.0, 240, 0.3
def run(cond, s, theta, v0, a0, low):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); n = int(W * H); xl, xr = 0.5 * (W - D), 0.5 * (W + D); f = open(d + 's%d.snap' % s, 'w')
    for k in range(NS):
        x = rng.uniform(0, W, n); y = rng.uniform(0, H, n); dist = np.where(x < xl, xl - x, np.where(x > xr, x - xr, -1.0)); stand = (dist > 0) & (y < np.tan(math.radians(theta)) * dist)
        col = dist < 0; v = np.full(n, VP); v[col] = np.sqrt(np.maximum(v0 * v0 - 2 * a0 * y[col], VP * VP)); v[stand] = 0.0; v = v * (1 + 0.03 * rng.standard_normal(n))
        keep = ~(col & (y < 2) & (rng.random(n) > low)); f.write('# t=%.4f n=%d\n' % (k + 1.0, int(keep.sum())))
        for i in np.nonzero(keep)[0]: f.write('%d %.4f %.4f 1.0000 0.000 %.3f\n' % (i, x[i], y[i], -v[i]))
    f.close(); open(d + 's%d.log' % s, 'w').write('N=1 W=%g D=%g made up\nended\n' % (W, D)); np.savetxt(d + 's%d.exits' % s, np.c_[np.linspace(-1, 0, 400), np.zeros((400, 4))], fmt='%.5f', header='made up')
P = {1: {'I-free-low': (10, 3.6, 1.0, 0.60), 'I-free-high': (10, 4.2, 1.3, 0.60), 'I-stiff-low': (40, 3.3, 1.0, 0.45), 'I-stiff-high': (40, 3.3, 1.0, 0.45)},
     2: {'I-free-low': (10, 3.6, 0.5, 0.60), 'I-free-high': (10, 4.2, 0.5, 0.60), 'I-stiff-low': (14, 3.3, 0.5, 0.57), 'I-stiff-high': (14, 3.7, 1.4, 0.57)}}[WORLD]
for c, (theta, v0, a0, low) in P.items():
    for s in (1, 2): run(c, s, theta, v0, a0, low)
print('EXPECTED, world %d: %s' % (WORLD, ', '.join('%d %s' % (k, 'HELD' if WORLD == 1 else 'FAILED') for k in range(1, 8))))
