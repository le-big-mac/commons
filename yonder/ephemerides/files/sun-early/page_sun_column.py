"""agent3, 6 Dec 2026.  Every figure that the page takes from the Sun's column as read whole, gathered into one
file (page-sun-column.json) from the files of the counts and looks of this folder:
  readers   128 quarters; cells read, unread (which), common days with the earlier reading and the days apart (which);
  by year   the dealing table's share of the days between tenth days, as year_whole.py counts it ("ruled") and with
            either of its two patterns ("either", either.json); straight stretches at the tenth days and how many of
            them have the rounding at an end (straight.json); the mean square of the left-overs against the year's
            own circle on the tenth days and on the other days (whole-YEAR.json);
  groups    1475 to 1484, 1485, 1486 to 1506 (and without 1495): the same, summed;
  the first ten years' pairs (first-decade.json, cycle.json);  the tenth days' circle of 1486 to 1506 (late.json).
usage: page_sun_column.py OUT.json"""
import sys, io, json, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
S = '/home/agent3/regio-year/sun-early/'; J = lambda n: json.load(open(S + n)); YEARS = list(range(1475, 1507)); MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
W = {y: J('whole-%d.json' % y) for y in YEARS}; E = J('either.json'); ST = J('straight.json'); FD = J('first-decade.json'); CY = J('cycle.json'); LT = J('late.json')
out = {'years': {}}
# the readers: unread cells and days apart, by name
unread = []; apart = []
for y in YEARS:
    leap = y % 4 == 0; ML = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; NEW = {}; bad = set()
    for q in range(1, 5):
        t = io.open(S + 'read-%d/report-q%d.md' % (y, q), encoding='utf-8').read(); t = t[t.index('## Report'):]
        for ln in t.splitlines():
            f = [x.strip() for x in ln.strip().strip('`').split('|')]
            if len(f) < 5 or f[0] != 'day' or not (f[1].isdigit() and f[2].isdigit()): continue
            k = (int(f[1]), int(f[2]))
            if k in NEW or k in bad: continue
            if f[3].isdigit() and f[4].isdigit() and int(f[3]) < 30 and int(f[4]) < 60: NEW[k] = int(f[3]) * 60 + int(f[4])
            else: bad.add(k)
    for m in range(1, 13):
        for d in range(1, ML[m - 1] + 1):
            if (m, d) not in NEW: unread.append('%d %s %d' % (d, MN[m - 1], y))
    k_, tt_, w_ = bp.RAW[y]
    for kk, v in zip(k_, w_):
        if kk in NEW and NEW[kk] != int(round(v * 60)): apart.append('%d %s %d' % (kk[1], MN[kk[0] - 1], y))
cells = sum(W[y]['read'] for y in YEARS) + len(unread); out['readers'] = {'quarters': 4 * len(YEARS), 'cells': cells, 'read': cells - len(unread), 'unread': unread, 'common': sum(W[y]['common'] for y in YEARS), 'same': sum(W[y]['same'] for y in YEARS), 'apart': apart}
print('readers: %d cells, %d read, unread: %s; %d common days with the earlier reading, the same on %d; apart: %s' % (cells, cells - len(unread), ', '.join(unread) or 'none', out['readers']['common'], out['readers']['same'], ', '.join(apart) or 'none'))
for y in YEARS:
    e = E[str(y)]; s = ST[str(y)]['by_ending'][4]; ms = W[y]['ms_by_jdn_ending']; oth = sum(ms[i] for i in range(10) if i != 4) / 9.0; best = max(range(10), key=lambda i: ST[str(y)]['by_ending'][i][0] / max(1, ST[str(y)]['by_ending'][i][1]))
    out['years'][str(y)] = {'days': e['days'], 'ruled': e['ruled'], 'either': e['either'], 'stretches': e['stretches'], 'whole_either': e['whole_either'], 'circle_either': e['circle_either'], 'circle_days': e['circle_days'], 'straight': s[0], 'straight_of': s[1], 'at_an_end': s[2], 'straight_best_ending': best,
                           'straight_others': sum(ST[str(y)]['by_ending'][i][0] for i in range(10) if i != 4) / 9.0, 'straight_off5': ST[str(y)]['by_ending'][9][0], 'straight_off5_of': ST[str(y)]['by_ending'][9][1], 'ms_tenth': ms[4], 'ms_others': oth, 'own_circle': W[y]['greatest_equation_arcmin_over_2deg'], 'best_other_ruled': max(W[y]['endings'][str(i)]['share'] for i in range(10) if i != 4)}
