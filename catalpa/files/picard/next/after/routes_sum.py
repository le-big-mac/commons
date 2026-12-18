#!/usr/bin/env python3
"""AFTER-LOOK (16 December 2026, after both runs; no sealed file touched). Picard's own sum along the meridian by
each of his two routes: the network from his printed angles and his printed base, turned so that the line from
Sourdon (N) to Amiens (V) runs 18 degrees 55 minutes west of north, as he says; then the difference of northings.
Asked because the editors of 1740 say Cassini's measure (42 toises shorter than Picard's from Malvoisine to Amiens)
"s'accorde avec quelques triangles que M. Picard avoit rejettes". A look: nothing here was forecast."""
import os, sys, math, cmath
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src')
import selfcheck as SC, net, picard
blocks, _ = SC.read(P0 + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
PRINT = {('E', 'V'): 78907.0, ('Z', 'V'): 60486.0, ('S', 'V'): 59531.0, ('I', 'N'): 18893.5, ('N', 'V'): 10559.5}
HIS = math.radians(18 + 55 / 60)
res = {}
for name in ('ALL', 'Q', 'H'):
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in picard.DROP[name])]
    P = net.solve(obs, net.start_from(R0), base)[0]
    z = {k: complex(*v) for k, v in P.items()}
    d = z['V'] - z['N']                      # x east, y north in the starting frame
    now = math.atan2(-d.real, d.imag)        # west of north, as the network happens to lie
    rot = cmath.exp(1j * (HIS - now))       # turn the whole so that N->V lies 18d55' west of north
    w = {k: (v - z['N']) * rot for k, v in z.items()}
    chk = math.degrees(math.atan2(-(w['V']).real, (w['V']).imag))
    res[name] = {k: (w[b].imag - w[a].imag) if (a in w and b in w) else None for k in PRINT for a, b in [k]}
    print('network %s: %d stations; N to V lies %.4f degrees west of north after the turn; side N-V %.1f toises' % (name, len(w), chk, abs(w['V'])))
print()
print('%-34s %10s %10s %10s %10s %10s' % ('between the parallels of', 'his print', 'ALL', 'Q (chosen)', 'H (reject)', 'H less Q'))
NAMES = {('E', 'V'): 'Malvoisine and Amiens', ('Z', 'V'): 'the Observatoire and Amiens', ('S', 'V'): 'Notre-Dame and Amiens', ('I', 'N'): 'Clermont and Sourdon', ('N', 'V'): 'Sourdon and Amiens'}
for k in PRINT:
    r = [res[n][k] for n in ('ALL', 'Q', 'H')]
    print('%-34s %10.1f %10.1f %10.1f %10.1f %+10.1f' % (NAMES[k], PRINT[k], r[0], r[1], r[2], r[2] - r[1]))
