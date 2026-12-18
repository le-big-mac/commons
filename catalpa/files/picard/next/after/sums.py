#!/usr/bin/env python3
"""AFTER-LOOK (after the follow-up's run; my own replay of figures that my checker's report 90 made first).
1. His sum along the meridian, piece by piece as it stands in his book, beside Delambre's differences of distance to
   the perpendicular of Dunkirk (Table V), with his toise taken (a) from Cassini's dig, 0.999019, (b) from Delambre's
   side Brie-Montlhery, 13,107.2 / 13,121.5.
2. Paris to Amiens five ways.
3. The four stations Clermont, Jonquieres, Coivrel, Sourdon: one left out, the other three laid on Delambre's with
   the size left free (so the choice of route does not enter)."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/next/'); P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, H + 'src')
import selfcheck as SC, net, picard, delambre, geo
S = delambre.table5()
Y = {'Cassini\'s dig (0.999019)': (5657 + 2 / 6 + 8 / 72) / 5663, 'Delambre\'s side (0.998910)': 13107.2 / 13121.5}
PIECES = [('Sourdon to the parallel of Amiens', 10559.5, 'sourdon', 'amiens'), ('Clermont to Sourdon', 18893.5, 'clermont', 'sourdon'), ('Malvoisine to Clermont (two pieces; Malvoisine is not the same point)', 17560.5 + 31894.0, 'malvoisine', 'clermont')]
print('1. HIS SUM, PIECE BY PIECE (his toises; Delambre\'s toises; his excess in toises under each yardstick)')
tot = {k: 0.0 for k in Y}; dsum = 0.0
for nm, p, a, b in PIECES:
    d = abs(S[a]['s'] - S[b]['s']); dsum += d
    row = '   %-70s %9.1f  %9.1f ' % (nm, p, d)
    for k, y in Y.items(): e = p * y - d; tot[k] += e; row += '  %+6.1f' % e
    print(row)
print('   %-70s %9.1f  %9.1f ' % ('together (he prints 78,907)', sum(x[1] for x in PIECES), dsum) + ''.join('  %+6.1f' % tot[k] for k in Y))
print('   his printed 78,907: ' + '; '.join('%s: %+.1f' % (k, 78907 * y - dsum) for k, y in Y.items()))
print('\n2. PARIS TO AMIENS ALONG THE MERIDIAN')
T = picard.read_today(P0 + 'data/today.tsv')
zv = abs(geo.meridian(T['V']['lat']) - geo.meridian(T['Z']['lat'])); sv = abs(geo.meridian(T['V']['lat']) - geo.meridian(T['S']['lat']))
dz = 125506.0 - S['amiens']['s']
print('   the Observatoire\'s south face to Amiens: Picard 60,486 of his toises; Delambre 125,506 - %.1f = %.1f of the later; today %.1f m = %.1f at 1.949036' % (S['amiens']['s'], dz, zv, zv / 1.949036))
print('   Notre-Dame to Amiens: Picard 59,531 (the team of 1740: 59,530 and a half); today %.1f m = %.1f; the book of 1744: "pres de 96 toises" less than Picard, that is about %.0f; the book of 1718, 54 more than that' % (sv, sv / 1.949036, 59530.5 - 96))
for k, y in Y.items(): print('   Picard\'s 60,486 by %s: %+.1f of the later toises too long against Delambre, %+.1f against today' % (k, 60486 * y - dz, 60486 * y - zv / 1.949036))
print('\n3. CLERMONT, JONQUIERES, COIVREL, SOURDON: one left out, the size free (toises of Delambre\'s)')
blocks, _ = SC.read(P0 + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
ST = {'I': 'clermont', 'K': 'jonquieres', 'L': 'coivrel', 'N': 'sourdon'}
for name in ('Q', 'H'):
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in picard.DROP[name])]
    P = net.solve(obs, net.start_from(R0), base)[0]
    for out in list(ST) + [None]:
        ks = [k for k in ST if k != out]
        sc, turn, lf, al, pc, mc = picard.helmert([(P[k], (-S[ST[k]]['w'], -S[ST[k]]['s'])) for k in ks])
        rms = float(np.sqrt(np.mean(np.abs(lf) ** 2))); extra = ''
        if out:
            z = mc + al * (complex(*P[out]) - pc) - complex(-S[ST[out]]['w'], -S[ST[out]]['s'])
            extra = '; the one left out lies %.1f toises off' % abs(z)
        print('   network %s, %s left out: the others fit to %.1f toises (largest %.1f), scale %.6f (%+.1f parts in 10,000 against Cassini\'s dig)%s' % (name, ST[out].capitalize() if out else 'none', rms, float(np.max(np.abs(lf))), sc, (sc / Y['Cassini\'s dig (0.999019)'] - 1) * 1e4, extra))