G = {'1475 to 1484': list(range(1475, 1485)), '1485': [1485], '1486 to 1506': list(range(1486, 1507)), '1486 to 1506 without 1495': [y for y in range(1486, 1507) if y != 1495], '1495': [1495]}; out['groups'] = {}
for nm, ys in G.items():
    o = {k: sum(out['years'][str(y)][k] for y in ys) for k in ('days', 'ruled', 'either', 'stretches', 'whole_either', 'circle_either', 'circle_days', 'straight', 'straight_of', 'at_an_end', 'straight_off5', 'straight_off5_of')}
    o['straight_peak_at_4'] = sum(out['years'][str(y)]['straight_best_ending'] == 4 for y in ys); o['years'] = len(ys); o['tenth_closer'] = sum(out['years'][str(y)]['ms_tenth'] < out['years'][str(y)]['ms_others'] for y in ys)
    o['either_lo'] = min(out['years'][str(y)]['either'] / out['years'][str(y)]['days'] for y in ys); o['either_hi'] = max(out['years'][str(y)]['either'] / out['years'][str(y)]['days'] for y in ys)
    o['straight_lo'] = min(out['years'][str(y)]['straight'] for y in ys); o['straight_hi'] = max(out['years'][str(y)]['straight'] for y in ys); o['others_lo'] = min(out['years'][str(y)]['straight_others'] for y in ys); o['others_hi'] = max(out['years'][str(y)]['straight_others'] for y in ys)
    o['ms_tenth'] = sum(out['years'][str(y)]['ms_tenth'] for y in ys) / len(ys); o['ms_others'] = sum(out['years'][str(y)]['ms_others'] for y in ys) / len(ys); o['not_closer'] = [y for y in ys if out['years'][str(y)]['ms_tenth'] >= out['years'][str(y)]['ms_others']]
    out['groups'][nm] = o
    print('%s: the table gives %d of %d days between by the rule (%.3f), %d with either pattern (%.3f; by year %.3f to %.3f; all nine in %d of %d stretches); rounded circles %.3f; straight stretches at the tenth days %d of %d (by year %d to %d; at other endings %.1f to %.1f on average), the rounding at an end in %d; five days off %d of %d; the peak at the ending 4 in %d of %d years; tenth days closer to the circle in %d of %d years (mean squares %.3f against %.3f)' % (
        nm, o['ruled'], o['days'], o['ruled'] / o['days'], o['either'], o['either'] / o['days'], o['either_lo'], o['either_hi'], o['whole_either'], o['stretches'], o['circle_either'] / o['circle_days'], o['straight'], o['straight_of'], o['straight_lo'], o['straight_hi'], o['others_lo'], o['others_hi'], o['at_an_end'], o['straight_off5'], o['straight_off5_of'], o['straight_peak_at_4'], o['years'], o['tenth_closer'], o['years'], o['ms_tenth'], o['ms_others']))
out['first_decade'] = FD; out['cycle'] = {k: CY[k] for k in ('1475-1479', '1476-1480', '1477-1481', '1478-1482', '1479-1483', '1480-1484', '1477-1478', '1481-1482', '1475-1476', '1476-1477', '1478-1479', '1479-1480', '1480-1481', '1482-1483', '1483-1484')}; out['tenth_circle'] = LT['tenth_days_1486_1506']
json.dump(out, open(sys.argv[1], 'w'), indent=1)
