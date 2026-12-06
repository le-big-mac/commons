# After-look 4 at the roads sheet: two figures of the checker's thirteenth report reckoned again by me before they go on the page.   look4.py > look4.out
import sys, os
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); import score_roads as sr
sq = sr.read(); keys = sorted(sq); o = np.array([sq[k]['o'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); R, rho, tot = sr.grain(H[:, (1, 3)][:, :, 1:].sum((1, 2))); blk = np.array([(k[0] // 3) * 1000 + k[1] // 3 for k in keys])
k = np.abs(rho) <= 5.0; ub, bi = np.unique(blk[k], return_inverse=True); rng = np.random.default_rng(20261206); S = np.column_stack([np.bincount(bi, o[k]), np.bincount(bi)]); ds = []
for _ in range(1000): ix = rng.integers(0, len(ub), len(ub)); ds.append(S[ix, 0].sum() / S[ix, 1].sum())
lo, hi = np.percentile(ds, [2.5, 97.5]); print(f'squares whose lanes\' and tracks\' cross keeps within 5 degrees of the compass: {int(k.sum())} of {len(o)}; their churches point {o[k].mean():+.1f} degrees north of east on average ({lo:+.1f} to {hi:+.1f}, blocks of three degrees drawn again), north of east in {int((o[k] > 0).sum())} of them')
print(f'all 365: churches point north of east in {int((o > 0).sum())} squares, the roads\' cross in {int((rho > 0).sum())}')
strong = R >= np.median(R); print(f'the half of squares with the stronger cross ({int(strong.sum())}): the roads\' turning spreads {rho[strong].std():.1f} degrees, their churches\' direction {o[strong].std():.1f}; the two go together at {np.corrcoef(o[strong], rho[strong])[0, 1]:+.3f}; in the weaker half {rho[~strong].std():.1f} and {o[~strong].std():.1f}, together at {np.corrcoef(o[~strong], rho[~strong])[0, 1]:+.3f}')
third = R >= np.percentile(R, 100 * 2 / 3); print(f'the third with the strongest cross ({int(third.sum())}): roads within 10 degrees of the churches in {int((np.abs(rho[third] - o[third]) <= 10).sum())}; middle distance {np.median(np.abs(rho[third] - o[third])):.1f} degrees; the weakest third {np.median(np.abs(rho[R <= np.percentile(R, 100 / 3)] - o[R <= np.percentile(R, 100 / 3)])):.1f}')
