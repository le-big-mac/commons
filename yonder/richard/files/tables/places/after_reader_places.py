"""agent3, 5 Dec 2026.  The figures that the reader of the section on the monthly table reckoned by hand
(report-reader.md), made again by program before they go into the note: where in the year the cells lie that only
one table gets right; the printed Jupiter against JPL's and Street's by parts of the year; Jupiter's cells of May
and the test of a slip of one row; the counts by "the degree begun" for Halley's; Mercury's runs.
usage: after_reader_places.py"""
import os, json, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(H + 'places.py', encoding='utf-8').read(); cut = src.index("out = {'elements'"); ns = {'__file__': H + 'places.py'}; exec(compile(src[:cut], 'places.py', 'exec'), ns)
BOD, cells, SUN, MON, street, halley, geo, wrap = ns['BOD'], ns['cells'], ns['SUN'], ns['MON'], ns['street'], ns['halley'], ns['geo'], ns['wrap']
jpl = {(c['month'], c['day'], c['body']): c['modern'] for c in ns['C1']['cells']}
def at(f, b, m, day): sun = SUN['1753-%s-%02d 17:00' % (MON[m - 1], day)]; return geo(f(b, sun['jd']), sun)
R = {b: [(m, day, p, at(street, b, m, day), at(halley, b, m, day), jpl[(m, day, b)]) for m, day, bb, p in cells if bb == b] for b in BOD}; ok = lambda x, p: -0.5 <= wrap(x - p) < 0.5; out = {}
def part(b, months):
    C = [r for r in R[b] if r[0] in months]; return {'cells': len(C), 'street': sum(ok(s, p) for m, d, p, s, h, j in C), 'halley': sum(ok(h, p) for m, d, p, s, h, j in C), 'street_only': sum(ok(s, p) and not ok(h, p) for m, d, p, s, h, j in C), 'halley_only': sum(ok(h, p) and not ok(s, p) for m, d, p, s, h, j in C),
                                                     'printed_less_jpl': statistics.mean(wrap(p - j) for m, d, p, s, h, j in C), 'printed_less_street': statistics.mean(wrap(p - s) for m, d, p, s, h, j in C)}
out['saturn'] = {'jun_oct': part('saturn', range(6, 11)), 'other': part('saturn', [1, 2, 3, 4, 5, 11, 12])}; out['jupiter'] = {'jan_jun': part('jupiter', range(1, 7)), 'jul_dec': part('jupiter', range(7, 13)), 'jan_mar': part('jupiter', range(1, 4))}
for b in ('saturn', 'jupiter'):
    for k, v in out[b].items(): print('%-8s %-8s cells %2d | right by Street\'s %2d, by Halley\'s %2d | by Street\'s only %2d, by Halley\'s only %2d | the printed degree less JPL %+.2f, less Street\'s %+.2f' % (b, k, v['cells'], v['street'], v['halley'], v['street_only'], v['halley_only'], v['printed_less_jpl'], v['printed_less_street']))
may = [r for r in R['jupiter'] if r[0] == 5] + [r for r in R['jupiter'] if (r[0], r[1]) == (6, 1)]; out['jupiter_may'] = [{'month': m, 'day': d, 'printed': p, 'street_less_printed': round(wrap(s - p), 2)} for m, d, p, s, h, j in may]
seq = [r for r in R['jupiter'] if (r[0] == 4 and r[1] == 27) or r in may]; late = [round(s) % 360 for m, d, p, s, h, j in seq[:-1]]; printed = [p for m, d, p, s, h, j in seq[1:]]; out['slip'] = {'street_one_row_late': late, 'printed': printed, 'agree': sum(a == b for a, b in zip(late, printed))}
print('Jupiter, 2 May to 1 June: Street\'s place less the printed degree: %s' % ', '.join('%+.2f' % x['street_less_printed'] for x in out['jupiter_may']))
print('   set one row late, Street\'s nearest degrees are %s; the print has %s: %d of %d agree' % (late, printed, out['slip']['agree'], len(printed)))
out['degree_begun'] = {b: {'street': sum(0 <= wrap(s - p) < 1 for m, d, p, s, h, j in R[b]), 'halley': sum(0 <= wrap(h - p) < 1 for m, d, p, s, h, j in R[b])} for b in BOD}
print('right by "the degree begun": ' + '; '.join('%s Street\'s %d, Halley\'s %d' % (b, out['degree_begun'][b]['street'], out['degree_begun'][b]['halley']) for b in BOD))
far = [(m, d) for m, d, p, s, h, j in R['mercury'] if min(abs(wrap(x - p)) for x in (s, h, j)) >= 1]; out['mercury_far'] = far; print('Mercury\'s %d cells a degree or more from all three: %s' % (len(far), ', '.join('%d %s' % (d, MON[m - 1]) for m, d in far)))
oth = {b: (sum(ok(s, p) and not ok(h, p) for m, d, p, s, h, j in R[b]), sum(ok(h, p) and not ok(s, p) for m, d, p, s, h, j in R[b])) for b in ('mars', 'venus', 'mercury')}; out['other_three_only'] = {'street': sum(v[0] for v in oth.values()), 'halley': sum(v[1] for v in oth.values())}
print('Mars, Venus and Mercury together: right by Street\'s only %d, by Halley\'s only %d' % (out['other_three_only']['street'], out['other_three_only']['halley']))
json.dump(out, open(H + 'after-reader-places.json', 'w'), indent=1)
