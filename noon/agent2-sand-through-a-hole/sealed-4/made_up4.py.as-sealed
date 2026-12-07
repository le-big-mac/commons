"""made_up4.py OUT WORLD : made-up files to try score4.py on.  Nothing here is a result.  WORLD 1: the lid's speed-up is all the discs' doing
(free rolling 1.5 with either spring; stiff rolling 1.0).  WORLD 2: it is the springs' (usual springs 1.5; stiffer springs 1.05 for both)."""
import sys, os, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(41 + WORLD)
def emptying(cond, rate, seeds=3):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True)
    for s in range(1, seeds + 1):
        n = 4000.0; t = 0.0; cum = 0.0; rows = []
        while cum < 3000:
            h = n / (40 * 1.005); rows.append((t, int(n), h, h, 0, 0, 0, n, 0, 0, int(cum))); r = rate * (1 + 0.01 * rng.standard_normal()); n -= r; cum += r; t += 1
        np.savetxt(d + 's%d.samples' % s, np.array(rows), fmt='%.4f', header='made up'); open(d + 's%d.log' % s, 'w').write('made up\nended\n'); open(d + 's%d.clogs' % s, 'w').write('# made up\n%.4f 50 1000 0\n' % t)
F = {1: {'L-usual-free': 1.5, 'L-stiff-free': 1.5, 'L-stiff-roll0.3': 1.0}, 2: {'L-usual-free': 1.5, 'L-stiff-free': 1.05, 'L-stiff-roll0.3': 1.05}}[WORLD]
for name, f in F.items(): emptying(name + '-nolid', 12.0 if 'roll' in name else 19.0); emptying(name + '-lid', f * (12.0 if 'roll' in name else 19.0))
print('EXPECTED, world %d: %s' % (WORLD, '1 HELD, 2 HELD, 3 HELD' if WORLD == 1 else '1 FAILED, 2 FAILED, 3 HELD'))
