#!/usr/bin/env python3
"""AFTER-LOOK: his two observed bearings by the pole star, held to the bearing of the same line IN HIS OWN NETWORK once
the network is laid on today's map by the other landmarks (Amiens kept out of the fit). This needs neither today's
place of Amiens nor of Sourdon: it asks whether his sky's north and his triangles agree.
 at Mareuil (1669): the line G-I runs 1 d 9' west of north;   at Sourdon (1670): the line N-V runs 18 d 55' west of north."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard
T = picard.read_today(H + 'data/today.tsv'); BN = picard.read_today(H + 'data/beside-north.tsv'); T['R'] = BN['R']; XY = picard.plane(T)
blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
HIS = {('G', 'I'): 1 + 9 / 60, ('N', 'V'): 18 + 55 / 60}
# the plane's north against true north at a place: the convergence of meridians, (lon - lon0) sin(lat), tiny here
def conv(x, y):
    lat = 48.0 + (y - geo.meridian(48.0)) / 111200.0; lon = picard.LON0 + x / (111200.0 * math.cos(math.radians(lat)))
    return (lon - picard.LON0) * math.sin(math.radians(lat))
print('fit                         network   G-I west of north   his 1d09\' less it   N-V west of north   his 18d55\' less it')
for sn, ks in (('C D Z L R (unflagged)', 'CDZLR'), ('all but Amiens', 'CDILNRSZ'), ('all nine, Amiens as the spire', 'CDILNRSVZ')):
    for name, drop in picard.DROP.items():
        obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
        P = net.solve(obs, net.start_from(R0), base)[0]
        sc, turn, lf, al, pc, mc = picard.helmert([(P[k], XY[k]) for k in ks])
        M = {k: (mc + al * (complex(P[k][0], P[k][1]) - pc)) for k in P}
        row = []
        for (a, b), his in HIS.items():
            d = M[b] - M[a]; grid = math.degrees(math.atan2(d.real, d.imag)); true = grid + conv(M[a].real, M[a].imag); west = -true
            row.append((west, (his - west) * 60))
        print('%-28s %-3s      %8.4f            %+6.1f\'           %8.4f            %+6.1f\'' % (sn, name, row[0][0], row[0][1], row[1][0], row[1][1]))
