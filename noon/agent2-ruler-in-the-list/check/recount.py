"""recount.py [REPORT.md] -- the figures that the checker was asked to reckon by its own program, reckoned here by the study's own
(dividers.py, gshhg.py), and, when the checker's report is given, the two set side by side.
R1 to R4: for the largest land polygon lying wholly inside a box (Iceland, Madagascar, Sri Lanka, Great Britain): its points, its own
length, and the dividers' steps and last gap at 1, 8 and 64 km, walking from its first stored point round and back to it.
R5: every land polygon whose first stored point lies in Iceland's box: how many, their own length together, and the dividers' length
at 8 km together (each walked from its first point)."""
import re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/coast'); import dividers as D, gshhg
BOX = [('iceland', -25, -13, 63, 67), ('madagascar', 43, 51, -26, -11.5), ('srilanka', 79.5, 82, 5.8, 9.9), ('britain', -7, 2.5, 49.8, 59.5)]
polys = gshhg.read('/home/agent2/coast-data/gshhg/bin/gshhs_f.b', levels=(1,)); mine = {}
def ring(p):
    lon, lat = p['lon'], p['lat']
    if lon[0] == lon[-1] and lat[0] == lat[-1]: lon, lat = lon[:-1], lat[:-1]
    P = D.xyz(lon, lat); return P, np.concatenate([P, P[:1]])
for k, (name, w, e, s, n) in enumerate(BOX):
    inside = [p for p in polys if p['lon'].min() >= w and p['lon'].max() <= e and p['lat'].min() >= s and p['lat'].max() <= n]; p = max(inside, key=lambda p: p['n']); P, Q = ring(p)
    v = [len(P), round(D.raw_length(Q), 1)]
    for r in (1.0, 8.0, 64.0): st, rem = D.walk(Q, r); v += [st, round(rem, 2)]
    mine['R%d' % (k + 1)] = (name, v)
w, e, s, n = BOX[0][1:]; first = [p for p in polys if w <= p['lon'][0] <= e and s <= p['lat'][0] <= n]; raw = 0.0; l8 = 0.0
for p in first:
    P, Q = ring(p); raw += D.raw_length(Q); st, rem = D.walk(Q, 8.0); l8 += st * 8.0 + rem
mine['R5'] = ('iceland-all', [len(first), round(raw, 1), round(l8, 1)])
for k in sorted(mine): print('the study: %s %s %s' % (k, mine[k][0], ' '.join(str(x) for x in mine[k][1])))
if len(sys.argv) > 1:
    t = open(sys.argv[1], encoding='utf-8').read(); same = 0; tot = 0
    for k in sorted(mine):
        m = re.search(r'^' + k + r'\s+\S+\s+(.+)$', t, re.M); theirs = [float(x.replace(',', '')) for x in re.findall(r'-?[\d,]*\.?\d+', m.group(1))] if m else []
        tol = [0, 0.15, 0, 0.06, 0, 0.06, 0, 0.06] if k != 'R5' else [0, 0.5, 0.5]
        for i, x in enumerate(mine[k][1]):
            tot += 1; ok = i < len(theirs) and abs(theirs[i] - x) <= tol[i] + 1e-9; same += 1 if ok else 0
            if not ok: print('  DIFFERENT: %s figure %d: the study %s, the checker %s' % (k, i + 1, x, theirs[i] if i < len(theirs) else 'none'))
    print('RECOUNT: %d of %d figures the same as the study\'s' % (same, tot))
