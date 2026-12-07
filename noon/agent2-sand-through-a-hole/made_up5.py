"""made_up5.py OUT WORLD : made-up files to try score5.py on.  Nothing here is a result.  WORLD 1: the lid does nothing to free-rolling
discs between rough walls.  WORLD 2: it makes them 1.15 times as fast while the bin is well filled and 1.4 times when it is nearly empty.
WORLD 3: it makes them 1.5 times as fast throughout, as if the walls carried nothing."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(51 + WORLD)
def emptying(cond, f_high, f_low, seeds):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True)
    for s in range(1, seeds + 1):
        n = 12000.0; t = 0.0; cum = 0.0; rows = []
        while n > 300:
            h = n / (60 * 1.005); base = 24.0 + 0.04 * h; r = base * (f_high if h > 55 else f_low) * (1 + 0.01 * rng.standard_normal()); rows.append((t, int(n), h, h, 0, 0, 0, n, 0, 0, int(cum))); n -= r; cum += r; t += 1
        np.savetxt(d + 's%d.samples' % s, np.array(rows), fmt='%.4f', header='made up'); open(d + 's%d.log' % s, 'w').write('made up\nended\n'); open(d + 's%d.clogs' % s, 'w').write('# made up\n%.4f 50 300 0\n' % t)
fh, fl = {1: (1.0, 1.0), 2: (1.15, 1.4), 3: (1.5, 1.5)}[WORLD]
emptying('A1', 1.0, 1.0, 8); emptying('F7lid', fh, fl, 4); emptying('R7', 0.65, 0.65, 4); emptying('R7lid', 0.65, 0.72, 4)
print('EXPECTED, world %d: %s' % (WORLD, {1: '1 FAILED, 2 HELD, 3 FAILED', 2: '1 HELD, 2 HELD, 3 HELD', 3: '1 HELD, 2 FAILED, 3 HELD'}[WORLD]))
