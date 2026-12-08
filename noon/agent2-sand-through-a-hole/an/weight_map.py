"""weight_map.py RUNS-FOLDER : a look made AFTER sheet 11's score (no line of the sheet is about it): where the pressure on a level cut is,
row by row, in the four sets of runs-F11.txt.  From each run's file of squares (the sums over the steps in which the bin was running), the
mean over a set's four runs with the error of that mean, for 2,000 and 4,000 discs, and the second over the first:
  (a) over the hole: the squares within 4 of the middle line, by height (rows of one);
  (b) the same within 2 of the middle line;
  (c) along a level, by the distance from the middle line, at five heights;
  (d) the bottom's upward force by the distance from the middle line (both sides added);
  (e) the pressure across a level cut added over the whole width, against the weight of the discs above it (walls are smooth, so a level
      cut should carry the weight above it less what the falling discs do not press with).
Last come the lines that begin with FIG: the same figures, and the scorer's own eight for each set (its places, by its words), with seven
places of decimals, so that the write-up can round each once (a figure rounded from one that was already rounded can be off by one in
its last place: the checker found nine such)."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MID = 20.0
NAME = {'F-free': 'free rolling', 'F-stiff': 'rolling resisted everywhere', 'F-HMN': 'resisted in the wedges, the mouth and the inner ring', 'F-W8': 'resisted within 8 of the hole\'s middle'}
def load(c):
    S, B = [], []
    for p in sorted(glob.glob(R + c + '/s*.stress')):
        st = np.loadtxt(p); f = np.zeros((4, 64, 40))
        for k in range(4): f[k][st[:, 1].astype(int), st[:, 0].astype(int)] = st[:, 6 + k]
        S.append(f); B.append(np.loadtxt(p[:-7] + '.bottom')[:, 2])
    return np.array(S), np.array(B)
def ms(v): v = np.asarray(v, float); return v.mean(), v.std(ddof=1) / math.sqrt(len(v))
def rat(lo, hi): a, b = ms(lo), ms(hi); return (b[0] / a[0], (b[0] / a[0]) * math.hypot(a[1] / a[0], b[1] / b[0])) if a[0] > 0 and b[0] > 0 else (float('nan'), float('nan'))
D = {c: (load(c + '-low'), load(c + '-high')) for c in NAME}
cx = np.arange(40) + 0.5; ax = np.abs(cx - MID)
for half, title in ((4, '(a) OVER THE HOLE, within 4 of the middle line: the pressure on a level cut, by height'), (2, '(b) within 2 of the middle line')):
    print(title); m = ax < half
    for c in NAME:
        (lo, _), (hi, _) = D[c]; print('  %s (%s)' % (c, NAME[c])); print('     height     2,000 discs       4,000 discs     the second over the first')
        for y in list(range(0, 12)) + [13, 16, 20, 25, 30, 40]:
            a = lo[:, 0, y][:, m].mean(axis=1); b = hi[:, 0, y][:, m].mean(axis=1); q = rat(a, b)
            print('     %2d to %2d  %7.2f +- %.2f  %7.2f +- %.2f   %6.3f +- %.3f' % (y, y + 1, ms(a)[0], ms(a)[1], ms(b)[0], ms(b)[1], q[0], q[1]))
print('(c) ALONG A LEVEL: the pressure by the distance from the middle line (the two sides together), 2,000 discs | 4,000 discs | the second over the first')
bands = ((0, 2), (2, 4), (4, 6), (6, 8), (8, 12), (12, 16), (16, 20))
for c in NAME:
    (lo, _), (hi, _) = D[c]; print('  %s (%s)\n     height     ' % (c, NAME[c]) + ''.join('%-24s' % ('%d to %d from it' % b) for b in bands))
    for y in (0, 1, 2, 3, 5, 8, 12, 20):
        row = ''
        for b0, b1 in bands:
            m = (ax >= b0) & (ax < b1); a = lo[:, 0, y][:, m].mean(axis=1); b = hi[:, 0, y][:, m].mean(axis=1); row += '%6.1f |%6.1f | %-8s' % (ms(a)[0], ms(b)[0], '%.2f' % rat(a, b)[0])
        print('     %2d to %2d   %s' % (y, y + 1, row))
print('(d) THE BOTTOM\'S FORCE by the distance of the place from the middle line (both sides added; the hole reaches to 4): 2,000 | 4,000 | the second over the first')
for c in NAME:
    (_, lo), (_, hi) = D[c]; row = ''
    for b0, b1 in ((3, 4), (4, 5), (5, 6), (6, 8), (8, 12), (12, 16), (16, 20)):
        m = (ax >= b0) & (ax < b1); a = lo[:, m].sum(axis=1); b = hi[:, m].sum(axis=1); row += '  %d-%d: %6.0f |%6.0f | %.2f +- %.2f;' % (b0, b1, ms(a)[0], ms(b)[0], rat(a, b)[0], rat(a, b)[1])
    print('  %-8s%s' % (c, row))
print('(e) THE WHOLE WIDTH: the pressure on a level cut added across the bin, and the part of it that lies within 4 of the middle line')
for c in NAME:
    (lo, _), (hi, _) = D[c]; print('  %s' % c)
    for y in (1, 2, 3, 5, 8, 12, 20, 26):
        a = lo[:, 0, y].sum(axis=1); b = hi[:, 0, y].sum(axis=1); ah = lo[:, 0, y][:, ax < 4].sum(axis=1); bh = hi[:, 0, y][:, ax < 4].sum(axis=1)
        print('     %2d to %2d  across the bin %7.0f | %7.0f (times %.2f); within 4 of the middle %6.1f | %6.1f; that part in 100: %4.1f | %4.1f' % (y, y + 1, ms(a)[0], ms(b)[0], rat(a, b)[0], ms(ah)[0], ms(bh)[0], 100 * ms(ah)[0] / ms(a)[0], 100 * ms(bh)[0] / ms(b)[0]))
T30 = math.tan(math.radians(30)); CX, CY = np.meshgrid(np.arange(40) + 0.5, np.arange(64) + 0.5); AX = np.abs(CX - MID); RR = np.hypot(AX, CY); WEDGE = CY < (AX - 4) * T30
HOLE = (AX < 4) & (CY > 1) & (CY < 5); REG = {'hole': HOLE, 'inner': (RR >= 4) & (RR < 8) & ~WEDGE & ~HOLE, 'outer': (RR >= 8) & (RR < 20) & ~WEDGE, 'high': (CY > 22) & (CY < 30)}
dd = np.abs(np.arange(40) + 0.5 - MID) - 4.0; BREG = {'b_near': (dd > -1) & (dd < 4), 'b_mid': (dd > 4) & (dd < 8), 'b_far': dd > 8, 'b_all': dd > -99}
def fig(kind, c, key, a, b):
    ma, mb = ms(a), ms(b); r = mb[0] / ma[0]; e = r * math.hypot(ma[1] / ma[0], mb[1] / mb[0]) if ma[0] > 0 and mb[0] > 0 else float('nan')
    print('FIG %s %s %s %.7f %.7f %.7f %.7f %.7f %.7f' % (kind, c, key, ma[0], ma[1], mb[0], mb[1], r, e))
for c in NAME:
    (lo, blo), (hi, bhi) = D[c]
    for k, m in REG.items(): fig('scorer', c, k, lo[:, 0][:, m].mean(axis=1), hi[:, 0][:, m].mean(axis=1))
    for k, m in BREG.items(): fig('scorer', c, k, blo[:, m].sum(axis=1), bhi[:, m].sum(axis=1))
    for half, kind in ((2, 'stream2'), (4, 'stream4')):
        for y in range(0, 12): fig(kind, c, 'y%d' % y, lo[:, 0, y][:, ax < half].mean(axis=1), hi[:, 0, y][:, ax < half].mean(axis=1))
    for y in (1, 26): fig('share', c, 'y%d' % y, 100 * lo[:, 0, y][:, ax < 4].sum(axis=1) / lo[:, 0, y].sum(axis=1), 100 * hi[:, 0, y][:, ax < 4].sum(axis=1) / hi[:, 0, y].sum(axis=1))
