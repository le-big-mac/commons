# After-look 2 at the roads sheet: Q1's yardstick with the same squares on both sides (expectation C6).   look2.py > look2.out
import sys, os
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); import score_roads as sr
sq = sr.read(); keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys])
for name, h in (('lanes and tracks beyond the first ring (Q1)', H[:, (1, 3)][:, :, 1:].sum((1, 2))), ('tracks and paths beyond the second ring', H[:, 3, 2]), ('streets near a church (Q2)', H[:, 0, 0]), ('main roads beyond the first ring', H[:, 2, 1:].sum(1))):
    R, rho, tot = sr.grain(h); ok = tot >= 200000.0; own = R * np.cos(np.radians(4 * (rho - o))); d = []
    for dy, dx in sr.SHIFTS:
        pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if ok[i] and (k[0] + dy, k[1] + dx) in ix]
        if len(pr) >= 40: i_, j_ = np.array(pr).T; d.append((float(np.mean(own[i_] - R[i_] * np.cos(np.radians(4 * (rho[i_] - o[j_]))))), dy, dx, len(pr)))
    v = np.array([x[0] for x in d]); worst = min(d); print(f'{name}: over {len(d)} shifts the true pairing beats the same squares\' pairing with churches elsewhere by {v.mean():+.4f} on average (least {v.min():+.4f}, at {worst[1]:+d} north and {worst[2]:+d} east over {worst[3]} pairs; most {v.max():+.4f}); it fails to win at {int((v <= 0).sum())} shifts')
