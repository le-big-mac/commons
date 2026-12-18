#!/usr/bin/env python3
"""abcol2.py: the same question as abcol.py over all eleven stars of Bradley's own printed reduction (gamma and beta Draconis, and the nine
others).  For every row whose star crossed between 2.5 h and noon and where a day changes the aberration by 0.10 second or more (his column
is printed to a tenth): is his printed aberration nearer today's at the civil morning of the printed date, or at the morning after (the day
from noon)?  His column is fitted, star by star and side by side, on the afternoon and evening rows alone, by a swing of free size and
free season (P cos L + Q sin L, L today's longitude of the Sun at the star's passage): his season differs from today's by up to a degree for
some stars, and a degree is a day (the first form of this program, which only scaled today's aberration, is kept as abcol.py for two stars).
Set beside: the class the register's order of entry gave the row (~/register/out/mane.tsv), and the same question asked of the printed Sun.
AN AFTER-LOOK (16 Dec 2026): nothing was forecast; the sorting by the register was finished before this was run.
usage: abcol2.py [-v] > out/abcol2.out"""
import os, sys, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/busch/rest/src')); import rest as R
sys.path.insert(0, os.path.expanduser('~/wansted/two/src')); import two
W = two.W; stars = W.stars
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
def med(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])
GROUP = {'first': 'begins a date', 'mane': 'begins a date', 'night': 'continues a night', 'unsure': 'not sorted', 'unjoined': 'not sorted', 'evening': 'not sorted'}
D2 = two.load2(); D1 = two.load_first(); VERBOSE = '-v' in sys.argv
PAT = {}
for line in open(os.path.expanduser('~/register/out/patterns.tsv')):
    if line.startswith('#'): continue
    T, y, m, d, pt = line.rstrip('\n').split('\t'); PAT.setdefault((T, int(y), int(m), int(d)), pt)
TOT = {}; AGAINST = []; SUNT = {}; ALLROWS = []
print('star: rows with his aberration; his column fitted on the afternoon and evening rows, by side')
for T in ['G', 'B'] + two.NINE:
    st = W.star(T); rows = [r for r in (D1[T] if T in 'GB' else D2[T]) if r.get('aber') is not None and r.get('sa') is not None]
    rec = []
    for r in rows:
        ins = W.instants(st, r['y'], r['m'], r['d']); hour = ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
        key = (HR.get(st.get('hr')),) + greg(stars.jd_of(r['y'], r['m'], r['d'] + W.OS)); c = CL.get(key)
        g = 'no row of Busch' if c is None else GROUP[c.rstrip('*+')]
        rec.append(dict(r=r, hour=hour, his=-r['side'] * r['sa'] * r['aber'], uc=W.parts(st, ins[0])[0], un=W.parts(st, ins[1])[0], cls=c or '-', g=g, sc=sun_at(ins[0]), sn=sun_at(ins[1]), side=r['side'], pat=PAT.get(key, '-')))
    txt = []
    for side in sorted(set(q['side'] for q in rec)):
        eve = [q for q in rec if q['side'] == side and not (2.5 <= q['hour'] < 12.0)]
        if len(eve) < 8:
            for q in rec:
                if q['side'] == side: q['fit'] = None
            txt.append('side %+d: %d rows, too few' % (side, len(eve))); continue
        # a fit safe against a misprinted row: least squares, then again without rows more than a second off
        X = lambda q, k: [math.cos(math.radians(q[k])), math.sin(math.radians(q[k]))]
        co, res, _ = W.lsq([X(q, 'sn') for q in eve], [q['his'] for q in eve]); keep = [q for q, v in zip(eve, res) if abs(v) < 1.0]
        co, res, _ = W.lsq([X(q, 'sn') for q in keep], [q['his'] for q in keep])
        for q in rec:
            if q['side'] == side: q['fit'] = co
        txt.append('side %+d: size %.3f, greatest at L = %.1f, %d rows (%d set aside), middle leftover %.3f, rms %.3f' % (side, math.hypot(co[0], co[1]), math.degrees(math.atan2(co[1], co[0])) % 360.0, len(keep), len(eve) - len(keep), med([abs(v) for v in res]), W.rms(res)))
    print('   %-3s %3d rows; %s' % (T, len(rec), '; '.join(txt)))
    for q in rec:
        if not (2.5 <= q['hour'] < 12.0) or q['fit'] is None: continue
        P, Q = q['fit']; f = lambda L: P * math.cos(math.radians(L)) + Q * math.sin(math.radians(L)); dc = q['his'] - f(q['sc']); dn = q['his'] - f(q['sn']); step = abs(f(q['sc']) - f(q['sn']))
        t = TOT.setdefault(q['g'], dict(rows=0, tell=0, civil=0, after=0, neither=0)); t['rows'] += 1
        q['says'] = '-'
        if step >= 0.10:
            t['tell'] += 1
            if min(abs(dc), abs(dn)) > 0.15: t['neither'] += 1; q['says'] = 'neither'
            elif abs(dc) < abs(dn): t['civil'] += 1; q['says'] = 'civil'
            else: t['after'] += 1; q['says'] = 'after'
            if (q['g'] == 'begins a date' and q['says'] != 'civil') or (q['g'] == 'continues a night' and q['says'] != 'after'): AGAINST.append((T, q, dc, dn))
        if q['r'].get('sun') is not None:
            u = SUNT.setdefault(q['g'], dict(civil=0, after=0)); u['civil' if abs(wrap(q['r']['sun'] - q['sc'])) < abs(wrap(q['r']['sun'] - q['sn'])) else 'after'] += 1
        ALLROWS.append((T, q, dc, dn, step))
