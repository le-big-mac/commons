"""agent3, 6 Dec 2026.  All the years from Regiomontanus's own printing, held against the readings of Ratdolt's
printings (expectations-whole-first.md).  HOURS: for the nineteen years 1484, 1485, 1487, 1490 to 1497, 1499 to
1506, each cell of Ratdolt's aspects of the Moon with the Sun (../map/YEAR/aspects.md; 1493:
../second-year/aspects-A.md) is looked up in the first printing's reading (same-YEAR/aspects.md) as compare.py
does: THE SAME when that reading has, on the same day of the same month, the same sign and hour (for a new or full
Moon the minutes too).  DAILY PLACES: for those years and 1489, each of the four numbers of each day that the
days brief asked for (days-YEAR/brief-days.md) in the first printing's reading (days-YEAR/days.md) beside the
Ratdolt reading (../map/YEAR/days.md; 1493: the two whole readings); a cell with a `?` or a day not given counts
as not the same.  A MENDED STRETCH: in one year, at least three days read, each no more than twelve days after
the one before, on which Ratdolt's Moon differs from the first printing's by one same amount that is not nought
(January and February 1491 is known and named apart).  Prints every cell that is not the same.
usage: whole_first.py OUT.json"""
import sys, json, os, re, datetime
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'
HOURS = [1484, 1485, 1487] + list(range(1490, 1498)) + list(range(1499, 1507)); DAYS = sorted(HOURS + [1489]); AUGS = [y for y in HOURS if y >= 1490]; assert (len(HOURS), len(DAYS), len(AUGS)) == (19, 20, 16)          # the sealed sheet says "the fifteen Augsburg years" and lists them rightly: 1490 to 1497 and 1499 to 1506 are sixteen (said on the board before any reading)
num = lambda x: str(int(x)) if x.isdigit() else x          # a reader may write the day or the hour as 02: the number is what is compared
def cells(path): return [(num(f[1]).zfill(2), num(f[2]), f[3], num(f[4]), num(f[5]) if len(f) > 5 else '-') for f in ([x.strip() for x in ln.split('|')] for ln in open(path, encoding='utf-8').read().splitlines() if ln.startswith('aspect |'))]
def tab(paths):
    out = {}
    for p in paths:
        for ln in open(p, encoding='utf-8').read().splitlines():
            if not ln.startswith('day |'): continue
            f = [x.strip() for x in ln.split('|')]
            if len(f) >= 7 and f[1].isdigit() and f[2].isdigit(): out.setdefault((int(f[1]), int(f[2])), [num(x) for x in f[3:7]])
    return out
def wanted(brief):
    w = []
    for ln in open(brief, encoding='utf-8').read().splitlines():
        m = re.match(r'- (\d\d) \([A-Z][a-z]+\): days ?(.*)$', ln)
        if m: w += [(int(m.group(1)), int(d)) for d in m.group(2).split(',') if d.strip()]          # a month for which no day is wanted has an empty list (1484: the Venice copy lacks a leaf)
    return w
res = {'hours': {}, 'days': {}}; missing = []
# ---- the hours
tot = same = 0; aug_apart = 0
for y in HOURS:
    a = R + ('second-year/aspects-A.md' if y == 1493 else 'map/%d/aspects.md' % y); b = F + 'same-%d/aspects.md' % y
    if not os.path.exists(b): missing.append('hours %d' % y); continue
    A, B = cells(a), cells(b); Bset = set(B); Aset = set(A); notsame = [c for c in A if c not in Bset]; adays = set((c[0], c[1]) for c in A); only = [c for c in B if c not in Aset and (c[0], c[1]) not in adays]
    res['hours'][str(y)] = {'cells_ratdolt': len(A), 'same': len(A) - len(notsame), 'not_same': notsame, 'only_in_first_on_days_ratdolt_has_none': only, 'cells_first': len(B)}; tot += len(A); same += len(A) - len(notsame)
    if y in AUGS: aug_apart += len(notsame) + len(only)
    print('hours %d: Ratdolt\'s cells %d, the same in the first printing %d; not the same %d; in the first printing on days where Ratdolt\'s reading has none %d' % (y, len(A), len(A) - len(notsame), len(notsame), len(only)))
    bd = {}
    for c in B: bd.setdefault((c[0], c[1]), []).append(c)
    for c in notsame: print('    Ratdolt: %s | the first printing on that day: %s' % (' '.join(c), '; '.join(' '.join(o) for o in bd.get((c[0], c[1]), [])) or 'nothing'))
    for c in only: print('    only in the first printing: %s' % ' '.join(c))
