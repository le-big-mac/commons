#!/usr/bin/env python3
"""A COPY OF THE SEALED src/compareD.py WITH ONE MEND, made after the sealed program stopped at its ninth line with a
KeyError (out/real-crashed.log): a station that one of Picard's networks does not hold (Q in H, H in Q) now prints a dash.
Nothing else is changed. The sealed file is untouched.
Picard's lines (1669-70) beside Delambre's (1792-98).
Delambre's distance between two stations: the plane distance from Table V (his distances to the meridian and to the
perpendicular of Dunkirk), with the two signs that the tables' own azimuths turn (Noyers, Pyramide; neither is used).
Picard's: his printed side at its last value, and the same line in his networks Q, H and ALL (the first study's
src/net.py, from his observed angles and his printed base).
THE YARDSTICK FOR "RIGHT": Cassini's dig of 1740 makes Picard's 5,663 toises 5,657 toises 2 pieds 8 pouces of the
later toise: a line of Picard's that is right in his own toise stands at 0.999019 of Delambre's.
Each line is told as parts in 10,000 over (+, Picard's line too SHORT) or under (-, too LONG) that."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/next/'); P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, H + 'src')
import selfcheck as SC, net, picard, delambre
CASS = (5657 + 2 / 6 + 8 / 72) / 5663.0
# Picard's letter -> Delambre's station, and what Delambre says of the point (Base vol. 1; Histoire vol. 2 p. 604)
ST = {'C': ('brie', 'steeple; "rebati a la meme place" by 1821, date unknown'),
      'D': ('montlheri', 'NOT THE SAME POINT: Delambre\'s signal stood on the wall that joins the tower, 35 (pieds, I take it) from the corner of wall and tower'),
      'E': ('malvoisine', 'NOT THE SAME POINT, by Delambre: the pavilion was gone'),
      'H': ('dammartin', 'NOT THE SAME POINT: the castle\'s pavilion was gone'),
      'I': ('clermont', 'the old square tower; Delambre\'s signal was the stair turret at one corner of it'),
      'K': ('jonquieres', 'a mill; its middle moves with the wind (Delambre)'),
      'L': ('coivrel', 'steeple struck by lightning and rebuilt "a la meme place" (Base, 1806) or "a six toises de la" (Histoire, 1821)'),
      'N': ('sourdon', 'the steeple Picard used; Delambre observed from inside it'),
      'Q': ('saint-christophe', 'steeple rebuilt after 1740 "a la meme place"; its place in Table V sits 1 to 2 toises off the table\'s own azimuths'),
      'V': ('amiens', 'the SPIRE (Delambre stood in its second gallery, "comme on avoit fait en 1740"); Picard\'s mark is in doubt')}
SOUND = ('N', 'I')          # the two ends that are surely Picard's own marks to a few metres
LINES = [('C', 'D'), ('C', 'E'), ('D', 'E'), ('I', 'N'), ('I', 'L'), ('L', 'N'), ('I', 'K'), ('K', 'L'), ('Q', 'I'), ('Q', 'K'), ('H', 'I'), ('N', 'V'),
         ('C', 'I'), ('C', 'N'), ('C', 'L'), ('C', 'Q'), ('D', 'I'), ('D', 'N'), ('Q', 'N'), ('Q', 'L'), ('L', 'V'), ('I', 'V'), ('C', 'V')]


def west_of_north(az_from_south_west): return 180.0 - az_from_south_west


def main():
    import subprocess
    if not (os.path.exists(H + 'sheet/SEALED-AT') and os.path.exists(H + 'sheet/SHA256SUMS-next')): raise SystemExit('NOT SEALED: no real run before the seal stands')
    c = subprocess.run(['sha256sum', '-c', '--quiet', H + 'sheet/SHA256SUMS-next'], capture_output=True, text=True)
    if c.returncode != 0: raise SystemExit('THE SEAL DOES NOT HOLD:\n' + c.stdout + c.stderr)
    lines = []
    def out(s): print(s); lines.append(s)
    out('the seal stands: ' + open(H + 'sheet/SEALED-AT').read().strip())
    S = delambre.table5(); A = delambre.table4()
    for n in ('noyers', 'pyramide'): S[n]['w'] = -S[n]['w']
    blocks, _ = SC.read(P0 + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
    NETS = {}
    for name, drop in picard.DROP.items():
        obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
        NETS[name] = net.solve(obs, net.start_from(R0), base)[0]
    PR = picard.sides_printed(blocks)
    out('Cassini\'s yardstick: 5657 t 2 p 8 po over 5663 = %.6f' % CASS)
    out('\nTHE STATIONS (Picard\'s letter, Delambre\'s station, what Delambre says of the point)')
    for k, (st, note) in ST.items(): out('   %s  %-16s %s' % (k, S[st]['name'], note))
    out('\nTHE LINES: Delambre\'s toises; Picard\'s print (last value) and his three networks; each as parts in 10,000 against Cassini\'s yardstick (- : Picard too long)')
    out('   line  Delambre     print              Q net              H net              ALL                ends')
    res = {}
    for a, b in LINES:
        d = delambre.plane_dist(S, ST[a][0], ST[b][0]); key = frozenset((a, b)); row = '   %s-%s  %9.1f ' % (a, b, d); r = {}
        if key in PR:
            p = PR[key][-1][1]; r['print'] = (d / p / CASS - 1) * 1e4; row += '  %9.2f %+6.1f ' % (p, r['print'])
        else: row += '          -        '
        for n in ('Q', 'H', 'ALL'):
            if a not in NETS[n] or b not in NETS[n]: row += '          -        '; continue      # THE ONE MEND: Q is not in the H network, H not in the Q network
            dn = float(np.hypot(*(NETS[n][a] - NETS[n][b]))); r[n] = (d / dn / CASS - 1) * 1e4; row += '  %9.2f %+6.1f ' % (dn, r[n])
        res[(a, b)] = r; res[(a, b)]['delambre'] = d
        out(row + '  ' + ('both sound' if a in SOUND and b in SOUND else 'see the stations'))
    out('\nTHE DRAFT\'S LINES, as the draft words them')
    rCD = res[('C', 'D')]['delambre'] / PR[frozenset('CD')][-1][1]; rIN = res[('I', 'N')]['delambre'] / PR[frozenset('IN')][-1][1]; rNV = res[('N', 'V')]['delambre'] / PR[frozenset('NV')][-1][1]
    V = {}
    V['D1'] = ('HOLDS' if 0.99880 <= rCD <= 0.99920 else 'FAILS', 'Delambre\'s Brie-Montlhery over Picard\'s: %.5f (asked 0.99880 to 0.99920)' % rCD)
    gap = (rCD - rIN) / rCD * 1e4
    V['D2'] = ('HOLDS' if gap > 4 else 'FAILS', 'Clermont-Sourdon %.5f against Brie-Montlhery %.5f: lower by %.1f parts in 10,000 (asked more than 4)' % (rIN, rCD, gap))
    V['D2b'] = ('HOLDS' if gap > 6 else 'FAILS', 'the same (asked more than 6)')
    gapV = (rCD - rNV) / rCD * 1e4
    V['D3'] = ('HOLDS' if gapV > 10 else 'FAILS', 'Sourdon-Amiens %.5f: too long by %.1f parts in 10,000 beyond the south ratio (asked more than 10); Delambre\'s Amiens is the spire' % (rNV, gapV))
    today = 25545.79; dm = res[('C', 'D')]['delambre'] * 1.949036
    V['D4'] = ('HOLDS' if abs(dm / today - 1) <= 2e-4 else 'FAILS', 'Delambre\'s Brie-Montlhery %.1f toises = %.1f m against today\'s 25,545.79 m: %+.1f parts in 10,000 (asked within 2)' % (res[('C', 'D')]['delambre'], dm, (dm / today - 1) * 1e4))
    for k, (v, why) in V.items(): out('   %-4s %-6s %s' % (k, v, why))
    out('   BESIDE THEM, against Cassini\'s yardstick instead of the line Brie-Montlhery (whose Montlhery end is Delambre\'s signal, not the tower): Clermont-Sourdon %+.1f, Sourdon-Amiens %+.1f' % (res[('I', 'N')]['print'], res[('N', 'V')]['print']))
    out('\nHIS NORTH AGAIN: Picard\'s bearings beside Delambre\'s azimuths of the same lines (west of north, at Sourdon)')
    azV = A[('sourdon', 'amiens')]; g, cv = delambre.azimuth(S, 'sourdon', 'clermont'); azI = g - cv
    out('   Sourdon to Amiens: Picard 18 d 55\' = %.4f; Delambre (Table IV) %.4f: Picard less Delambre %+.1f minutes' % (18 + 55 / 60, west_of_north(azV), (18 + 55 / 60 - west_of_north(azV)) * 60))
    east_of_south = -(azI if azI < 180 else azI - 360)
    out('   Sourdon to Clermont: Picard "2 d 9\' 10\'\' du Midy vers l\'Orient" = %.4f east of south; Delambre (from Table V, with the convergence) %.4f: Picard less Delambre %+.1f minutes (as a turn of his north to the east: %+.1f)' % (2 + 9 / 60 + 10 / 3600, east_of_south, (2 + 9 / 60 + 10 / 3600 - east_of_south) * 60, -(2 + 9 / 60 + 10 / 3600 - east_of_south) * 60))
    out('\nANGLES: Picard\'s observed angles whose three points are stations of Delambre\'s, beside the difference of Delambre\'s azimuths')
    L2 = {v[0]: k for k, v in ST.items()}
    for o in allobs:
        if all(x in ST for x in (o['v'], o['a'], o['b'])):
            va, aa, ba = ST[o['v']][0], ST[o['a']][0], ST[o['b']][0]
            def az(x, y):
                if (x, y) in A and A[(x, y)] is not None: return A[(x, y)], 'IV'
                g, cv = delambre.azimuth(S, x, y); return g - cv, 'V'
            (z1, s1), (z2, s2) = az(va, aa), az(va, ba); t = abs(z1 - z2) % 360; t = 360 - t if t > 180 else t
            out('   %s%s%s  Picard %9.4f  Delambre %9.4f (%s,%s)  Picard less Delambre %+7.1f"   %s' % (o['a'], o['v'], o['b'], o['deg'], t, s1, s2, (o['deg'] - t) * 3600, o['tag'][:34]))
    os.makedirs(H + 'after/out', exist_ok=True); open(H + 'after/out/run-mended.out', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
