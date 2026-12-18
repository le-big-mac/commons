#!/usr/bin/env python3
"""AFTER-LOOK (16 December 2026; my own replay of what my checker's report 91 found; no sealed file touched).
Delambre's station "Jonquieres" in his Tables IV and V is NOT Picard's mill but a signal: "je fis placer un signal a
quarante-deux pieds de l'axe du moulin" (Base, vol. 1, Discours p. 27); "Le centre de mon signal etoit eloigne de 7
toises de celui du moulin, et cette distance faisoit avec Dammartin un angle de 251 d 7' 5''" (p. 88). His rule for
such an angle (Discours pp. 120-121): counted "de droite a gauche, depuis 0 jusqu'a 360", from the object to the
centre, the telescope moved from right to left. So, standing at the signal: turn from Dammartin to the LEFT through
251 d 7' 5'' and you face the mill. I reckon the mill's place in the plane of his Table V both ways (HIS RULE: to the
left; THE OTHER: to the right) and make the lines and the fits again.
Yardstick as in the run: Cassini's dig, 0.999019. Parts in 10,000: minus = Picard's line too long."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/next/'); P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, H + 'src')
import selfcheck as SC, net, picard, delambre
CASS = (5657 + 2 / 6 + 8 / 72) / 5663.0
S = delambre.table5()
def en(st): return np.array([-S[st]['w'], -S[st]['s']])        # east, north in his table's plane (toises)
sig = en('jonquieres'); dam = en('dammartin')
d = dam - sig; az_dam = math.degrees(math.atan2(d[0], d[1])) % 360
ANG = 251 + 7 / 60 + 5 / 3600
def mill(sign):                                                # sign -1: turned to the left (his rule); +1: to the right
    az = math.radians(az_dam + sign * ANG); return sig + 7.0 * np.array([math.sin(az), math.cos(az)])
PLACES = {'the signal (as in the run)': sig, 'the mill, HIS RULE (to the left)': mill(-1), 'the mill, the other way (to the right)': mill(+1)}
print('1. WHERE THE MILL STOOD FROM HIS SIGNAL (the plane of his Table V; azimuths from his table\'s north, eastward)')
print('   from the signal, Dammartin lies toward %.1f degrees' % az_dam)
for nm, p in PLACES.items():
    if p is sig: continue
    v = sig - p; print('   %-40s the signal lies 7 toises toward %.1f degrees from the mill' % (nm + ':', math.degrees(math.atan2(v[0], v[1])) % 360))
blocks, _ = SC.read(P0 + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
NETS = {}
for name, drop in picard.DROP.items():
    obs = [o for o in allobs if not any(set(dd) == {o['v'], o['a'], o['b']} for dd in drop)]
    NETS[name] = net.solve(obs, net.start_from(R0), base)[0]
ST = {'I': 'clermont', 'L': 'coivrel', 'N': 'sourdon', 'Q': 'saint-christophe', 'C': 'brie'}
print('\n2. THE LINES TO JONQUIERES (Delambre\'s toises; then parts in 10,000 by the route he chose (Q), the route he rejected (H), all his angles)')
out = {}
for nm, p in PLACES.items():
    print('   Delambre\'s end at ' + nm)
    for a in ('I', 'L', 'Q'):
        dd = float(np.hypot(*(p - en(ST[a])))); row = '      %s-K  %9.1f ' % (a, dd)
        for n in ('Q', 'H', 'ALL'):
            if a not in NETS[n]: row += '      -  '; continue
            dn = float(np.hypot(*(NETS[n][a] - NETS[n]['K']))); r = (dd / dn / CASS - 1) * 1e4; out[(nm, a, n)] = r; row += '  %+6.1f ' % r
        print(row)
print('   seven toises along the line are %.1f parts in 10,000 of Clermont-Jonquieres and %.1f of Jonquieres-Coivrel' % tuple(7e4 / float(np.hypot(*(sig - en(ST[a])))) for a in ('I', 'L')))
print('\n3. THE FIVE NORTHERN LINES TOGETHER, the mill put back by his rule')
B = 'the mill, HIS RULE (to the left)'
for n, lab in (('Q', 'the route he chose'), ('H', 'the route he rejected'), ('ALL', 'all his angles')):
    v = [out[(B, 'I', n)], out[(B, 'L', n)]]
    for a, b in (('I', 'L'), ('L', 'N'), ('I', 'N')):
        dd = float(np.hypot(*(en(ST[a]) - en(ST[b])))); dn = float(np.hypot(*(NETS[n][a] - NETS[n][b]))); v.append((dd / dn / CASS - 1) * 1e4)
    print('   %-22s I-K %+5.1f  K-L %+5.1f  I-L %+5.1f  L-N %+5.1f  I-N %+5.1f    middle %+5.1f, from %+5.1f to %+5.1f' % ((lab,) + tuple(v) + (float(np.median(v)), min(v), max(v))))
print('\n4. CLERMONT, JONQUIERES, COIVREL, SOURDON laid on Delambre\'s with the size free (the shape only; the route does not enter)')
F = {'I': 'clermont', 'K': None, 'L': 'coivrel', 'N': 'sourdon'}
P = NETS['Q']
for nm, p in PLACES.items():
    tgt = {k: (p if k == 'K' else en(F[k])) for k in F}
    sc, turn, lf, al, pc, mc = picard.helmert([(P[k], tuple(tgt[k])) for k in F])
    rms = float(np.sqrt(np.mean(np.abs(lf) ** 2)))
    ks = [k for k in F if k != 'K']
    sc2, turn2, lf2, al2, pc2, mc2 = picard.helmert([(P[k], tuple(tgt[k])) for k in ks])
    z = mc2 + al2 * (complex(*P['K']) - pc2) - complex(*tgt['K'])        # Picard's point less Delambre's end
    print('   %-40s all four fit to %.1f toises (largest %.1f); with Jonquieres left out of the fit it lies %.1f toises off (Delambre\'s end is toward %.0f degrees from Picard\'s point)' % (nm + ':', rms, float(np.max(np.abs(lf))), abs(z), math.degrees(math.atan2(-z.real, -z.imag)) % 360))
