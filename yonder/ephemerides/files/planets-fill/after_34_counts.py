"""agent3, 7 Dec 2026.  My own count of what the page's referee found at its thirty-fourth look
(reader-32/report-reader-34.md): how the difference D of venus_places.py (the almanac's Venus less Locus, less the
book's mean Sun at the round's beginning) moves with the shift, with the mix (1484), and with the Sun's circle (the
far point of the thirty-two-year fit, sun-year/fit.out: 0 degrees 54.9 minutes of Cancer in mid-1475, moving 0.0108
of a degree a year); the shift at which D vanishes in each round, and where that puts the tables' zero against the
modern one (after-33-counts.json); and Venus and the Sun on the two first days as printed.
Uses venus_places.py's own text.     usage: after_34_counts.py OUT.json"""
import io, sys, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'venus_places.py', encoding='utf-8').read(); a = src.index('import io, sys, json, math, csv, statistics, contextlib'); b = src.index("out = {}\nfor name, n, folder"); OUT = sys.argv[1]; g = {}; sys.argv = ['x', '/dev/null']
exec(src[a:b], g)
import math
def Dval(n, folder, sa, sb, f, d, far=None):
    ns, fixed = g['g0']['load'](n, folder, sa, sb); V, s, Lc = ns['V'], ns['s'], ns['Lc']; days = [x for x in list(range(0, 191, 10)) + list(range(390, 561, 10)) if s + x in V]
    left = [(V[s + x] - ((1 - f) * Lc(sa, x + d) + f * Lc(sb, x + d))) % 1800.0 for x in days]; ref = left[0]; left = [ref + ((x - ref + 900.0) % 1800.0 - 900.0) for x in left]; K = statistics.median(left)
    if far is not None: g['A'] = far
    ms, true = g['mean_sun'](s); g['A'] = 91.21; right = (ms - d * g['RATE']) * 60.0
    return ((K - right + 900.0) % 1800.0) - 900.0, V[s] % 1800, g['SUN'][s]
R84 = (0, 'read-bianchini-venus', 'v320', 'v330'); R90 = (4, 'read-bianchini-venus-2', 'v550', 'v000'); out = {}
far = lambda year: 90.0 + 54.9 / 60.0 + 0.0108 * (year - 1475.5)
out['1484'] = {'D': round(Dval(*R84, 0.60, 0.75)[0], 2), 'D_at_0.70': round(Dval(*R84, 0.60, 0.70)[0], 2), 'D_at_0.80': round(Dval(*R84, 0.60, 0.80)[0], 2), 'D_mix_0.67': round(Dval(*R84, 0.67, 0.75)[0], 2), 'D_mix_0.70': round(Dval(*R84, 0.70, 0.75)[0], 2), 'far_point': round(far(1484.03), 2), 'D_other_circle': round(Dval(*R84, 0.60, 0.75, far(1484.03))[0], 2)}
out['1490'] = {'D': round(Dval(*R90, 0.0, 0.05)[0], 2), 'D_at_0.00': round(Dval(*R90, 0.0, 0.0)[0], 2), 'D_at_0.12': round(Dval(*R90, 0.0, 0.12)[0], 2), 'far_point': round(far(1490.42), 2), 'D_other_circle': round(Dval(*R90, 0.0, 0.05, far(1490.42))[0], 2)}
for name, R, f in (('1484', R84, 0.60), ('1490', R90, 0.0)):
    best = min((abs(Dval(*R, f, k / 100.0)[0]), k / 100.0) for k in range(0, 101)); out[name]['shift_where_D_vanishes'] = best[1]
    _, ven, sun = Dval(*R, f, 0.0); out[name]['venus_first_day'] = '%d;%02d' % (ven // 60, ven % 60); out[name]['sun_first_day'] = '%d;%02d' % (sun // 60, sun % 60); out[name]['venus_from_sun_minutes'] = abs(int(ven) - int(sun))
Z = json.load(open(D + 'after-33-counts.json'))['zero']['after_noon_days']; out['tables_zero_before_modern'] = [round(out['1484']['shift_where_D_vanishes'] + float(Z['0']), 2), round(out['1490']['shift_where_D_vanishes'] + float(Z['4']), 2)]
for k in ('1484', '1490'): print(k, json.dumps(out[k]))
print('the tables\' zero before the modern one, by the shifts at which D vanishes: %s' % out['tables_zero_before_modern'])
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER 34 COUNTS DONE')
