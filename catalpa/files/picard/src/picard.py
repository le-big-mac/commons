#!/usr/bin/env python3
"""Picard's triangles of 1669-70 held to today's surveyed places of the landmarks that stand.
usage: picard.py count                    how many lines, sides, angles, landmarks (no comparison)
       picard.py rehearse NAME [SEED]     a made-up world (see worlds.py) through the whole reckoning, with the truth beside
       picard.py real                     the real thing: data/p1671 + data/today.tsv + data/parallels.tsv -> out/

THE RECKONING (the same code for the real run and for every made-up world)
 today's places: a file of landmark, class (G: a geodetic point of the survey; B: its topographic layer), lat, lon.
   All are laid in one transverse Mercator plane (central meridian 2.4 E, scale 1; under 1 part in 100,000 from the
   ellipsoid's own distances over this ground).
 LEVEL 1, the print itself. SIDES: every side printed between two landmarks that stand; where it is printed with
   several values, the LAST in the book's order (his final word). Scale of a side = today's metres / his toises.
   ANGLES: every observed angle printed whose station and both marks stand, beside today's angle (difference of the
   geodesic bearings at the station).
 LEVEL 2, his observations. Three networks by least squares from his printed observed angles and the base AB:
   ALL (every observed angle), Q (without the triangles through H: FGH, GHI, HIK: the choice he made), H (without the
   triangles through Q: QFG, QGI, QIK: the choice he rejected). Each is fitted to today's places by a shift, a turn
   and a scale (least squares over the landmarks): the scale, each landmark's leftover in metres; then the same for
   the SOUTH landmarks alone (C D S Z P) and the NORTH alone (I L N R V) and the ratio north/south.
 LEVEL 3, his result: the distances he gives between the parallels of Notre-Dame, of the Observatoire and of
   Amiens, beside today's meridian arc between the latitudes of the same landmarks.
 THE SKY'S NORTH: his azimuth of the line Sourdon-Amiens (18 deg 55' west of north at Sourdon) beside today's."""
import os, sys, math, json
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selfcheck as SC
import geo, net

H = os.path.expanduser('~/picard/')
LON0 = 2.4
SOUTH = ('C', 'D', 'S', 'Z', 'P'); NORTH = ('I', 'L', 'N', 'R', 'V')
DROP = {'ALL': (), 'Q': ('FGH', 'GHI', 'HIK'), 'H': ('QFG', 'QGI', 'QIK')}


def read_today(path):
    T = {}
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t'); T[p[0]] = dict(cls=p[1], lat=float(p[2]), lon=float(p[3]), flag=p[4] if len(p) > 4 else '', src=p[5] if len(p) > 5 else '')
    return T


def read_parallels(path):
    out = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t'); out.append((p[0], p[1], float(p[2]), p[3] if len(p) > 3 else ''))
    return out


def plane(T):
    return {k: np.array(geo.tm(v['lat'], v['lon'], LON0)) for k, v in T.items()}


