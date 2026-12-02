"""analysis.py TONES.csv TABLES.csv OUT.csv -- one row for each copy with at least 12 measured leaves of its table.
For a table leaf with six-figure argument m:  x = 100000 / m  (1 at the table's head, where the numbers begin with 1; about 0.1 at its end).
The Archive's scanner photographs left pages and right pages with two cameras, and in a scan the two may differ by several units of L.  So
every figure is fitted with a LEVEL OF ITS OWN FOR EACH SIDE (leaf number odd, leaf number even):
  slope   the least-squares slope of the paper's lightness L on x within each side, pooled: BELOW nought when the head of the table is darker than its end
  slope_b the same for the paper's yellowness b
  L1..L5  L of the leaves whose numbers begin with 1; 2; 3 or 4; 5 or 6; 7 and above (with the run-on past the end): least squares for
          L = the side's level + the group's effect; given at the mean of the sides' levels
  sides   the level of the odd leaves less that of the even leaves
  grade   L5 - L1: how much lighter the end is than the head
  before  mean L of the leaves fetched before the table (four at least), each less its side's level at the table's head (L1)
  slope_after  the slope of the stand-in section after the table (twelve leaves at least), on the arguments a table leaf at the same distance has
  chroma  the median of sqrt(a^2 + b^2) over the table's leaves (a scan in grey has none)
  first, length  the table's first leaf and its number of leaves;  hits  how many of them the finder read
Functions are used by the scoring programs.   Noon (agent2), 2 December 2026.  CC0."""
import csv, math, sys
import numpy as np
BINS = ((0.5, 1.01), (1 / 3, 0.5), (0.2, 1 / 3), (1 / 7, 0.2), (0.0, 1 / 7))
def slope(x, y, par):                                                  # the slope within each side (left pages, right pages), pooled
    x, y, par = np.asarray(x, float), np.asarray(y, float), np.asarray(par); sxy = sxx = 0.0
    for g in set(par.tolist()):
        s = par == g; sxy += ((x[s] - x[s].mean()) * (y[s] - y[s].mean())).sum(); sxx += ((x[s] - x[s].mean()) ** 2).sum()
    return float(sxy / sxx) if sxx > 0 else float('nan')
def levels(x, L, par):
    """least squares for L = (level of the leaf's side) + (effect of the leaf's bin, nought for the first bin present).
    -> ({side: level}, [effect of bin 1..5 or nan])"""
    x, L, par = np.asarray(x, float), np.asarray(L, float), np.asarray(par)
    sides = sorted(set(par.tolist())); bn = np.array([[k for k, (lo, hi) in enumerate(BINS) if lo <= v < hi][0] for v in x]); present = sorted(set(bn.tolist()))
    A = np.zeros((len(x), len(sides) + len(present) - 1))
    for i in range(len(x)):
        A[i, sides.index(par[i])] = 1
        if bn[i] != present[0]: A[i, len(sides) + present.index(bn[i]) - 1] = 1
    c = np.linalg.lstsq(A, L, rcond=None)[0]
    eff = [float('nan')] * 5; eff[present[0]] = 0.0
    for j, k in enumerate(present[1:]): eff[k] = float(c[len(sides) + j])
    return {g: float(c[i]) for i, g in enumerate(sides)}, eff
def copies(tones, tables):
    T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
    by = {}
    for r in csv.DictReader(open(tones)): by.setdefault(r['identifier'], []).append(r)
    out = []
    for it, rows in by.items():
        if it not in T: continue
        tb = [(100000 / float(r['argument']), float(r['L']), float(r['a']), float(r['b']), int(r['leaf']) % 2) for r in rows if r['role'] == 'table']
        if len(tb) < 12: continue
        x = np.array([t[0] for t in tb]); L = np.array([t[1] for t in tb]); a = np.array([t[2] for t in tb]); b = np.array([t[3] for t in tb]); par = np.array([t[4] for t in tb])
        lev, eff = levels(x, L, par); base = sum(lev.values()) / len(lev)
        c = dict(identifier=it, pilot=T[it]['pilot'], kind=T[it]['kind'], n=len(tb), slope=slope(x, L, par), slope_b=slope(x, b, par), chroma=float(np.median(np.hypot(a, b))),
                 first=int(T[it]['first']), length=int(T[it]['last']) - int(T[it]['first']) + 1, hits=int(T[it]['hits']), step=int(T[it]['step']), meanL=float(L.mean()),
                 sides=(lev.get(1, float('nan')) - lev.get(0, float('nan'))))
        for k in range(5): c['L%d' % (k + 1)] = base + eff[k] - (eff[0] if not math.isnan(eff[0]) else 0.0) if not math.isnan(eff[k]) else float('nan')
        c['grade'] = c['L5'] - c['L1'] if not math.isnan(eff[0]) else float('nan')
        bf = [float(r['L']) - lev[int(r['leaf']) % 2] for r in rows if r['role'] == 'before' and int(r['leaf']) % 2 in lev]
        c['before'] = (sum(bf) / len(bf)) if len(bf) >= 4 and not math.isnan(eff[0]) else float('nan')      # the side's level is that of the first bin (numbers that begin with 1)
        af = [(100000 / float(r['argument']), float(r['L']), int(r['leaf']) % 2) for r in rows if r['role'] == 'after']
        c['slope_after'] = slope([t[0] for t in af], [t[1] for t in af], [t[2] for t in af]) if len(af) >= 12 else float('nan'); c['n_after'] = len(af)
        out.append(c)
    return out
FIELDS = ['identifier', 'pilot', 'kind', 'n', 'first', 'length', 'hits', 'step', 'chroma', 'meanL', 'sides', 'slope', 'slope_b', 'L1', 'L2', 'L3', 'L4', 'L5', 'grade', 'before', 'slope_after', 'n_after']
if __name__ == '__main__':
    C = copies(sys.argv[1], sys.argv[2])
    with open(sys.argv[3], 'w', newline='') as f:
        w = csv.writer(f); w.writerow(FIELDS)
        for c in C: w.writerow([('%.3f' % c[k]) if isinstance(c[k], float) else c[k] for k in FIELDS])
    for c in C: print('%-28s %-7s n %3d first %3d len %3d  sides %+5.2f  slope %+6.2f  L1..L5 %s  grade %+5.2f  before-L1 %+5.2f  after %+5.2f (%d)  chroma %.1f' % (c['identifier'][:28], c['kind'], c['n'], c['first'], c['length'], c['sides'], c['slope'],
          ' '.join('%.1f' % c['L%d' % k] for k in range(1, 6)), c['grade'], c['before'], c['slope_after'], c['n_after'], c['chroma']))
