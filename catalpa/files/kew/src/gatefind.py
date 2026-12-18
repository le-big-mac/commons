#!/usr/bin/env python3
"""gatefind.py: why the gate failed.  His nine printed sums for gamma Draconis (p. 629) against the sums of his printed equations (pp. 626-628)
as typed.  Tried, one at a time and two together: (a) one equation's n set to the table's B.-R. (less what the neighbours take off for the
star's own motion); (b) the weights of two neighbouring equations changed over; (c) one equation's n with its sign turned.  The misfit is
the largest of the nine differences.  Nothing here uses today's reckoning.  Writes out/gatefind.out."""
import os, sys, itertools
sys.dont_write_bytecode = True
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
HIS = dict(aa=70.250, ab=-16.976, ac=-24.698, bb=31.070, bc=3.078, cc=34.460, an=11.041, bn=-4.334, cn=-1.465, nn=25.9789)
T1, EQ = kew.load(mend=False); g = [dict(r) for r in EQ if r['star'] == 'G']; tg = [r for r in T1 if r['star'] == 'G']; assert len(g) == len(tg) == 92
def sums(rows):
    S = lambda p, q: sum(r['w'] * (r[p] if p != 'a' else 1.0) * (r[q] if q != 'a' else 1.0) for r in rows if r['w'] > 0)
    return {k: S(k[0], k[1]) for k in HIS}
def misfit(rows):
    s = sums(rows); return max(abs(s[k] - HIS[k]) for k in HIS), s
def name(i): return '%d %d %d' % (g[i]['y'], g[i]['m'], g[i]['d'])
changes = []
for i in range(92):
    if abs(g[i]['n'] - tg[i]['br']) > 0.045: changes.append(('n of %s from %+.2f to the table\'s %+.2f less 0.01' % (name(i), g[i]['n'], tg[i]['br']), [(i, 'n', tg[i]['br'] - 0.01)]))
    changes.append(('sign of n turned at %s (%+.2f)' % (name(i), g[i]['n']), [(i, 'n', -g[i]['n'])]))
    if i + 1 < 92 and g[i]['w'] != g[i + 1]['w']: changes.append(('weights of %s (%.2f) and %s (%.2f) changed over' % (name(i), g[i]['w'], name(i + 1), g[i + 1]['w']), [(i, 'w', g[i + 1]['w']), (i + 1, 'w', g[i]['w'])]))
def apply(chs):
    rows = [dict(r) for r in g]
    for ch in chs:
        for i, k, v in ch[1]: rows[i][k] = v
    return rows
out = []; P = out.append
m0, s0 = misfit(g)
P('his sums:            ' + ' '.join('[%s] %8.3f' % (k, HIS[k]) for k in HIS))
P('the typed equations: ' + ' '.join('[%s] %8.3f' % (k, s0[k]) for k in HIS) + '   largest difference %.3f' % m0)
one = sorted((misfit(apply([c]))[0], c[0]) for c in changes)
P('ONE change (%d tried): the five best' % len(changes))
for m, nm in one[:5]: P('   largest difference %.3f   %s' % (m, nm))
two = sorted(((misfit(apply([c1, c2]))[0], c1[0] + ' AND ' + c2[0]) for c1, c2 in itertools.combinations(changes, 2)), key=lambda x: x[0])
P('TWO changes together (%d pairs tried): the five best' % len(two))
for m, nm in two[:5]: P('   largest difference %.3f   %s' % (m, nm))
P('pairs that bring every sum within 0.02 of his: %d; within 0.05: %d; within 0.10: %d' % (sum(1 for m, _ in two if m <= 0.02), sum(1 for m, _ in two if m <= 0.05), sum(1 for m, _ in two if m <= 0.10)))
best = [c for c in itertools.combinations(changes, 2) if c[0][0] + ' AND ' + c[1][0] == two[0][1]][0]
mb, sb = misfit(apply(list(best)))
P('with the best pair:  ' + ' '.join('[%s] %8.3f' % (k, sb[k]) for k in HIS) + '   largest difference %.3f' % mb)
P('differences from his: ' + ' '.join('[%s] %+.3f' % (k, sb[k] - HIS[k]) for k in HIS))
open(kew.HH + 'out/gatefind.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
