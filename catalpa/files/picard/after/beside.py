#!/usr/bin/env python3
"""AFTER-LOOK (after the sealed run; nothing here was forecast). The landmarks left out of the sealed run:
R (Saint-Pierre of Montdidier: the survey's layer and the encyclopedia name different churches) and P (Montmartre:
today's steeple is of 1900-05). Where does each of his networks, fitted to landmarks of the sealed run, put R and P on
today's map, and how far is that from each candidate? And the same for each landmark of the sealed run when it is
left out of the fit itself (the yardstick: how well the method finds a landmark that is surely his)."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard

T = picard.read_today(H + 'data/today.tsv'); XY = picard.plane(T)
BN = picard.read_today(H + 'data/beside-north.tsv'); BS = picard.read_today(H + 'data/beside-south.tsv')
cand = {'R northern church (the layer\'s Saint-Pierre; geodetic sheet)': ('R', BN['R']), 'R southern church (the encyclopedia\'s Saint-Pierre)': ('R', BS['R']), 'P steeple of 1900-05 at Saint-Pierre de Montmartre': ('P', BN['P'])}
blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
NETS = {}
for name, drop in picard.DROP.items():
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
    NETS[name] = net.solve(obs, net.start_from(R0), base)[0]


def predict(P, ks, st):
    sc, turn, lf, al, pc, mc = picard.helmert([(P[k], XY[k]) for k in ks])
    z = mc + al * (complex(P[st][0], P[st][1]) - pc); return np.array([z.real, z.imag])


for sn, ks in (('the eight of the sealed run', 'CDILNSVZ'), ('the unflagged five (C D Z L V)', 'CDZLV'), ('the unflagged without Amiens (C D Z L)', 'CDZL')):
    print('\nFITTED TO %s' % sn)
    for cn, (st, t) in cand.items():
        xy = np.array(geo.tm(t['lat'], t['lon'], picard.LON0))
        print('   %-62s ' % cn + '   '.join('%s: %+6.1f E %+6.1f N (%5.1f m)' % ((name,) + tuple(predict(P, ks, st) - xy) + (float(np.hypot(*(predict(P, ks, st) - xy))),)) for name, P in NETS.items()))
print('\nTHE YARDSTICK: EACH LANDMARK OF THE SEALED RUN LEFT OUT AND FOUND FROM THE OTHER SEVEN (his place less today\'s, metres east and north)')
for k in sorted(T):
    ks = [x for x in sorted(T) if x != k]
    print('   %s %s%s   ' % (k, T[k]['cls'], '*' if T[k]['flag'] else ' ') + '   '.join('%s: %+6.1f E %+6.1f N (%5.1f m)' % ((name,) + tuple(predict(P, ks, k) - XY[k]) + (float(np.hypot(*(predict(P, ks, k) - XY[k]))),)) for name, P in NETS.items()))
