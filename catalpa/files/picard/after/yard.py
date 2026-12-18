#!/usr/bin/env python3
"""AFTER-LOOK: the yardstick for "where his network puts a landmark". (a) In made-up worlds with nothing wrong (the
sealed worlds 'nothing', 'gapH', 'gapQ'; 40 seeds), V and each other landmark are left out and found from the rest:
how far from the truth? (b) In the real data: each landmark found from the others WITHOUT Amiens in the fit, R (the
northern church of Montdidier) among them."""
import os, sys, math, io, contextlib
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard, worlds
R0 = net.rough(H + 'data/rough-places.tsv')


def nets(folder):
    blocks, _ = SC.read(folder); allobs = net.observed(blocks); base = net.printed_base(blocks); N = {}
    for name, drop in picard.DROP.items():
        obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
        N[name] = net.solve(obs, net.start_from(R0), base)[0]
    return N


def find(P, XY, ks, st):
    sc, turn, lf, al, pc, mc = picard.helmert([(P[k], XY[k]) for k in ks])
    z = mc + al * (complex(P[st][0], P[st][1]) - pc); return np.array([z.real, z.imag]) - XY[st]


print('(a) MADE-UP WORLDS: a landmark left out and found from the other seven: distance from its true place of today, metres')
for w, true_net in (('nothing', 'Q'), ('gapH', 'Q'), ('gapQ', 'H')):
    D = {k: [] for k in 'CDILNSVZ'}
    for seed in range(1, 41):
        folder = H + 'after/scratch-world'
        with contextlib.redirect_stdout(io.StringIO()): worlds.make(w, seed, folder)
        T = picard.read_today(folder + '/today.tsv'); XY = picard.plane(T); P = nets(folder + '/data')[true_net]
        for k in D: D[k].append(float(np.hypot(*find(P, XY, [x for x in sorted(T) if x != k], k))))
    print('   world %-8s (the true route\'s network): ' % w + '  '.join('%s middle %.1f largest %.1f' % (k, sorted(v)[len(v) // 2], max(v)) for k, v in D.items()))
import shutil; shutil.rmtree(H + 'after/scratch-world', ignore_errors=True)

print('\n(b) THE REAL DATA, Amiens kept out of every fit; R = the northern church of Montdidier (his place less today\'s: m east, north, size)')
T = picard.read_today(H + 'data/today.tsv'); BN = picard.read_today(H + 'data/beside-north.tsv'); T['R'] = BN['R']; XY = picard.plane(T); N = nets(H + 'data/p1671')
others = [k for k in sorted(T) if k != 'V']
for k in others + ['V']:
    ks = [x for x in others if x != k]
    print('   %s %s%s  ' % (k, T[k]['cls'], '*' if T[k]['flag'] else ' ') + '   '.join('%s: %+6.1f E %+6.1f N (%5.1f)' % ((n,) + tuple(find(P, XY, ks, k)) + (float(np.hypot(*find(P, XY, ks, k))),)) for n, P in N.items()))
print('   the same with the flagged landmarks out of the fits too (fitted to C D Z L R, the one sought left out):')
un = ['C', 'D', 'Z', 'L', 'R']
for k in ['C', 'D', 'Z', 'L', 'R', 'I', 'N', 'S', 'V']:
    ks = [x for x in un if x != k]
    print('   %s  ' % k + '   '.join('%s: %+6.1f E %+6.1f N (%5.1f)' % ((n,) + tuple(find(P, XY, ks, k)) + (float(np.hypot(*find(P, XY, ks, k))),)) for n, P in N.items()))
