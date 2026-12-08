"""score11.py RUNS-FOLDER : the score of sheet 11 (expectations-11.md): where the weight is carried.  The runs of runs-F.txt wrote, for
every square of side one of the bin, the pressure on a level cut (the contacts' F_y times l_y, added up over the steps in which the bin
was running: within a quarter of a time unit of a disc's passing the hole), and the bottom's upward force along its length.
For each set and filling, as the mean of the runs with its error, the mean pressure in four places (squares by their middles; the hole's
middle is at 20, the bottom at 0):
  OVER THE HOLE   within 4 of the middle line, heights 1 to 5;
  THE INNER RING  4 to 8 from the hole's middle, outside the wedges (above the lines rising from the hole's edges at 30 degrees) and
                  outside the place called over the hole;
  THE OUTER RING  8 to 20 from it, outside the wedges;
  HIGH UP         heights 22 to 30, the bin's whole width;
and the bottom's force in three stretches on each side of the hole: within 4 of the hole's edge (the edge itself counted in), 4 to 8
from it, and beyond 8.
Each line is about the higher filling's figure over the lower's (4,000 discs over 2,000), with the error of that ratio from the runs'
scatter.  The sets F-HMN and F-W8 are printed and not scored.  A set counts with two runs or more at each filling."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MID = 20.0; T30 = math.tan(math.radians(30))
def fields(p):
    try: st = np.loadtxt(p + '.stress'); bo = np.loadtxt(p + '.bottom')
    except Exception: return None
    if len(st) < 100 or st[:, 6].sum() == 0: return None
    cx, cy, pyy = st[:, 0] + 0.5, st[:, 1] + 0.5, st[:, 6]; ax = np.abs(cx - MID); r = np.hypot(ax, cy); wedge = cy < (ax - 4) * T30
    hole = (ax < 4) & (cy > 1) & (cy < 5); reg = {'hole': hole, 'inner': (r >= 4) & (r < 8) & ~wedge & ~hole, 'outer': (r >= 8) & (r < 20) & ~wedge, 'high': (cy > 22) & (cy < 30)}
    out = {k: float(pyy[m].mean()) for k, m in reg.items()}; bx = bo[:, 0] + 0.5; d = np.abs(bx - MID) - 4.0; b = bo[:, 2]          # the hole's left edge is the point 16.0, which the program files under the place 16 to 17: so "near" begins one place inside the hole on each side (the right one holds nothing)
    out['b_near'] = float(b[(d > -1) & (d < 4)].sum()); out['b_mid'] = float(b[(d > 4) & (d < 8)].sum()); out['b_far'] = float(b[d > 8].sum()); out['b_all'] = float(b.sum()); return out
def one(cond):
    v = [fields(p[:-4]) for p in sorted(glob.glob(R + cond + '/s*.log')) if 'ended' in open(p).read()]; v = [x for x in v if x is not None]
    if len(v) < 2: return None
    return {k: (float(np.mean([x[k] for x in v])), float(np.std([x[k] for x in v], ddof=1) / math.sqrt(len(v)))) for k in v[0]}, len(v)
def ratio(lo, hi, k): return hi[k][0] / lo[k][0], (hi[k][0] / lo[k][0]) * math.hypot(lo[k][1] / lo[k][0], hi[k][1] / hi[k][0])
NAME = {'F-free': 'free rolling', 'F-stiff': 'rolling resisted everywhere', 'F-HMN': 'resisted in the wedges, the mouth and the inner ring', 'F-W8': 'resisted within 8 of the hole\'s middle'}
KEYS = (('hole', 'over the hole'), ('inner', 'the inner ring'), ('outer', 'the outer ring'), ('high', 'high up'), ('b_near', 'the bottom within 4 of the hole\'s edges'), ('b_mid', 'the bottom 4 to 8 from them'), ('b_far', 'the bottom beyond 8'), ('b_all', 'the whole bottom'))
Q = {}
for c in ('F-free', 'F-stiff', 'F-HMN', 'F-W8'):
    lo, hi = one(c + '-low'), one(c + '-high')
    if lo is None or hi is None: print('%-8s %-52s not enough runs' % (c, NAME[c])); Q[c] = None; continue
    Q[c] = {k: ratio(lo[0], hi[0], k) for k, _ in KEYS}; Q[c]['lo'] = lo[0]; Q[c]['hi'] = hi[0]
    print('%-8s %s (%d and %d runs)' % (c, NAME[c], lo[1], hi[1]))
    for k, what in KEYS: print('     %-40s 2,000 discs %8.2f +- %.2f; 4,000 discs %8.2f +- %.2f; the second over the first %.3f +- %.3f' % (what + ':', lo[0][k][0], lo[0][k][1], hi[0][k][0], hi[0][k][1], Q[c][k][0], Q[c][k][1]))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
def rline(k, c, key, th, above, text):
    q = Q[c]; line(k, text, '-' if q is None else 'times %.3f +- %.3f; %.1f errors from %.2f' % (q[key][0], q[key][1], abs(q[key][0] - th) / max(q[key][1], 1e-9), th), q is not None and ((q[key][0] > th) if above else (q[key][0] < th)), q is not None)
rline(1, 'F-free', 'hole', 1.25, True, 'free rolling: under twice the load the pressure over the hole is more than 1.25 times as great')
rline(2, 'F-stiff', 'hole', 1.15, False, 'rolling resisted: it is less than 1.15 times as great')
rline(3, 'F-free', 'high', 2.0, True, 'free rolling: high up (22 to 30) the pressure is more than twice as great')
rline(4, 'F-stiff', 'high', 2.0, True, 'rolling resisted: high up it is more than twice as great too (the load arrives)')
rline(5, 'F-free', 'inner', 1.3, True, 'free rolling: in the inner ring it is more than 1.3 times as great')
rline(6, 'F-stiff', 'inner', 1.25, False, 'rolling resisted: in the inner ring it is less than 1.25 times as great')
rline(7, 'F-stiff', 'outer', 1.3, True, 'rolling resisted: in the outer ring it is more than 1.3 times as great (the load is still there at 8 to 20 from the hole)')
rline(8, 'F-stiff', 'b_near', 1.5, True, 'rolling resisted: the bottom within 4 of the hole\'s edges carries more than 1.5 times as much')
ok = Q['F-free'] is not None and Q['F-stiff'] is not None
line(9, 'with 2,000 discs the pressure over the hole is lower where rolling is resisted than where the discs roll freely', '-' if not ok else 'resisted %.2f +- %.2f, free %.2f +- %.2f' % (Q['F-stiff']['lo']['hole'][0], Q['F-stiff']['lo']['hole'][1], Q['F-free']['lo']['hole'][0], Q['F-free']['lo']['hole'][1]), ok and Q['F-stiff']['lo']['hole'][0] < Q['F-free']['lo']['hole'][0], ok)
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
