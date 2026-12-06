# What I had seen of roads when the roads sheet was written: the trial country's (Luxembourg, not one of the 21).   seen.py > seen.out
import sys, os
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'roads'); sys.path.insert(0, D + 'src'); import score_roads as sr
print(open(D + 'out/roads/dev-lux.out').read().strip()[:400]); z = np.load(D + 'out/roads/dev-lux.npz'); H = z['H'].astype(float).sum(0)
print('km by kind (streets, lanes, main roads, tracks) and ring (near, between, beyond):'); print(np.round(H.sum(-1) / 1000))
for name, h in (('streets near a church', H[0, 0]), ('lanes and tracks near a church', H[1, 0] + H[3, 0]), ('lanes and tracks beyond the first ring', H[1, 1:].sum(0) + H[3, 1:].sum(0)), ('tracks and paths beyond the second ring', H[3, 2]), ('main roads beyond the first ring', H[2, 1:].sum(0)), ('all roads beyond the first ring', H[:, 1:].sum((0, 1)))):
    R, rho, tot = sr.grain(h); print(f'   {name}: {tot / 1000:.0f} km; fourfold strength {R:.3f}, the arm nearest east {rho:+.1f} degrees north of east; strength of one direction (twofold) {sr.twofold(h):.3f}')
