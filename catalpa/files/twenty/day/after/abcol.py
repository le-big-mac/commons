#!/usr/bin/env python3
"""abcol.py: Bradley's own printed reduction of gamma and beta Draconis (Rigaud 1832) has, beside every row, an aberration to a tenth of a
second and the Sun's longitude.  For the rows whose star crossed between 2.5 h and noon: which day do the two columns ask for, the civil
morning of the printed date or the morning after (the day from noon)?  The modern aberration is scaled to his column on the afternoon and
evening rows alone (which have one reading).  Classes from ~/register/out/mane.tsv.  AN AFTER-LOOK, nothing forecast."""
import os, sys, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/busch/rest/src')); import rest as R
sys.path.insert(0, os.path.expanduser('~/wansted/src')); import wansted as W
stars = W.stars
names = R.load_names(); cat = R.stars.load_bsc(); HR = {}
for T in names:
    try: HR[R.cat_star(cat, names[T][1])['hr']] = T
    except Exception: pass
CL = {}
for line in open(os.path.expanduser('~/register/out/mane.tsv')):
    if line.startswith('#'): continue
    T, y, m, d, h, c = line.rstrip('\n').split('\t'); CL.setdefault((T, int(y), int(m), int(d)), c)
def greg(jd):
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); dd = int(365.25 * c); e = int((b - dd) / 30.6001)
    day = b - dd - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return y, m, day
def sun_at(jd): return math.degrees(stars.sun((jd - 2451545.0) / 36525.0)[0]) % 360.0
def wrap(x): return (x + 180.0) % 360.0 - 180.0
D = W.load()
VERBOSE = '-v' in sys.argv
for T in 'GB':
    st = W.star(T); rows = [r for r in D[T] if r.get('aber') is not None and r.get('sa') is not None]
    rec = []
    for r in rows:
        ins = W.instants(st, r['y'], r['m'], r['d']); hour = ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
        his = -W.NORTH[T] * r['sa'] * r['aber']
        uc = W.parts(st, ins[0])[0]; un = W.parts(st, ins[1])[0]
        key = (HR.get(st.get('hr')),) + greg(stars.jd_of(r['y'], r['m'], r['d'] + W.OS)); c = CL.get(key, 'no row of Busch')
        rec.append(dict(r=r, hour=hour, his=his, uc=uc, un=un, cls=c, sc=sun_at(ins[0]), sn=sun_at(ins[1])))
    eve = [q for q in rec if not (2.5 <= q['hour'] < 12.0)]
    co, res, _ = W.lsq([[1.0, q['un']] for q in eve], [q['his'] for q in eve]); c0, s = co
    print('%s: %d rows with his aberration; %d of the afternoon, evening and night before 2.5 h: his = %+.3f %+.3f x the modern unit aberration, leftovers %.3f' % (T, len(rec), len(eve), c0, s, W.rms(res)))
    mor = [q for q in rec if 2.5 <= q['hour'] < 12.0]
    print('   %d rows between 2.5 h and noon. His aberration less the modern (so scaled): by the civil morning rms %.3f; by the morning after rms %.3f' % (len(mor), W.rms([q['his'] - c0 - s * q['uc'] for q in mor]), W.rms([q['his'] - c0 - s * q['un'] for q in mor])))
    groups = {}
    for q in mor:
        g = q['cls'].rstrip('*+') if q['cls'] not in ('no row of Busch',) else q['cls']
        g = {'first': 'begins a date (first, mane)', 'mane': 'begins a date (first, mane)', 'night': 'continues a night', 'unsure': 'not sorted', 'unjoined': 'not sorted', 'evening': 'not sorted'}.get(g, g)
        groups.setdefault(g, []).append(q)
    for g in sorted(groups):
        qs = groups[g]; dc = [q['his'] - c0 - s * q['uc'] for q in qs]; dn = [q['his'] - c0 - s * q['un'] for q in qs]
        tell = [(a, b) for a, b, q in zip(dc, dn, qs) if abs(s * (q['uc'] - q['un'])) >= 0.10]
        nc = sum(1 for a, b in tell if abs(a) < abs(b)); nn = sum(1 for a, b in tell if abs(b) < abs(a))
        hasun = [q for q in qs if q['r'].get('sun') is not None]
        sc = sum(1 for q in hasun if abs(wrap(q['r']['sun'] - q['sc'])) < abs(wrap(q['r']['sun'] - q['sn']))); sn_ = len(hasun) - sc
        print('   %-28s %3d rows: aberration rms civil %.3f, morning after %.3f; of the %d rows where a day is 0.10 or more: nearer the civil morning %d, the morning after %d, tied %d | printed Sun (%d rows): nearer civil %d, morning after %d'
              % (g, len(qs), W.rms(dc), W.rms(dn), len(tell), nc, nn, len(tell) - nc - nn, len(hasun), sc, sn_))
    if VERBOSE:
        for q in mor[:40]:
            r = q['r']; print('      %d %2d %2d  %4.1f h  %-9s his %+6.1f  civil %+7.2f  after %+7.2f | Sun printed %s  civil %7.2f  after %7.2f' % (r['y'], r['m'], r['d'], q['hour'], q['cls'], q['his'], c0 + s * q['uc'], c0 + s * q['un'], ('%7.2f' % r['sun']) if r.get('sun') is not None else '   -   ', q['sc'], q['sn']))