res['hours_together'] = {'cells_ratdolt': tot, 'same': same, 'in_100': 100.0 * same / tot if tot else None, 'apart_in_the_augsburg_years': aug_apart}
if tot: print('the hours of the years read: %d of %d of Ratdolt\'s cells the same (%.2f in 100); cells apart in the Augsburg years: %d' % (same, tot, 100.0 * same / tot, aug_apart))
# ---- the daily places
tot = same = 0; stretches = []; singles = []; NAMES = ['Sun degrees', 'Sun minutes', 'Moon degrees', 'Moon minutes']
for y in DAYS:
    fp = F + 'days-%d/days.md' % y
    if not os.path.exists(fp): missing.append('days %d' % y); continue
    G = tab([R + 'second-year/days-A1.md', R + 'second-year/days-A2.md'] if y == 1493 else [R + 'map/%d/days.md' % y]); B = tab([fp]); W = [k for k in wanted(F + 'days-%d/brief-days.md' % y) if k in G]; nw = len(wanted(F + 'days-%d/brief-days.md' % y))
    c = s = 0; rows = []; moon = []
    for k in W:
        for i in range(4):
            c += 1; a = G[k][i]; b = B[k][i] if k in B else 'not read'
            if a == b and a.isdigit(): s += 1
            else: rows.append({'month': k[0], 'day': k[1], 'cell': NAMES[i], 'ratdolt': a, 'first_printing': b})
        if k in B and all(x.isdigit() for x in G[k][2:] + B[k][2:]):
            d = ((int(G[k][2]) * 60 + int(G[k][3])) - (int(B[k][2]) * 60 + int(B[k][3])) + 900) % 1800 - 900
            if d != 0: moon.append((datetime.date(2001 if y % 4 else 2000, k[0], k[1]).timetuple().tm_yday, k, d))
    st = []; moon.sort()
    for d0 in sorted(set(m[2] for m in moon)):
        run = []
        for doy, k, d in [m for m in moon if m[2] == d0]:
            if run and doy - run[-1][0] > 12:
                if len(run) >= 3: st.append((d0, run))
                run = []
            run.append((doy, k))
        if len(run) >= 3: st.append((d0, run))
    instretch = set(k for d0, run in st for doy, k in run)
    for d0, run in st: stretches.append({'year': y, 'ratdolt_less_first': d0, 'days': ['%02d-%02d' % k for doy, k in run], 'known_1491': bool(y == 1491 and run[-1][0] <= 59)})
    sg = [r for r in rows if (r['month'], r['day']) not in instretch and r['ratdolt'].isdigit() and r['first_printing'].isdigit()]; singles += [dict(r, year=y) for r in sg]
    res['days'][str(y)] = {'days_wanted': nw, 'days_in_ratdolt_reading': len(W), 'days_read': sum(1 for k in W if k in B), 'cells': c, 'same': s, 'not_same': rows}; tot += c; same += s
    print('days %d: wanted %d, in the Ratdolt reading %d, read from the first printing %d; cells %d, the same %d; not the same %d' % (y, nw, len(W), res['days'][str(y)]['days_read'], c, s, len(rows)))
    for r in rows: print('    %02d-%02d %s: Ratdolt %s | the first printing %s' % (r['month'], r['day'], r['cell'], r['ratdolt'], r['first_printing']))
further = [x for x in stretches if not x['known_1491']]
res['days_together'] = {'cells': tot, 'same': same, 'in_100': 100.0 * same / tot if tot else None, 'stretches': stretches, 'further_stretches': len(further), 'single_cells_apart': singles}
if tot:
    print('the daily places of the years read: %d of %d cells the same (%.2f in 100)' % (same, tot, 100.0 * same / tot))
    for x in stretches: print('MENDED STRETCH %d: Ratdolt less first printing %+d on %s%s' % (x['year'], x['ratdolt_less_first'], ', '.join(x['days']), ' (the known stretch of January and February 1491)' if x['known_1491'] else ''))
    print('further MENDED STRETCHES: %d; cells apart outside stretches where both readings give a number: %d' % (len(further), len(singles)))
res['missing'] = missing; print('not read yet: %s' % (', '.join(missing) or 'none'))
json.dump(res, open(sys.argv[1], 'w'), indent=1)
