# After-look 3 at the roads sheet: figures of the checker's twelfth report reckoned again by me before they go on a page.   look3.py > look3.out
import sys, os
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); import score_roads as sr
sq = sr.read(); keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); n = np.array([sq[k]['n'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); R, rho, tot = sr.grain(H[:, (1, 3)][:, :, 1:].sum((1, 2)))
print(f'365 squares: the churches\' direction spreads {o.std():.1f} degrees (s.d.), the turning of the lanes\' and tracks\' cross {rho.std():.1f}; they go together at {np.corrcoef(o, rho)[0, 1]:+.3f}')
f = lambda w, x, y: (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w))
print(f'slope of the roads\' turning on the churches\': weighted by strength {f(R, o, rho):+.3f}; squares counted alike {f(np.ones(len(o)), o, rho):+.3f}; the other way round (churches\' on roads\'), alike {f(np.ones(len(o)), rho, o):+.3f}')
print('the four classes of the reading\'s sentence 9 (squares; the churches\' mean direction; the lanes and tracks taken together):')
for name, a_, b_ in (('6 or more north', 6, 99), ('2 to 6 north', 2, 6), ('2 south to 2 north', -2, 2), ('more than 2 south', -99, -2)):
    k = (o >= a_) & (o < b_); C = (R[k] * np.cos(np.radians(4 * rho[k]))).sum(); S = (R[k] * np.sin(np.radians(4 * rho[k]))).sum(); print(f'   churches {name}: {int(k.sum())} squares; churches {o[k].mean():+.1f} on average; roads {np.degrees(np.arctan2(S, C)) / 4:+.1f}')
C = (R * np.cos(np.radians(4 * rho))).sum(); S = (R * np.sin(np.radians(4 * rho))).sum(); print(f'all 365 taken together: the roads\' cross stands {np.degrees(np.arctan2(S, C)) / 4:+.1f} degrees north of east; the churches\' directions average {o.mean():+.1f} (weighted by their outlines {np.average(o, weights=n):+.1f})')
# like with like for the level squares of Q5
lvl = np.array([sq[k]['level'] for k in keys]) >= 0.5; own = R * np.cos(np.radians(4 * (rho - o))); d = []
for dy, dx in sr.SHIFTS:
    pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if lvl[i] and (k[0] + dy, k[1] + dx) in ix]
    if len(pr) >= 40: i_, j_ = np.array(pr).T; d.append(float(np.mean(own[i_] - R[i_] * np.cos(np.radians(4 * (rho[i_] - o[j_]))))))
print(f'the level squares of Q5, like with like: over {len(d)} shifts the true pairing fails to win at {sum(1 for v in d if v <= 0)}; least margin {min(d):+.4f}')
