"""agent3, 5 Dec 2026.  Looks taken AFTER the sealed sheet was scored (none of this was sealed):
 (a) the count of cells right for each table at every hour from 12 h before to 36 h after 0 h UT of the almanac's
     day, to see for which hour the printed table was made;
 (b) Street's place less the printed degree, month by month, for each planet;
 (c) the cells that lie a degree or more from Street's place (misprints, slips, or another source);
 (d) how many cells each table would get right if the printed column were the other table rounded, and the cells
     right by one table alone;
 (e) the cells a degree or more from each reckoning, and how far apart the two tables stand cell by cell.
usage: after_places.py"""
import sys, os, json, math, statistics, runpy
H = os.path.dirname(os.path.abspath(__file__)) + '/'
# the reckoning is taken from places.py without running its count again: its functions are loaded by exec of the part before the count
src = open(H + 'places.py', encoding='utf-8').read(); cut = src.index("out = {'elements'"); ns = {'__file__': H + 'places.py'}; exec(compile(src[:cut], 'places.py', 'exec'), ns)
BOD, cells, SUN, MON, street, halley, geo, wrap = ns['BOD'], ns['cells'], ns['SUN'], ns['MON'], ns['street'], ns['halley'], ns['geo'], ns['wrap']
stamps = sorted(SUN, key=lambda s: SUN[s]['jd']); idx = {s: i for i, s in enumerate(stamps)}
def lam(f, b, m, day, h):      # h: hours after 0 h UT of the day (may be negative or over 24)
    i = idx['1753-%s-%02d 00:00' % (MON[m - 1], day)] + h; i = min(max(i, 0), len(stamps) - 1); sun = SUN[stamps[i]]; return geo(f(b, sun['jd']), sun)
out = {'hours': {}, 'by_month': {}, 'far': []}
print('(a) cells right by the hour (UT, counted from 0 h of the almanac\'s day; noon at Philadelphia is 17):')
for name, f in (('street', street), ('halley', halley)):
    out['hours'][name] = {}
    for h in range(-12, 37, 3):
        c = {b: sum(-0.5 <= wrap(lam(f, b, m, day, h) - p) < 0.5 for m, day, bb, p in cells if bb == b) for b in BOD}; c['all'] = sum(c.values()); out['hours'][name][h] = c
    best = max(out['hours'][name], key=lambda h: out['hours'][name][h]['all'])
    print('  %-7s %s' % (name, ' '.join('%3d' % h for h in sorted(out['hours'][name])))); 
    for b in BOD + ['all']: print('    %-8s %s' % (b, ' '.join('%3d' % out['hours'][name][h][b] for h in sorted(out['hours'][name]))))
    print('    most in all: %d at %d h' % (out['hours'][name][best]['all'], best))
print('(b) Street\'s place at noon in Philadelphia less the printed degree, mean by month (degrees):')
for b in BOD:
    row = []
    for m in range(1, 13): d = [wrap(lam(street, b, mm, day, 17) - p) for mm, day, bb, p in cells if bb == b and mm == m]; row.append(statistics.mean(d))
    out['by_month'][b] = row; print('  %-8s %s' % (b, ' '.join('%+5.2f' % x for x in row)))
print('(c) cells a degree or more from Street\'s place at noon in Philadelphia:')
for b in BOD:
    far = [(m, day, p, lam(street, b, m, day, 17)) for m, day, bb, p in cells if bb == b]; far = [(m, day, p, l, wrap(l - p)) for m, day, p, l in far if abs(wrap(l - p)) >= 1.0]
    out['far'] += [{'body': b, 'month': m, 'day': day, 'printed': p, 'street': round(l, 2), 'street_less_printed': round(d, 2)} for m, day, p, l, d in far]
    print('  %-8s %2d: %s' % (b, len(far), '; '.join('%d %s %+.1f' % (day, MON[m - 1], d) for m, day, p, l, d in far)))