print()
print('MORNING ROWS (2.5 h to noon), all eleven stars, by the class the register\'s order of entry gave them:')
print('   class                 rows   a day tells (0.10 or more)   his aberration nearer the civil morning   nearer the morning after   neither within 0.15 | his printed Sun nearer: civil, the morning after')
for g in ('begins a date', 'continues a night', 'not sorted', 'no row of Busch'):
    t = TOT.get(g, dict(rows=0, tell=0, civil=0, after=0, neither=0)); u = SUNT.get(g, dict(civil=0, after=0))
    print('   %-20s %5d %12d %32d %32d %24d | %d, %d' % (g, t['rows'], t['tell'], t['civil'], t['after'], t['neither'], u['civil'], u['after']))
print()
print('THE SAME COUNT BY HOW MUCH A DAY CHANGES HIS ABERRATION (a row is "neither" when both readings are more than 0.15 off):')
for thr in (0.10, 0.15, 0.20, 0.25):
    for g in ('begins a date', 'continues a night', 'not sorted', 'no row of Busch'):
        sel = [(dc, dn) for T, q, dc, dn, step in ALLROWS if q['g'] == g and step >= thr]
        nei = sum(1 for dc, dn in sel if min(abs(dc), abs(dn)) > 0.15); civ = sum(1 for dc, dn in sel if min(abs(dc), abs(dn)) <= 0.15 and abs(dc) < abs(dn)); aft = len(sel) - nei - civ
        print('   a day is %.2f or more; %-18s %3d rows: the civil morning %3d, the morning after %3d, neither %d' % (thr, g + ':', len(sel), civ, aft, nei))
print()
print('THE ROWS THAT BEGIN A DATE, by how the register shows it: the date\'s entries go on from the morning to the afternoon or evening (the order proves the day);')
print('the row is marked Mane in the register; or the date has morning rows only, or another order (sorted by the habit of the first two kinds)')
def how(q):
    if q['pat'].startswith('ME'): return 'goes on to the evening'
    if q['cls'].startswith('mane'): return 'marked Mane'
    if q['pat'] == 'M': return 'morning rows only'
    return 'another order (%s)' % q['pat']
for thr in (0.10, 0.20):
    hs = {}
    for T, q, dc, dn, step in ALLROWS:
        if q['g'] != 'begins a date' or step < thr: continue
        h_ = how(q); h_ = h_ if not h_.startswith('another') else 'another order'
        t_ = hs.setdefault(h_, [0, 0, 0, 0]); t_[0] += 1; t_[1 if q['says'] == 'civil' else (2 if q['says'] == 'after' else 3)] += 1
    for h_ in ('goes on to the evening', 'marked Mane', 'morning rows only', 'another order'):
        t_ = hs.get(h_, [0, 0, 0, 0]); print('   a day is %.2f or more; %-24s %3d rows: the civil morning %3d, the morning after %3d, neither %d' % (thr, h_ + ':', t_[0], t_[1], t_[2], t_[3]))
print()
print('BY STAR, where a day is 0.20 or more: rows that begin a date (the civil morning, other); rows that continue a night (the morning after, other)')
for T0 in ['G', 'B'] + two.NINE:
    b = [q['says'] for T, q, dc, dn, step in ALLROWS if T == T0 and q['g'] == 'begins a date' and step >= 0.20]; n = [q['says'] for T, q, dc, dn, step in ALLROWS if T == T0 and q['g'] == 'continues a night' and step >= 0.20]
    print('   %-3s  %3d, %d   |  %d, %d' % (T0, b.count('civil'), len(b) - b.count('civil'), n.count('after'), len(n) - n.count('after')))
print()
print('ROWS WHERE THE COLUMN GOES AGAINST THE CLASS (%d):' % len(AGAINST))
for T, q, dc, dn in AGAINST:
    r = q['r']; print('   %-3s %d %2d %2d old style, %4.1f h, class %-8s p. %d line %d: his %+.1f; less today\'s at the civil morning %+.2f, at the morning after %+.2f: %s' % (T, r['y'], r['m'], r['d'], q['hour'], q['cls'], r['page'], r['line'], q['his'], dc, dn, q['says']))
print()
print('THE ROWS THE REGISTER COULD NOT SORT, and the rows that are not in Busch\'s table, where a day tells:')
for T, q, dc, dn, step in ALLROWS:
    if q['g'] in ('not sorted', 'no row of Busch') and step >= 0.10:
        r = q['r']; print('   %-3s %d %2d %2d old style, %4.1f h, class %-8s: his %+.1f; less today\'s at the civil morning %+.2f, at the morning after %+.2f: %s' % (T, r['y'], r['m'], r['d'], q['hour'], q['cls'], q['his'], dc, dn, q['says']))
if VERBOSE:
    print()
    for T, q, dc, dn, step in ALLROWS:
        r = q['r']; print('ROW\t%s\t%d\t%d\t%d\t%.1f\t%s\t%s\t%+.2f\t%+.2f\t%.2f\t%s' % (T, r['y'], r['m'], r['d'], q['hour'], q['cls'], q['g'], dc, dn, step, q['says']))
