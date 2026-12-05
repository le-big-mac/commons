# After-look 6: three small things the blind reader of the draft asked for.   look6.py > look6.out
#   1. the square that stands furthest from the line in the first picture: how many of its churches lie near east
#   2. why the dots of that picture lie flatter than the dashed line: lots of the same sizes dealt without regard to ground
#   3. where the steepest sites are
import sys, os, io, contextlib, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); src = open(D + 'ground/after/look3.py', encoding='utf-8').read(); head = src[:src.index("print('\\n1. THE SEALED LINES")]; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): exec(head)
usq, sqi = np.unique(sq, return_inverse=True); nf = g >= sg.NOTFLAT; e30 = (az >= 60) & (az < 120); print(f'all {n} outlines: within 30 degrees of east {e30.mean():.3f} (chance 0.333)')
print('\n1. THE FOUR SQUARES FURTHEST FROM THE LINE (level-site offset, sloping-site offset; share within 30 degrees of east on each kind of site)'); rowsq = []
for i in range(len(usq)):
    kq = sqi == i; a_, b_ = kq & fl, kq & nf
    if a_.sum() >= 80 and b_.sum() >= 80:
        oa, ob = ostat.offset_plain(az[a_])[0], ostat.offset_plain(az[b_])[0]
        if not (math.isnan(oa) or math.isnan(ob)): rowsq.append((abs(oa - ob), oa, ob, int(a_.sum()), int(b_.sum()), float(e30[a_].mean()), float(e30[b_].mean()), int(np.floor(lat[kq][0])), int(np.floor(lon[kq][0])), az[kq], int(a_.sum()), int(b_.sum())))
assert len(rowsq) == 186
for d_, oa, ob, na_, nb_, ea, eb, la_, lo_, _, _, _ in sorted(rowsq, key=lambda v: -v[0])[:4]: print(f'   the square at {la_} north, {lo_} east: level {oa:+.1f} on {na_} sites ({ea:.2f} within 30 degrees of east), sloping {ob:+.1f} on {nb_} ({eb:.2f})')
xs = np.array([r[1] for r in rowsq]); ys = np.array([r[2] for r in rowsq]); sl = np.polyfit(xs, ys, 1)[0]; print(f'\n2. THE 186 DOTS: s.d. of the level-site offsets {xs.std():.2f}, of the sloping-site offsets {ys.std():.2f}; the straight line of sloping on level has a slope of {sl:.2f}; middle count of level sites in a square {int(np.median([r[3] for r in rowsq]))}, of sloping sites {int(np.median([r[4] for r in rowsq]))}')
rng = np.random.default_rng(20261205); sa = []; sb = []; ss = []
for _ in range(40):
    x2 = []; y2 = []
    for r in rowsq:
        pm = rng.permutation(len(r[9])); oa, ob = ostat.offset_plain(r[9][pm[:r[10]]])[0], ostat.offset_plain(r[9][pm[r[10]:r[10] + r[11]]])[0]
        if not (math.isnan(oa) or math.isnan(ob)): x2.append(oa); y2.append(ob)
    x2 = np.array(x2); y2 = np.array(y2); sa.append(x2.std()); sb.append(y2.std()); ss.append(np.polyfit(x2, y2, 1)[0])
print(f'   two lots of the same sizes dealt from each square without regard to ground, 40 times: s.d. of the first lot\'s offsets {np.mean(sa):.2f}, of the second\'s {np.mean(sb):.2f}; slope of the second on the first {np.mean(ss):.2f} ({np.min(ss):.2f} to {np.max(ss):.2f})')
print('   so a slope below 1 and a wider spread on the level side are what lots of these sizes give by themselves' if abs(np.mean(ss) - sl) < 0.15 else '   the dealt lots do not give the picture\'s slope: the level and sloping sites differ in more than their numbers')
print('\n3. THE SITES OF 40 IN 100 OR MORE'); k = g >= 0.40; print(f'   {int(k.sum())} sites: ' + ', '.join(f'{cn} {m}' for cn, m in collections.Counter(ctry[k]).most_common(8)))
print('\n4. THE FALL TO THE EAST BY THE DIRECTION OF THE SITE\'S FALL, eastward and westward halves apart (mean axis less the square\'s mean; no fit)')
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dmm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]; r_ = dmm(dn[use]); fe100 = -100 * gx[use]
print(f'   all ground that falls to the east by 2 in 100 or more: {int((fe100 >= 2).sum())} outlines, mean axis {r_[fe100 >= 2].mean():+.2f}; of them as steep as 10 in 100: {(fe100 >= 10).sum() / (fe100 >= 2).sum():.2f}; all that falls to the west by 2 or more: {int((fe100 <= -2).sum())} outlines, mean axis {r_[fe100 <= -2].mean():+.2f}')
print('\n5. THE SEALED FIT (contours and the eastern shift) IN THREE COUNTRIES, with ranges by squares drawn again; the figure for all is -0.150 (-0.209 to -0.095)')
for cn in ('france', 'great-britain', 'poland'): show(cn, use & (ctry == cn), [c, sE], ['', 'east'])