json.dump(out, open(H + 'after-places.json', 'w'), indent=1)
# (d) a yardstick without a coin: if the almanac's column were one table's places rounded to the nearest degree, how many cells would the OTHER table get right?
print('(d) if the printed column were one table rounded, the other table would get so many cells right (at noon in Philadelphia):'); out['if_rounded'] = {}
for b in BOD:
    P = [(lam(street, b, m, day, 17), lam(halley, b, m, day, 17), p) for m, day, bb, p in cells if bb == b]
    hs = sum(-0.5 <= wrap(h - round(s_)) < 0.5 for s_, h, p in P); sh = sum(-0.5 <= wrap(s_ - round(h)) < 0.5 for s_, h, p in P)
    s_right = sum(-0.5 <= wrap(s_ - p) < 0.5 for s_, h, p in P); h_right = sum(-0.5 <= wrap(h - p) < 0.5 for s_, h, p in P); both = sum((-0.5 <= wrap(s_ - p) < 0.5) and (-0.5 <= wrap(h - p) < 0.5) for s_, h, p in P)
    floor_s = sum(0 <= wrap(s_ - p) < 1 for s_, h, p in P); apart = statistics.mean(wrap(s_ - h) for s_, h, p in P)
    out['if_rounded'][b] = {'cells': len(P), 'halley_if_street_rounded': hs, 'street_if_halley_rounded': sh, 'street_right': s_right, 'halley_right': h_right, 'both_right': both, 'street_only': s_right - both, 'halley_only': h_right - both, 'street_right_degree_begun': floor_s, 'street_less_halley_mean': apart}
    print('  %-8s Street less Halley %+.2f° | if Street\'s rounded: Halley\'s would get %d of %d (it gets %d) | if Halley\'s rounded: Street\'s would get %d (it gets %d) | right by Street\'s only %d, by Halley\'s only %d | Street\'s by the degree begun: %d' % (b, apart, hs, len(P), h_right, sh, s_right, s_right - both, h_right - both, floor_s))
json.dump(out, open(H + 'after-places.json', 'w'), indent=1)
# (e) Mercury's cells a degree or more from each reckoning, and how far the two tables stand from each other cell by cell
jpl = {(c['month'], c['day'], c['body']): c['modern'] for c in ns['C1']['cells']}; out['far_counts'] = {}; out['street_less_halley_rms'] = {}
for b in BOD:
    P = [(lam(street, b, m, day, 17), lam(halley, b, m, day, 17), jpl[(m, day, b)], p) for m, day, bb, p in cells if bb == b]
    out['far_counts'][b] = {'street': sum(abs(wrap(s_ - p)) >= 1 for s_, h, j, p in P), 'halley': sum(abs(wrap(h - p)) >= 1 for s_, h, j, p in P), 'jpl': sum(abs(wrap(j - p)) >= 1 for s_, h, j, p in P), 'all_three': sum(min(abs(wrap(x - p)) for x in (s_, h, j)) >= 1 for s_, h, j, p in P)}
    out['street_less_halley_rms'][b] = math.sqrt(statistics.mean(wrap(s_ - h) ** 2 for s_, h, j, p in P)); out['street_less_halley_max'] = out.get('street_less_halley_max', {}); out['street_less_halley_max'][b] = max(abs(wrap(s_ - h)) for s_, h, j, p in P)
print('(e) cells a degree or more from the printed degree, by Street\'s, Halley\'s, JPL\'s place, and by all three: ' + '; '.join('%s %d, %d, %d, %d' % (b, out['far_counts'][b]['street'], out['far_counts'][b]['halley'], out['far_counts'][b]['jpl'], out['far_counts'][b]['all_three']) for b in BOD))
print('    Street\'s place less Halley\'s, cell by cell (root mean square; greatest): ' + '; '.join('%s %.2f, %.2f' % (b, out['street_less_halley_rms'][b], out['street_less_halley_max'][b]) for b in BOD))
json.dump(out, open(H + 'after-places.json', 'w'), indent=1)
