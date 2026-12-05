# After-look 5: two figures of the checker's eighth report reckoned again by me before they go on the page: the slope's cross (a church squares itself to its slope:
# it turns toward the contour or the line of the fall, whichever is nearer), and the fall to the north by latitude and by country.   look5.py > look5.out
import sys, os, io, contextlib, math
import numpy as np
D = os.path.expanduser('~/orient/'); src = open(D + 'ground/after/look3.py', encoding='utf-8').read(); head = src[:src.index("print('\\n1. THE SEALED LINES")]; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): exec(head)
w = np.minimum(g, sg.FULL) / sg.FULL; down = np.degrees(np.arctan2(-gx, -gy)) % 360.0; fe = w * np.sin(np.radians(down)); fn = w * np.cos(np.radians(down)); cross = -w * np.sin(np.radians(4 * down))
print(f'loaded as in look3: {int(use.sum())} outlines in the fit')
print('the cross term is +1 where the nearer arm of the slope\'s cross (contour or line of fall) stands 22.5 degrees north of east on a slope of 10 in 100 or more, -1 where it stands 22.5 degrees south')
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]
print(f'inside squares the fall to the east goes with the contours\' pull at {np.corrcoef(dm(fe[use]), dm(c[use]))[0, 1]:+.3f}, with the cross at {np.corrcoef(dm(fe[use]), dm(cross[use]))[0, 1]:+.3f}, with the eastern shift at {np.corrcoef(dm(fe[use]), dm(sE[use]))[0, 1]:+.3f} and the western at {np.corrcoef(dm(fe[use]), dm(sW[use]))[0, 1]:+.3f}')
print('\n1. THE CROSS BESIDE THE CONTOURS AND THE TWO FALLS')
show('all', use, [fe, fn, c, cross], ['fall east', 'fall north', 'contours', 'cross']); show('the fall to the east alone', use, [fe], ['fall east'])
show('sites of 5 in 100 or more', use & st, [fe, fn, c, cross], ['fall east', 'fall north', 'contours', 'cross'])
print('\n2. THE TWO FALLS BY LATITUDE AND BY COUNTRY (the contours and the cross in the fit)')
for lo_, hi_ in ((35, 45), (45, 48), (48, 51), (51, 54), (54, 72), (51, 72)): show(f'{lo_} to {hi_} north', use & (lat >= lo_) & (lat < hi_), [fe, fn, c, cross], ['fall east', 'fall north', '', ''])
for cn in so.COUNTRIES:
    k = use & (ctry == cn)
    if k.sum() >= 1500: show(cn, k, [fe, fn, c, cross], ['fall east', 'fall north', '', ''])
print('\n3. WITH EACH COUNTRY LEFT OUT IN TURN (fall east, fall north, cross)'); lo = []
for cn in so.COUNTRIES:
    k = use & (ctry != cn)
    if (use & (ctry == cn)).sum() >= 1500: lo.append(sg.coef(dn[k], np.column_stack([fe, fn, c, cross])[k], cell[k]))
lo = np.array(lo); print(f'   fall east {lo[:, 0].min():+.2f} to {lo[:, 0].max():+.2f}; fall north {lo[:, 1].min():+.2f} to {lo[:, 1].max():+.2f}; cross {lo[:, 3].min():+.2f} to {lo[:, 3].max():+.2f}')
