#!/usr/bin/env python3
"""AFTER-LOOK (after the sealed run and after my checker's report 89, which did these first; made again here by my own
program). (1) His V's offset from the spire, split along the ray from Sourdon and across it. (2) The lines between
landmarks against THREE southern yardsticks: the fit to C D Z; the middle of the three printed southern sides; and
Cassini de Thury's figures of 1740 (his base "rapportee a nos mesures" 5657 toises 2 pieds 8 pouces for 5663; Brie-
Montlhery 13108,32 toises for Picard's 13121,60) times the later toise of 1.949036 m."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard
T = picard.read_today(H + 'data/today.tsv'); BN = picard.read_today(H + 'data/beside-north.tsv'); T['R'] = BN['R']; XY = picard.plane(T)
blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
NETS = {}
for name, drop in picard.DROP.items():
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
    NETS[name] = net.solve(obs, net.start_from(R0), base)[0]
print('1. HIS V FROM THE SPIRE: along the ray from his own N (beyond the spire +), across it (to the left, west, +), metres')
for sn, ks in (('C D Z L R', 'CDZLR'), ('all but Amiens', 'CDILNRSZ'), ('C D Z L', 'CDZL'), ('the run\'s seven others', 'CDILNSZ')):
    for name, P in NETS.items():
        sc, turn, lf, al, pc, mc = picard.helmert([(P[k], XY[k]) for k in ks])
        M = {k: (mc + al * (complex(P[k][0], P[k][1]) - pc)) for k in ('N', 'V')}
        ray = (complex(*XY['V']) - M['N']); u = ray / abs(ray); d = M['V'] - complex(*XY['V'])
        along = (d * u.conjugate()).real; across = (d * u.conjugate()).imag   # x east, y north: a positive turn is to the LEFT of the ray (west here)
        print('   fitted to %-22s %-3s  along %+6.1f   across %+6.1f (%.1f\')   size %.1f' % (sn, name, along, across, across / abs(ray) * 180 / math.pi * 60, abs(d)))
S = picard.sides_printed(blocks)
y_fit = picard.helmert([(NETS['ALL'][k], XY[k]) for k in 'CDZ'])[0]
y_sides = picard.med([float(np.hypot(*(XY[a] - XY[b]))) / S[frozenset((a, b))][-1][1] for a, b in (('C', 'D'), ('D', 'S'), ('D', 'Z'))])
c_base = (5657 + 2 / 6 + 8 / 72) / 5663 * 1.949036; c_side = 13108.32 / 13121.5 * 1.949036
print('\n2. THE SOUTHERN YARDSTICKS, metres to his toise: the fit to C D Z %.5f; the middle of his three printed southern sides %.5f;' % (y_fit, y_sides))
print('   Cassini 1740 by the base dug up %.5f, by the side Brie-Montlhery %.5f (each times 1.949036)' % (c_base, c_side))
print('   and Cassini\'s own Brie-Montlhery in today\'s metres: %.2f m / 13108.32 = %.5f m to his toise (the later toise 1.949036: %+.1f parts in 10,000)' % (float(np.hypot(*(XY['C'] - XY['D']))), float(np.hypot(*(XY['C'] - XY['D']))) / 13108.32, (float(np.hypot(*(XY['C'] - XY['D']))) / 13108.32 / 1.949036 - 1) * 1e4))
LINES = [('C', 'I'), ('D', 'I'), ('C', 'L'), ('D', 'L'), ('Z', 'L'), ('C', 'R'), ('D', 'R'), ('I', 'L'), ('I', 'R'), ('L', 'R'), ('I', 'N'), ('L', 'N'), ('R', 'N')]
print('   line      km    against the fit: Q     H   | against the sides\' middle: Q     H   | against Cassini\'s base: Q     H     (parts in 10,000; - his line too long)')
cnt = {k: [0, 0] for k in ('fit', 'sides', 'cassini')}
for a, b in LINES:
    d = float(np.hypot(*(XY[a] - XY[b]))); r = {}
    for n in ('Q', 'H'): r[n] = d / float(np.hypot(*(NETS[n][a] - NETS[n][b])))
    row = []
    for key, y in (('fit', y_fit), ('sides', y_sides), ('cassini', c_base)):
        q, h = (r['Q'] / y - 1) * 1e4, (r['H'] / y - 1) * 1e4; row += [q, h]; cnt[key][0 if abs(q) < abs(h) else 1] += 1
    print('   %s-%s  %6.1f               %+5.1f %+5.1f |                         %+5.1f %+5.1f |                      %+5.1f %+5.1f' % ((a, b, d / 1000) + tuple(row)))
print('   nearer nought of the %d lines: against the fit Q %d, H %d; against the sides\' middle Q %d, H %d; against Cassini\'s base Q %d, H %d' % (len(LINES), cnt['fit'][0], cnt['fit'][1], cnt['sides'][0], cnt['sides'][1], cnt['cassini'][0], cnt['cassini'][1]))
print('\n3. HIS OWN PRINTED NORTHERN SIDES against the three yardsticks (parts in 10,000)')
for a, b in (('I', 'L'), ('I', 'N'), ('L', 'N'), ('N', 'V')):
    sc = float(np.hypot(*(XY[a] - XY[b]))) / S[frozenset((a, b))][-1][1]
    print('   %s%s %.5f: %+5.1f %+5.1f %+5.1f' % (a, b, sc, (sc / y_fit - 1) * 1e4, (sc / y_sides - 1) * 1e4, (sc / c_base - 1) * 1e4))
