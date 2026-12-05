# After-look 4: is it the skyline or the site's own slope?  (expectations A7, A8 in expect-after.md, written before this was run)   look4.py > look4.out
import sys, os, runpy, math
import numpy as np
sys.argv = ['look3']; D = os.path.expanduser('~/orient/')
src = open(D + 'ground/after/look3.py', encoding='utf-8').read(); head = src[:src.index("print('\\n1. THE SEALED LINES")]          # the loading and the helpers of look3, none of its looks
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(head)
print(f'loaded as in look3: {int(use.sum())} outlines in the fit'); w = np.minimum(g, sg.FULL) / sg.FULL; down = np.degrees(np.arctan2(-gx, -gy)) % 360.0; fe = w * np.sin(np.radians(down)); fn = w * np.cos(np.radians(down))          # the fall to the east and to the north, in full from 10 in 100
tE = ((HE[:, 3] + HE[:, 4]) / 2 - (HE[:, 0] + HE[:, 1]) / 2) * t; tW = ((HW[:, 3] + HW[:, 4]) / 2 - (HW[:, 0] + HW[:, 1]) / 2) * t          # the tilts, as in look3
print('\nA7. THE FAR SKYLINE WITH THE SITE\'S OWN SLOPE IN THE FIT')
show('shifts from 1 km outward, and the site\'s rise to the east', use, [c, fE, fW, gx], ['', 'east', 'west', 'rise east (per 1 in 1)'])
show('shifts from 300 m, the rise to the east, and the tilts', use, [c, sE, sW, gx, tE, tW], ['contours', 'east', 'west', 'rise east', 'east tilt', 'west tilt'])
show('shifts from 1 km outward and the fall to the east counted in full from 10 in 100', use, [c, fE, fW, fe], ['', 'east', 'west', 'fall east'])
show('the same on sites of 2 in 100 or more', use & ~fl, [c, fE, fW, fe], ['', 'east', 'west', 'fall east'])
print('\nA8. THE AXIS ON THE FALL TO THE EAST, THE FALL TO THE NORTH AND THE CONTOURS\' PULL')
show('all', use, [fe, fn, c], ['fall east', 'fall north', 'contours']); show('with the two tilts', use, [fe, fn, c, tE, tW], ['fall east', 'fall north', 'contours', 'east tilt', 'west tilt'])
old = win & (yr <= 1499); co = collections.Counter(sq[old].tolist()); ko = old & np.array([co[v] >= 10 for v in sq]); show('built to 1499', ko, [fe, fn, c], ['fall east', 'fall north', 'contours'], cells=sq)
for name, a_, b_ in (('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000)):
    k0 = win & (yr >= a_) & (yr <= b_); co2 = collections.Counter(sq[k0].tolist()); k = k0 & np.array([co2[v] >= 10 for v in sq]); show('built ' + name, k, [fe, fn, c], ['fall east', 'fall north', 'contours'], cells=sq)
for lo_, hi_ in ((35, 45), (45, 48), (48, 51), (51, 72)): show(f'{lo_} to {hi_} north', use & (lat >= lo_) & (lat < hi_), [fe, fn, c], ['fall east', 'fall north', 'contours'])
lst = []
for cn in so.COUNTRIES:
    k = use & (ctry == cn)
    if k.sum() >= 1500: lst.append(f'{cn} {sg.coef(dn[k], np.column_stack([fe, fn, c])[k], cell[k])[0]:+.1f}')
print('   the fall to the east by country with 1,500 in the fit: ' + '; '.join(lst) + f'; above 0 in {sum(1 for v in lst if "+" in v.split()[-1])} of {len(lst)}')
print('\nBY THE DIRECTION OF THE FALL (sites of 5 in 100 or more; the mean axis less the square\'s mean, no fit): which way do churches turn?')
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]; r_ = dm(dn[use]); dd = down[use]; ss = st[use]
for a_ in range(0, 360, 45):
    k = ss & (dd >= a_) & (dd < a_ + 45); print(f'   falls toward {a_:3d} to {a_ + 45:3d} degrees: {int(k.sum()):6d} outlines; mean axis {r_[k].mean():+.2f} degrees north of the square\'s (s.e. {r_[k].std() / math.sqrt(k.sum()):.2f})')
k = ~ss & (g[use] < sg.FLAT); print(f'   flat sites: {int(k.sum())} outlines; mean axis {r_[k].mean():+.2f} (s.e. {r_[k].std() / math.sqrt(k.sum()):.2f})')
open(D + 'ground/after/fall.tsv', 'w').write('low\thigh\tn\tmean_axis\tse\n' + ''.join(f'{a_}\t{a_ + 45}\t{int((ss & (dd >= a_) & (dd < a_ + 45)).sum())}\t{r_[ss & (dd >= a_) & (dd < a_ + 45)].mean():.3f}\t{r_[ss & (dd >= a_) & (dd < a_ + 45)].std() / math.sqrt((ss & (dd >= a_) & (dd < a_ + 45)).sum()):.3f}\n' for a_ in range(0, 360, 45)))
