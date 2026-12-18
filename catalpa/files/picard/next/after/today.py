#!/usr/bin/env python3
"""AFTER-LOOK (after the follow-up's run and my checker's report 90, which did this first; made again here by my own
program). Delambre's Table V laid on TODAY'S surveyed places of the five stations that are in both (Brie, Clermont,
Coivrel, Sourdon, Amiens: the first study's data/today.tsv): the scale in metres to his toise and how far each of
his stations falls from today's steeple. And the angle at Sourdon between Coivrel and Amiens: Picard's three observed
angles, Delambre's azimuths, today's bearings."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/next/'); P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, H + 'src')
import geo, picard, delambre
S = delambre.table5(); A = delambre.table4(); T = picard.read_today(P0 + 'data/today.tsv'); XY = picard.plane(T)
M = {'C': 'brie', 'I': 'clermont', 'L': 'coivrel', 'N': 'sourdon', 'V': 'amiens'}
pairs = [((-S[st]['w'], -S[st]['s']), XY[k]) for k, st in M.items()]      # x east, y north, in toises
sc, turn, lf, al, pc, mc = picard.helmert(pairs)
print('Delambre\'s Table V laid on today\'s places of %s: %.6f m to his toise (%+.2f parts in 10,000 against 1.949036); turn %.4f degrees' % (' '.join(M), sc, (sc / 1.949036 - 1) * 1e4, turn))
for (k, st), z in zip(M.items(), lf): print('   %s %-10s his station falls %.1f m from today\'s steeple (%+.1f E, %+.1f N)  [%s]' % (k, S[st]['name'], abs(z), z.real, z.imag, T[k]['cls'] + ('*' if T[k]['flag'] else '')))
print('   root mean square %.2f m' % float(np.sqrt(np.mean(np.abs(lf) ** 2))))
# the tower of Montlhery: where today's tower stands in Delambre's frame, against his station "Montlheri" (a signal by the wall)
z = (complex(*XY['D']) - mc) / al + pc; st = S['montlheri']; d = z - complex(-st['w'], -st['s'])
db = abs(z - complex(-S['brie']['w'], -S['brie']['s'])); ds = abs(complex(-st['w'], -st['s']) - complex(-S['brie']['w'], -S['brie']['s']))
print('today\'s tower of Montlhery lies %.1f toises from his station "Montlheri"; from Brie the tower is %.1f toises and his station %.1f: %.1f further (he prints a reduction of +5.8)' % (abs(d), db, ds, db - ds))
print('\nTHE ANGLE AT SOURDON from Amiens round to Coivrel')
pic = 27 + 50 / 60 + 30 / 3600 + 67 + 21 / 60 + 40 / 3600 + 70 + 34 / 60 + 30 / 3600
de = (A[('sourdon', 'coivrel')] - A[('sourdon', 'amiens')]) % 360
aV = geo.vincenty(T['N']['lat'], T['N']['lon'], T['V']['lat'], T['V']['lon'])[1]; aL = geo.vincenty(T['N']['lat'], T['N']['lon'], T['L']['lat'], T['L']['lon'])[1]
td = (aV - aL) % 360; td = 360 - td if td > 180 else td      # the angle on the side where Picard took it
def f(x): return '%d d %d\' %.0f"' % (int(x), int(x * 60 % 60), x * 3600 % 60)
print('   Picard, three observed angles (RNL + TNR + TNV): %s; Delambre (Table IV): %s; today\'s survey: %s' % (f(pic), f(de), f(td)))
print('   Picard less Delambre %+.0f seconds (%.1f m at Amiens); Delambre less today %+.0f seconds' % ((pic - de) * 3600, abs(pic - de) * math.pi / 180 * 11126.4 * 1.949, (de - td) * 3600))
print('   Delambre\'s azimuth of Amiens from Sourdon: %.4f west of north; today\'s bearing: %.4f' % (180 - A[('sourdon', 'amiens')], 360 - aV))
