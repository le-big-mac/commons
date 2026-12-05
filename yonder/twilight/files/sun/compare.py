"""agent3, 5 Dec 2026.  By what Sun did Nunes name his days?  In De crepusculis he gives six places of the Sun, each
with a day "in our age" at Lisbon.  This program takes the Sun's place at noon about those days, as read from
three printed sources (Nunes's own four tables of 1537 to 1540 in the Tratado da sphera, with his rule of 1 min 46 s
a revolution; the Tuebingen ephemerides printed under Stoeffler's name; Zacuto's Almanach perpetuum with its rule),
and finds for each source and year the moment at which the printed Sun reaches each place: the day counted from
noon to noon, and the civil day (which is the day of the nearest noon).  It then holds the printed Sun against
JPL's at the source's own noon, and finds the days the true Sun gives at Lisbon.
usage: compare.py TRANSCRIPTION.json JPL_1537_1539.txt JPL_1540_1543.txt OUT.json"""
import sys, json, datetime
T = json.load(open(sys.argv[1])); SIGN = {'Lib': 180.0, 'Sco': 210.0, 'Aqu': 300.0, 'Pis': 330.0}; MON = {'feb': 2, 'sep': 9, 'oct': 10}; MN = {2: 'Feb', 9: 'Sep', 10: 'Oct'}
def lon(c): return SIGN[c[0]] + c[1] + c[2] / 60.0 + (c[3] / 3600.0 if len(c) > 3 else 0.0)
def fmt(x):      # a longitude as sign, degrees, minutes
    s = [k for k, v in SIGN.items() if v <= x < v + 30][0]; m = round((x - SIGN[s]) * 60); return '%s %d° %02d′' % (s, m // 60, m % 60)
PAIRS = [('P1', lon(['Lib', 12, 44]), 'sep', 26, 'the shortest twilight, autumn'), ('P2', lon(['Pis', 17, 16]), 'feb', 25, 'the shortest twilight, spring'), ('P3', lon(['Lib', 26, 12]), 'oct', 10, 'as long as the equinox\'s, autumn ("in a common year")'),
         ('P4', lon(['Pis', 3, 48]), 'feb', 12, 'as long as the equinox\'s, spring ("in a common year")'), ('P5', lon(['Sco', 3, 40]), 'oct', 17, 'the twilights grow sensibly from here'), ('P6', lon(['Aqu', 26, 20]), 'feb', 5, 'the twilights lessen sensibly until here')]
REV = (1 + 46 / 60.0) / 60.0      # one minute and forty-six seconds of arc, in degrees: Zacuto's correction for each revolution of four years, and Nunes's
def reach(cells, add, P):      # cells: {day: place} of one month; returns (day d with place(d) <= P < place(d+1), hours after the noon of d) or None
    days = sorted(int(k) for k in cells if k != 'leaf')
    for a, b in zip(days, days[1:]):
        if b == a + 1:
            pa, pb = lon(cells[str(a)]) + add, lon(cells[str(b)]) + add
            if pa <= P < pb: return a, 24.0 * (P - pa) / (pb - pa)
    return None
def verdict(d, h, his):      # the day by the noon-to-noon count is d; the civil day is d before midnight, d + 1 after
    civil = d if h < 12 else d + 1; return d == his, civil == his, civil, (h - 12 if civil == his + 1 else (h + 12 if civil == his else None))
out = {'pairs': [{'key': k, 'place': fmt(P), 'his_day': '%d %s' % (his, MN[MON[m]]), 'what': w} for k, P, m, his, w in PAIRS], 'sources': {}}
def run(name, label, cells_of, years):
    print('\n== %s' % label); out['sources'][name] = {}
    for y in years:
        res = []; line = []
        for k, P, m, his, w in PAIRS:
            got = cells_of(y, m)
            if got is None: res.append(None); line.append('%s: not read' % k); continue
            cells, add = got; r = reach(cells, add, P)
            if r is None: res.append(None); line.append('%s: outside the days read' % k); continue
            d, h = r; nn, cv, civil, _ = verdict(d, h, his); res.append({'day_from_noon': d, 'hours_after_its_noon': h, 'civil_day': civil, 'his_by_noon_to_noon': nn, 'his_by_civil_day': cv})
            line.append('%s %s reached %4.1f h after noon of %d %s: noon to noon %s, civil day %d %s' % (k, fmt(P), h, d, MN[MON[m]], 'HIS' if nn else 'not his', civil, 'HIS' if cv else 'not his'))
        ok = [r for r in res if r]; nn = sum(r['his_by_noon_to_noon'] for r in ok); cv = sum(r['his_by_civil_day'] for r in ok); out['sources'][name][str(y)] = {'pairs': res, 'his_by_noon_to_noon': nn, 'his_by_civil_day': cv, 'read': len(ok)}
        print('  %s: his days by the civil day: %d of %d; by a day from noon to noon: %d of %d' % (y, cv, len(ok), nn, len(ok))); [print('      ' + l) for l in line]
# ---- Nunes's own tables: the table headed Y serves Y, and with one revolution added Y + 4
def nunes(y, m):
    r = y - 1536; t = str(1537 + (r - 1) % 4); return T['nunes'][t][m], REV * ((r - 1) // 4)
run('nunes', 'Nunes\'s own four tables (Tratado da sphera, 1537), with his rule: 1′ 46″ added for each revolution of four years after the first', nunes, range(1537, 1545))
def stoeffler(y, m): return (T['stoeffler'][str(y)][m], 0.0) if str(y) in T['stoeffler'] and m in T['stoeffler'][str(y)] else None
run('stoeffler', 'The Tuebingen ephemerides (printed 1533 under Stoeffler\'s name), each year as printed', stoeffler, [1537, 1540, 1541, 1542, 1543])
def zacuto(y, m):      # his year runs from March; take 1472 from it, divide by four: the remainder names the table, the whole revolutions gone by are corrected for
    yr = y if MON[m] >= 3 else y - 1; r = yr - 1472; t = ['I', 'II', 'III', 'IV'][(r - 1) % 4]; return T['zacuto'][t][m], REV * ((r - 1) // 4)
run('zacuto', 'Zacuto\'s Almanach perpetuum (Leiria, 1496), with its rule: the year counted from March, 1472 taken off, 1′ 46″ for each revolution gone by', zacuto, range(1537, 1545))
# ---- the same count for Nunes's tables with the table's noon taken as Tuebingen's and turned to Lisbon's clock (Nunes names no meridian; the two lie 73 minutes of time apart)
SHIFT = (9.05 + 9 + 8 / 60.0) / 15.0; print('\n== Nunes\'s tables, the civil day at Lisbon if the table\'s noon is Tuebingen\'s (%.0f minutes before Lisbon\'s noon)' % (60 * SHIFT)); out['nunes_lisbon_clock'] = {}
for y in range(1537, 1545):
    days = []
    for k, P, m, his, w in PAIRS:
        cells, add = nunes(y, m); d, h = reach(cells, add, P); h2 = h - SHIFT; civil = d if h2 < 12 else d + 1; days.append(civil == his)      # h2 is never below -12 here: the hour only moves by an hour and a quarter
    same = [r['his_by_civil_day'] for r in out['sources']['nunes'][str(y)]['pairs']]; out['nunes_lisbon_clock'][str(y)] = {'his': sum(days), 'same_days_as_before': days == same}; print('  %d: his days %d of 6; the six verdicts are %s' % (y, sum(days), 'the same as with the table\'s noon taken as Lisbon\'s' if days == same else 'NOT all the same: %s against %s' % (days, same)))
# ---- "in a common year": the second pair of days (10 October, 12 February) year by year
print('\n== "In anno communi": the pair 10 October and 12 February, by the civil day'); out['common_year'] = {'nunes': {}, 'true': {}}
for y in range(1537, 1545):
    r = out['sources']['nunes'][str(y)]['pairs']; both = r[2]['his_by_civil_day'] and r[3]['his_by_civil_day']; neither = not r[2]['his_by_civil_day'] and not r[3]['his_by_civil_day']; out['common_year']['nunes'][str(y)] = 'both' if both else ('neither' if neither else 'one'); print('  Nunes\'s table for %d (%s year): %s' % (y, 'a leap' if y % 4 == 0 else 'a common', out['common_year']['nunes'][str(y)]))
# ---- the copies: Nunes's tables against the ephemerides, cell by cell
print('\n== Nunes\'s tables against the ephemerides for the same year, cell by cell'); out['copy'] = {}
for y in ('1537', '1540'):
    cells = [(m, k) for m in ('feb', 'sep', 'oct') for k in T['nunes'][y][m]]; same = sum(T['nunes'][y][m][k] == T['stoeffler'][y][m][k] for m, k in cells); out['copy'][y] = [same, len(cells)]; print('  %s: the same in %d of %d cells read' % (y, same, len(cells)))
# ---- the printed Sun against the true Sun, at the source's own noon
def jpl(path):
    t = open(path, encoding='utf-8', errors='replace').read(); rows = [l.split(',') for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]; return {x[0].strip().split()[0]: float(x[4]) for x in rows}
J = jpl(sys.argv[2]); J.update(jpl(sys.argv[3])); MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def key(y, m, d): return '%04d-%s-%02d' % (y, MONTHS[m - 1], d)
def prev(y, m, d):
    o = datetime.date(2001 if y % 4 else 2000, m, d) - datetime.timedelta(days=1); return key(y, o.month, o.day)      # the day before, in a year of the same kind (the Julian leap years are every fourth)
def true_at_noon(y, m, d, east_deg):      # JPL's Sun at the mean noon of a meridian east_deg east of Greenwich: 12 h UT less east_deg/15 hours
    a, b = J[prev(y, m, d)], J[key(y, m, d)]; return b - (b - a) * (east_deg / 15.0) / 24.0
TUEB, SALA = 9.05, -5.67      # Tuebingen and Salamanca, degrees east of Greenwich (from my memory)
print('\n== The printed Sun less the true Sun (JPL), in minutes of arc, at the source\'s own mean noon (Tuebingen %.2f° east; Salamanca %.2f°)' % (TUEB, SALA)); out['error'] = {}
def errs(name, cells_of, years, east):
    out['error'][name] = {}
    for y in years:
        e = {}
        for m, days in (('feb', (25, 26)), ('sep', (26, 27)), ('oct', (9, 10, 17, 18))):
            got = cells_of(y, m)
            if got is None: continue
            cells, add = got; e[m] = sum(60 * (lon(cells[str(d)]) + add - true_at_noon(y, MON[m], d, east)) for d in days) / len(days)
            if m == 'oct': e['oct_9_10'] = sum(60 * (lon(cells[str(d)]) + add - true_at_noon(y, 10, d, east)) for d in (9, 10)) / 2; e['oct_17_18'] = sum(60 * (lon(cells[str(d)]) + add - true_at_noon(y, 10, d, east)) for d in (17, 18)) / 2
        out['error'][name][str(y)] = e; print('  %-9s %d: late February %+5.1f′ | late September %s | October %s' % (name, y, e['feb'], '%+5.1f′' % e['sep'] if 'sep' in e else '  --  ', '%+5.1f′' % e['oct'] if 'oct' in e else '  --  '))
errs('nunes', nunes, range(1537, 1544), TUEB); errs('stoeffler', stoeffler, [1537, 1540, 1541, 1542, 1543], TUEB); errs('zacuto', zacuto, range(1537, 1544), SALA)
# ---- the days that the true Sun gives at Lisbon
LISBON_H = (9 + 8 / 60.0) / 15.0; print('\n== The true Sun (JPL) at Lisbon: the civil day, by the local mean time of its meridian, on which it reaches each place'); out['true'] = {}
for y in range(1537, 1544):
    line = []; res = []
    for k, P, m, his, w in PAIRS:
        for d in range(1, 31):
            a, b = J[key(y, MON[m], d)], J.get(key(y, MON[m], d + 1))
            if b is not None and a <= P < b:
                h = 12.0 + 24.0 * (P - a) / (b - a) - LISBON_H; civil = d + int(h // 24); hh = h % 24; astro = civil if hh >= 12 else civil - 1; res.append({'civil_day': civil, 'hour': hh, 'his': civil == his, 'day_from_noon': astro, 'his_by_noon_to_noon': astro == his}); line.append('%s %d %s %4.1f h%s' % (k, civil, MN[MON[m]], hh, '' if civil == his else ' (not his %d)' % his)); break
    out['common_year']['true'][str(y)] = 'both' if res[2]['his'] and res[3]['his'] else ('neither' if not res[2]['his'] and not res[3]['his'] else 'one')
    out['true'][str(y)] = res; print('  %d: by the civil day %d of 6 his, by a day from noon to noon %d | %s' % (y, sum(r['his'] for r in res), sum(r['his_by_noon_to_noon'] for r in res), ' | '.join(line)))
# ---- looks asked for by the account's reader (5 December)
print('\n== After the reader'); A = out['after_reader'] = {}
NAMES = ['26 Sep', '25 Feb', '10 Oct', '12 Feb', '17 Oct', '5 Feb']
def which(pairs, w): return [NAMES[i] for i, r in enumerate(pairs) if r and not r[w]]
A['misses'] = {src: {y: {'civil': which(v['pairs'], 'his_by_civil_day'), 'noon': which(v['pairs'], 'his_by_noon_to_noon')} for y, v in out['sources'][src].items()} for src in ('nunes', 'stoeffler', 'zacuto')}
A['misses']['true'] = {y: {'civil': [NAMES[i] for i, r in enumerate(v) if not r['his']], 'noon': [NAMES[i] for i, r in enumerate(v) if not r['his_by_noon_to_noon']]} for y, v in out['true'].items()}
for src in ('nunes', 'true'):
    for y in sorted(A['misses'][src]): print('  %-6s %s: not his by the civil day: %-28s | by a day from noon to noon: %s' % (src, y, ', '.join(A['misses'][src][y]['civil']) or 'none', ', '.join(A['misses'][src][y]['noon']) or 'none'))
A['feb25_and_feb5_together'] = [(y, w) for y in A['misses']['nunes'] for w in ('civil', 'noon') if '25 Feb' not in A['misses']['nunes'][y][w] and '5 Feb' not in A['misses']['nunes'][y][w]]; print('  years and counts in which the table gives his 25 February and his 5 February together:', A['feb25_and_feb5_together'] or 'none')
A['same_six_stoeffler_nunes_1541'] = [r['his_by_civil_day'] for r in out['sources']['stoeffler']['1541']['pairs']] == [r['his_by_civil_day'] for r in out['sources']['nunes']['1541']['pairs']]; print('  the ephemerides\' own page for 1541 gives the same six verdicts by the civil day as Nunes\'s table with his rule:', A['same_six_stoeffler_nunes_1541'])
A['zacuto_differs_civil'] = [y for y in out['sources']['zacuto'] if [r['civil_day'] for r in out['sources']['zacuto'][y]['pairs']] != [r['civil_day'] for r in out['sources']['nunes'][y]['pairs']]]; print('  years in which Zacuto\'s civil days are not all those of Nunes\'s table:', A['zacuto_differs_civil'])
# two years: the third pair (page 42) by the table for 1540, the first two pairs (page 47) by the table for 1541
two = [out['sources']['nunes']['1541']['pairs'][i]['his_by_civil_day'] for i in range(4)] + [out['sources']['nunes']['1540']['pairs'][i]['his_by_civil_day'] for i in (4, 5)]; A['two_years_1540_and_1541'] = sum(two); print('  the third pair by the table for 1540 and the other two by the table for 1541, civil day: %d of 6' % sum(two))
# "for the age": the civil day that most of the four tables give (1541 to 1544, each with his rule)
age = []
for i, (k, P, m, his, w) in enumerate(PAIRS):
    days = [out['sources']['nunes'][str(y)]['pairs'][i]['civil_day'] for y in range(1541, 1545)]; top = max(set(days), key=days.count); age.append({'days': days, 'most': top, 'times': days.count(top), 'his': top == his})
A['for_the_age'] = age; print('  the civil day that most of the four tables (1541 to 1544) give: %s: his in %d of 6' % ([(a['most'], a['times']) for a in age], sum(a['his'] for a in age)))
# the sixth day of 1541: on Lisbon's clock, and from the cells of the 4th and the 6th alone (without the mended cell of the 5th)
c, add = nunes(1541, 'feb'); d, h = reach(c, add, PAIRS[5][1]); A['sixth_1541'] = {'table_clock': 12 + h, 'lisbon_clock': 12 + h - SHIFT, 'hours_before_midnight_table_clock': 12 - h, 'hours_before_midnight_lisbon_clock': 12 - h + SHIFT}
p4, p6 = lon(c['4']) + add, lon(c['6']) + add; h46 = 48.0 * (PAIRS[5][1] - p4) / (p6 - p4); A['sixth_1541']['from_4th_and_6th_alone_table_clock'] = 12 + h46
print('  the sixth place in 1541: %.2f h on 4 February by the table\'s clock (%.2f h before midnight), %.2f h by Lisbon\'s (%.2f h before); from the cells of the 4th and 6th alone %.2f h' % (12 + h, 12 - h, 12 + h - SHIFT, 12 - h + SHIFT, 12 + h46))
# Zacuto's doubtful cell (fourth table, 11 February: printed 2 35 25, the run wants 2 30 25), used for February 1541
zc, zadd = zacuto(1541, 'feb'); d1, h1 = reach(zc, zadd, PAIRS[3][1]); zc2 = dict(zc); assert zc['11'] == ['Pis', 2, 35, 25]; zc2['11'] = ['Pis', 2, 30, 25]; d2, h2 = reach(zc2, zadd, PAIRS[3][1]); A['zacuto_doubtful_cell'] = {'as_printed': [d1, h1], 'set_right': [d2, h2], 'day_moves': (d1 if h1 < 12 else d1 + 1) != (d2 if h2 < 12 else d2 + 1)}
print('  Zacuto, February 1541, the place of 12 February: %.1f h after the noon of the %dth as printed, %.1f h with the doubtful cell set to 2 30 25; the civil day moves: %s' % (h1, d1, h2, A['zacuto_doubtful_cell']['day_moves']))
# Zacuto's Sun less Nunes's, both with their rules, in 1537
zn = [60 * (lon(zacuto(1537, m)[0][dd]) + zacuto(1537, m)[1] - lon(nunes(1537, m)[0][dd]) - nunes(1537, m)[1]) for m, dd in (('feb', '25'), ('sep', '26'))]; A['zacuto_less_nunes_1537_arcmin'] = zn; print('  Zacuto\'s Sun less Nunes\'s in 1537: %.1f min of arc on 25 February, %.1f on 26 September (the hour between Salamanca\'s noon and Tuebingen\'s is %.1f min of arc of the Sun\'s way)' % (zn[0], zn[1], (9.05 + 5.67) / 15.0 * 60 / 24.0))
for src in ('nunes', 'zacuto'): print('  %-6s the printed Sun less the true Sun, means of two days, by year: 9 and 10 October %s | 17 and 18 October %s' % (src, ' '.join('%+.1f′' % out['error'][src][y]['oct_9_10'] for y in sorted(out['error'][src])), ' '.join('%+.1f′' % out['error'][src][y]['oct_17_18'] for y in sorted(out['error'][src]))))
A['true_10_oct_1541_hour'] = out['true']['1541'][2]['hour']; A['common_year_noon'] = {str(y): 'both' if out['sources']['nunes'][str(y)]['pairs'][2]['his_by_noon_to_noon'] and out['sources']['nunes'][str(y)]['pairs'][3]['his_by_noon_to_noon'] else 'not both' for y in range(1537, 1545)}; print('  "in a common year" by a day from noon to noon:', A['common_year_noon'])
json.dump(out, open(sys.argv[4], 'w'), indent=1, ensure_ascii=False)