def med(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def sides_printed(blocks):
    """side -> list of (page, toises, word, head) in the book's order"""
    S = {}
    for b in blocks:
        for s in b['sides']:
            L = SC.letters(s[1].split(' ou ')[0]); val = SC.side_pieds(s)
            if len(L) != 2 or val is None: continue
            S.setdefault(frozenset(L), []).append((b['page'], val / 6.0, s[0], b['head']))
    return S


def helmert(pairs):
    """pairs: list of (his xy in toises, today's xy in metres). Returns scale, turn (degrees), leftovers (m)."""
    p = np.array([complex(a[0], a[1]) for a, _ in pairs]); m = np.array([complex(b[0], b[1]) for _, b in pairs])
    pc, mc = p.mean(), m.mean(); al = np.sum((m - mc) * np.conj(p - pc)) / np.sum(np.abs(p - pc) ** 2)
    res = (m - mc) - al * (p - pc)
    return abs(al), math.degrees(math.atan2(al.imag, al.real)), res, al, pc, mc


def level1(blocks, obs, T, out):
    XY = plane(T); S = sides_printed(blocks); rows = []
    out('\nLEVEL 1. PRINTED SIDES BETWEEN LANDMARKS THAT STAND (his last value; metres today; metres to the toise)')
    for key, vals in sorted(S.items(), key=lambda kv: ''.join(sorted(kv[0]))):
        a, b = sorted(key)
        if a in T and b in T:
            d = float(np.hypot(*(XY[a] - XY[b]))); last = vals[-1]; grp = 'north' if (a in NORTH and b in NORTH) else 'south' if (a in SOUTH and b in SOUTH) else 'across'
            rows.append(dict(side=a + b, toises=last[1], page=last[0], metres=d, scale=d / last[1], group=grp, cls=T[a]['cls'] + T[b]['cls'], all=[(v[0], v[1]) for v in vals]))
            out('   %s%s  %9.2f T (p.%s%s)  %10.2f m  %.5f  %s %s%s' % (a, b, last[1], last[0], '; earlier: ' + ', '.join('%.2f' % v[1] for v in vals[:-1]) if len(set(v[1] for v in vals)) > 1 else '', d, d / last[1], grp, T[a]['cls'] + T[b]['cls'], '  [flag]' if T[a]['flag'] or T[b]['flag'] else ''))
    r = dict(sides=rows)
    if rows:
        sc = [x['scale'] for x in rows]; m = med(sc); r['middle'] = m
        r['within'] = sum(1 for x in sc if abs(x / m - 1) <= 1 / 2000) / len(sc)
        no = [x['scale'] for x in rows if x['group'] == 'north']; so = [x['scale'] for x in rows if x['group'] == 'south']
        r['north'] = med(no) if no else None; r['south'] = med(so) if so else None; r['n_north'] = len(no); r['n_south'] = len(so)
        out('   sides %d; middle scale %.5f; within 1 part in 2,000 of it: %d of %d' % (len(sc), m, round(r['within'] * len(sc)), len(sc)))
        if len(sc) > 2:
            lo = [med(sc[:i] + sc[i + 1:]) for i in range(len(sc))]; r['leave_one_out'] = [min(lo), max(lo)]
            out('   with each side left out in turn the middle runs from %.5f to %.5f; lowest side %.5f, highest %.5f' % (min(lo), max(lo), min(sc), max(sc)))
        if no and so: out('   middle scale north (%d sides) %.5f, south (%d sides) %.5f: north/south - 1 = %+.2e' % (len(no), r['north'], len(so), r['south'], r['north'] / r['south'] - 1))
    out('\nLEVEL 1. OBSERVED ANGLES WHOSE STATION AND BOTH MARKS STAND (his, today, his less today in seconds)')
    arows = []
    for o in obs:
        if o['v'] in T and o['a'] in T and o['b'] in T:
            tv = T[o['v']]; az = []
            for k in (o['a'], o['b']):
                s, a1, a2 = geo.vincenty(tv['lat'], tv['lon'], T[k]['lat'], T[k]['lon']); az.append(a1)
            t = abs(az[0] - az[1]) % 360; t = 360 - t if t > 180 else t
            dist = min(float(np.hypot(*(XY[o['v']] - XY[k]))) for k in (o['a'], o['b']))
            arows.append(dict(angle=o['a'] + o['v'] + o['b'], his=o['deg'], today=t, diff=(o['deg'] - t) * 3600, cls=tv['cls'] + T[o['a']]['cls'] + T[o['b']]['cls'], shortarm=dist))
            out('   %s  %9.4f  %9.4f  %+7.1f"   %s  (shorter arm %.1f km)' % (arows[-1]['angle'], o['deg'], t, arows[-1]['diff'], arows[-1]['cls'], dist / 1000))
    r['angles'] = arows
    if arows:
        r['angle_middle_size'] = med([abs(x['diff']) for x in arows]); out('   angles %d; middle size of the difference %.1f"' % (len(arows), r['angle_middle_size']))
    return r


def level2(blocks, T, roughfile, out):
    XY = plane(T); R = net.rough(roughfile); allobs = net.observed(blocks); res = {}; base = net.printed_base(blocks)
    out('\nthe base as printed: %s%s %.2f toises' % base)
    for name, drop in DROP.items():
        obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
        P, v, names, it = net.solve(obs, net.start_from(R), base)
        P2, v2, _, _ = net.solve(obs, net.start_from(R, shake=2000.0, seed=7), base)
        worst = max(abs(np.hypot(*(P2[n] - P2['A'])) - np.hypot(*(P[n] - P['A']))) for n in names)
        if worst > 0.05 or max(abs(x) for x in v) > 120: raise SystemExit('network %s did not settle (%.3f toises between starts, largest leftover %.0f")' % (name, worst, max(abs(x) for x in v)))
        rms = math.sqrt(sum(x * x for x in v) / len(v))
        lm = [k for k in sorted(T) if k in P]
        sc, turn, lf, al, pc, mc = helmert([(P[k], XY[k]) for k in lm])
        out('\nLEVEL 2. NETWORK %s: %d observed angles, leftovers rms %.1f" (largest %.1f"); fitted to today over %s' % (name, len(obs), rms, max(abs(x) for x in v), ' '.join(lm)))
        out('   scale %.5f m to the toise; leftovers of the landmarks (m east, m north, size):' % sc)
        d = dict(n_obs=len(obs), rms=rms, scale=sc, turn=turn, left={}, P={k: [float(P[k][0]), float(P[k][1])] for k in P})
        for k, z in zip(lm, lf):
            d['left'][k] = [float(z.real), float(z.imag)]; out('      %s %s  %+7.1f %+7.1f  %6.1f%s' % (k, T[k]['cls'], z.real, z.imag, abs(z), '  [flag]' if T[k]['flag'] else ''))
        d['left_rms'] = float(np.sqrt(np.mean(np.abs(lf) ** 2))); d['left_max'] = float(np.max(np.abs(lf))); out('   root mean square of the leftovers %.1f m; largest %.1f m' % (d['left_rms'], d['left_max']))
        if len(lm) > 3:
            loo = [helmert([(P[k], XY[k]) for k in lm if k != x])[0] for x in lm]; d['leave_one_out'] = [min(loo), max(loo)]
            out('   with each landmark left out in turn the scale runs from %.5f to %.5f' % (min(loo), max(loo)))
        so = [k for k in lm if k in SOUTH]; no = [k for k in lm if k in NORTH]
        if len(so) >= 2 and len(no) >= 2:
            ss = helmert([(P[k], XY[k]) for k in so])[0]; sn = helmert([(P[k], XY[k]) for k in no])[0]
            d['south'] = ss; d['north'] = sn; out('   scale by the south landmarks alone (%s) %.5f, by the north alone (%s) %.5f: north/south - 1 = %+.2e' % (' '.join(so), ss, ' '.join(no), sn, sn / ss - 1))
            # the same without the flagged landmarks
            so2 = [k for k in so if not T[k]['flag']]; no2 = [k for k in no if not T[k]['flag']]
            if len(so2) >= 2 and len(no2) >= 2:
                a2 = helmert([(P[k], XY[k]) for k in so2])[0]; b2 = helmert([(P[k], XY[k]) for k in no2])[0]
                d['south_unflagged'] = a2; d['north_unflagged'] = b2; out('   WITHOUT THE FLAGGED ONES (the ratio that decides T4): south (%s) %.5f, north (%s) %.5f: north/south - 1 = %+.2e' % (' '.join(so2), a2, ' '.join(no2), b2, b2 / a2 - 1))
        # the longest line between landmarks
        best = max(((float(np.hypot(*(XY[a] - XY[b]))), a, b) for a in lm for b in lm if a < b))
        dn = float(np.hypot(*(P[best[1]] - P[best[2]]))); d['long'] = dict(a=best[1], b=best[2], metres=best[0], toises=dn, scale=best[0] / dn)
        out('   the longest line, %s to %s: %.1f m today, %.2f toises in this network: %.5f' % (best[1], best[2], best[0], dn, best[0] / dn))
        res[name] = d
    if all(k in res and 'north_unflagged' in res[k] for k in ('Q', 'H')):
        uq = res['Q']['north_unflagged'] / res['Q']['south_unflagged'] - 1; uh = res['H']['north_unflagged'] / res['H']['south_unflagged'] - 1
        res['uq'] = uq; res['uh'] = uh
        out('\nTHE TWO ROUTES, WITHOUT THE FLAGGED LANDMARKS: north/south - 1 is %+.2e by the Q network and %+.2e by the H network; their distances from nought differ by %.2e' % (uq, uh, abs(abs(uq) - abs(uh))))
    if all(k in res and 'north' in res[k] for k in ('Q', 'H')):
        # which of the two routes do today's places bear out: the network whose north/south ratio is nearer 1,
        # and the one whose landmarks' leftovers are smaller
        rq = res['Q']['north'] / res['Q']['south'] - 1; rh = res['H']['north'] / res['H']['south'] - 1
        res['verdict_ratio'] = 'Q' if abs(rq) < abs(rh) else 'H'; res['verdict_left'] = 'Q' if res['Q']['left_rms'] < res['H']['left_rms'] else 'H'
        out('\nTHE TWO ROUTES: north/south - 1 is %+.2e by the Q network and %+.2e by the H network (nearer nought: %s); leftovers %.1f m and %.1f m (smaller: %s)' % (rq, rh, res['verdict_ratio'], res['Q']['left_rms'], res['H']['left_rms'], res['verdict_left']))
    return res


def level3(par, T, out):
    out('\nLEVEL 3. HIS DISTANCES BETWEEN PARALLELS (toises), TODAY (metres of the meridian between the two latitudes)')
    rows = []
    for a, b, toises, note in par:
        if a in T and b in T:
            m = abs(geo.meridian(T[b]['lat']) - geo.meridian(T[a]['lat'])); row = dict(a=a, b=b, toises=toises, metres=m, scale=m / toises)
            if 'N' in T:   # as he reckoned: feet of perpendiculars on the meridian of Sourdon
                m2 = abs(geo.tm(T[b]['lat'], T[b]['lon'], T['N']['lon'])[1] - geo.tm(T[a]['lat'], T[a]['lon'], T['N']['lon'])[1]); row['metres_on_sourdon_meridian'] = m2; row['scale2'] = m2 / toises
            rows.append(row)
            out('   %s to %s: %9.2f T  %10.1f m  %.5f   %s%s' % (a, b, toises, m, m / toises, note, ('   [between perpendiculars to the meridian of Sourdon: %.1f m, %.5f]' % (row['metres_on_sourdon_meridian'], row['scale2'])) if 'N' in T else ''))
    return rows


def north(T, his_west_deg, out):
    if 'N' not in T or 'V' not in T: return None
    s, a1, a2 = geo.vincenty(T['N']['lat'], T['N']['lon'], T['V']['lat'], T['V']['lon'])
    west = (360 - a1) if a1 > 180 else -a1
    out('\nTHE SKY\'S NORTH. Sourdon to Amiens: his line runs %.4f degrees west of north; today\'s %.4f; his less today %+.1f minutes of arc' % (his_west_deg, west, (his_west_deg - west) * 60))
    return dict(his=his_west_deg, today=west, diff_min=(his_west_deg - west) * 60)


def verdicts(R, quiet=False, out=print):
    """the sealed sheet's lines, judged by the program: line -> (HOLDS | FAILS | NOT JUDGED, the figure)"""
    V = {}; l1 = R['l1']; l2 = R['l2']
    def hf(c): return 'HOLDS' if c else 'FAILS'
    if l1.get('sides') and len(l1['sides']) >= 4:
        m = l1['middle']; n = len(l1['sides']); w = round(l1['within'] * n)
        V['T1'] = (hf(1.9440 <= m <= 1.9500), 'middle scale %.5f in 1.9440 to 1.9500' % m)
        V['T1b'] = (hf(1.9455 <= m <= 1.9480), 'middle scale %.5f in 1.9455 to 1.9480' % m)
        V['T2'] = (hf(m < 1.9490), 'middle scale %.5f under 1.9490' % m)
        V['T3'] = (hf(w >= n - 1), '%d of %d sides within 1 part in 2,000 of the middle' % (w, n))
        lo, hi = l1.get('leave_one_out', [m, m]); V['T1 with a side left out'] = ('-', 'middle from %.5f to %.5f' % (lo, hi))
    else:
        for k in ('T1', 'T1b', 'T2', 'T3'): V[k] = ('NOT JUDGED', 'fewer than four sides')
    z = [r for r in R['l3'] if r['a'] == 'Z' and r['b'] == 'V']
    V['T6'] = (hf(z[0]['scale'] < 1.94845), 'Observatoire to Amiens %.5f under 1.94845' % z[0]['scale']) if z else ('NOT JUDGED', 'no such distance')
    if 'uq' in l2:
        gap = abs(abs(l2['uq']) - abs(l2['uh'])); speaks = gap > 2e-4
        V['T4a'] = (hf(speaks), 'the two distances from 1 (Q %+.2e, H %+.2e) differ by %.2e, the mark being 2e-4' % (l2['uq'], l2['uh'], gap))
        V['T4b'] = (hf(abs(l2['uq']) < abs(l2['uh'])), 'the nearer to 1 is %s' % ('Q' if abs(l2['uq']) < abs(l2['uh']) else 'H')) if speaks else ('NOT JUDGED', 'the rule is silent')
    else: V['T4a'] = V['T4b'] = ('NOT JUDGED', 'no unflagged ratio')
    V['T7'] = (hf(l2['Q']['left_max'] <= 30.0), 'largest leftover in the Q network %.1f m, the mark being 30' % l2['Q']['left_max'])
    if R.get('north'):
        d = abs(R['north']['diff_min']); V['O1'] = (hf(d < 3), 'his north off by %+.1f minutes, under 3' % R['north']['diff_min']); V['O1b'] = (hf(d < 1), 'under 1')
    else: V['O1'] = V['O1b'] = ('NOT JUDGED', 'no bearing')
    if not quiet:
        out('\nTHE LINES (by the program)')
        for k, (v, why) in V.items(): out('   %-24s %-10s %s' % (k, v, why))
    return V


def reckon(datafolder, todayfile, parfile, roughfile, outfolder=None, his_nv=18 + 55 / 60):
    lines = []
    def out(s): print(s); lines.append(s)
    blocks, texts = SC.read(datafolder); obs = net.observed(blocks); T = read_today(todayfile)
    out('typed blocks %d; observed angles %d; landmarks today %d: %s' % (len(blocks), len(obs), len(T), ' '.join('%s(%s%s)' % (k, v['cls'], '*' if v['flag'] else '') for k, v in sorted(T.items()))))
    R = dict(l1=level1(blocks, obs, T, out), l2=level2(blocks, T, roughfile, out), l3=level3(read_parallels(parfile), T, out), north=north(T, his_nv, out))
    R['verdicts'] = verdicts(R, out=out)
    if outfolder:
        os.makedirs(outfolder, exist_ok=True)
        open(os.path.join(outfolder, 'run.out'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
        json.dump(R, open(os.path.join(outfolder, 'run.json'), 'w'), indent=1, default=float)
    return R


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'count'
    if mode == 'count':
        blocks, texts = SC.read(H + 'data/p1671'); obs = net.observed(blocks); S = sides_printed(blocks)
        print('blocks %d, observed angles %d, sides named %d' % (len(blocks), len(obs), len(S)))
        if os.path.exists(H + 'data/today.tsv'):
            T = read_today(H + 'data/today.tsv'); print('landmarks today %d: %s' % (len(T), ' '.join(sorted(T))))
            ts = [''.join(sorted(k)) for k in S if all(x in T for x in k)]; print('testable sides %d: %s' % (len(ts), ' '.join(sorted(ts))))
            ta = [o['a'] + o['v'] + o['b'] for o in obs if all(x in T for x in (o['v'], o['a'], o['b']))]; print('testable observed angles %d: %s' % (len(ta), ' '.join(ta)))
    elif mode == 'rehearse':
        import worlds
        worlds.run(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    elif mode == 'real':
        import subprocess
        if not (os.path.exists(H + 'sheet/SEALED-AT') and os.path.exists(H + 'sheet/SHA256SUMS-picard')): raise SystemExit('NOT SEALED: no real run before the seal stands (sheet/SEALED-AT and sheet/SHA256SUMS-picard)')
        c = subprocess.run(['sha256sum', '-c', '--quiet', H + 'sheet/SHA256SUMS-picard'], capture_output=True, text=True)
        if c.returncode != 0: raise SystemExit('THE SEAL DOES NOT HOLD: a sealed file has changed:\n' + c.stdout + c.stderr)
        print('the seal stands: ' + open(H + 'sheet/SEALED-AT').read().strip())
        reckon(H + 'data/p1671', H + 'data/today.tsv', H + 'data/parallels.tsv', H + 'data/rough-places.tsv', H + 'out')
    else: raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
