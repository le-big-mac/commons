"""looks.py -- looks after the two sheets (on no sheet), rewritten after the checker's and the plain reader's reports:
  the books (the corrected table, books.tsv) beside the sky of their years; the first sheet's lines again under other readings of the
  books I doubt or could have taken otherwise; the figures that books give for a NAMED year beside the sky of that year; the eight
  positions by the books' own marks (marks.py), the four between by the line at its middle, for 1574 and for the best-fitting year; the
  four between under three readings; the fit under six readings of the positions; which of the eight numbers carry the year, the years
  in which the sky rounds to the rule's four large numbers, and rules made by rounding the sky of known years put through the same fit
  (the checker's second look); the east's and the west's own years; what observers named in the books found, against my sky.
Every line that begins FIG is a figure for make-numbers.py.  The sky is printed to a thousandth of a minute so that it is rounded once."""
import math, os, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, U)
import looks3, marks, score, score2, sky, stars
truth = score.truth_fn(); B = score.read_books(U + 'books.tsv'); B0 = score.read_books(U + 'books-as-scored.tsv')
sky_at = lambda y: 60 * sky.polar_distance(stars.POLARIS, y)
print('== each book with a stated distance beside the sky of its year (minutes of arc)')
for r in B:
    if r['minutes'] is not None: print('BOOK | %s | %d | %s | %d | %.3f | %+.3f | %s' % (r['id'], r['year'], r['author'], r['minutes'], truth(r['year']), r['minutes'] - truth(r['year']), r['kind']))
print('== the first sheet\'s lines 4 to 9 under other readings (a look, not a score)')
MEANT = {'A08582': 153, 'A51553': 210}
ALT = [
 ('as scored again on the corrected table, by the letter', B, {}),
 ('as first scored, before the checker found the hidden row (Waghenaer 1588)', B0, {}),
 ('without the two doubted figures', B, {'A08582': None, 'A51553': None}),
 ('the two doubted figures as I think they were meant (87 degrees 27 minutes; 3 degrees 30 minutes)', B, dict(MEANT)),
 ('as meant, and Blagrave 1596 with his "some 3 1/2 degree"', B, dict(MEANT, A16195=210)),
 ('as meant, and Blagrave 1596 with his declination as printed (88 degrees 24 minutes)', B, dict(MEANT, A16195=96)),
 ('as meant, and Turnbull 1585 with the 4 degrees 9 minutes that his two figures imply', B, dict(MEANT, A14030=249)),
 ('as meant, and Blaeu 1612 with the distance that his table rests on by the checker\'s fit (about 168 minutes)', B, dict(MEANT, A16189=168)),
 ('as meant, and Colom 1654 with the 2 degrees 42 minutes of his worked example', B, dict(MEANT, A80180=162)),
]
for k, (name, base, ch) in enumerate(ALT):
    bb = [dict(r, minutes=ch[r['id']]) if r['id'] in ch else r for r in base]
    ls = score.lines(bb, truth); n = sum(1 for r in bb if r['minutes'] is not None)
    print('ALT | %d | %s | %d | %s' % (k, name, n, ' | '.join('%s' % v.lower() for kk, v, w in ls if kk >= 4)))
    if k == 3:
        d = sorted(r['minutes'] - truth(r['year']) for r in bb if r['minutes'] is not None); med = d[len(d) // 2] if len(d) % 2 else (d[len(d) // 2 - 1] + d[len(d) // 2]) / 2
        print('FIG meant_books %d' % n); print('FIG meant_median %.1f' % med); print('FIG meant_above10 %d' % sum(1 for x in d if x > 10)); print('FIG meant_within10 %d' % sum(1 for x in d if abs(x) <= 10)); print('FIG meant_below10 %d' % sum(1 for x in d if x < -10))
        early = [r for r in bb if r['minutes'] is not None and r['year'] < 1600]; late = [r for r in bb if r['minutes'] is not None and r['year'] >= 1600]
        print('FIG early_n %d' % len(early)); print('FIG early_lo %d' % min(r['minutes'] for r in early)); print('FIG early_hi %d' % max(r['minutes'] for r in early)); print('FIG early_210 %d' % sum(1 for r in early if r['minutes'] >= 210))
        print('FIG early_sky_hi %.3f' % max(truth(r['year']) for r in early)); print('FIG early_sky_lo %.3f' % min(truth(r['year']) for r in early))
        print('FIG early_greatest %d' % sum(1 for r in early if r['kind'] == 'greatest'))
        print('FIG late_n %d' % len(late)); print('FIG late_within10 %d' % sum(1 for r in late if abs(r['minutes'] - truth(r['year'])) <= 10)); print('FIG late_within5 %d' % sum(1 for r in late if abs(r['minutes'] - truth(r['year'])) <= 5))
print('== figures that a book gives for a NAMED year, beside the sky of that year')
DATED = [('A14624', 'L. J. Waghenaer, The Mariners Mirrour (in English)', 1588, 'the beginning of 1588', 1588.0, 209), ('B00108', 'E. Gunter, De sectore et radio', 1623, '1625', 1625.5, 160),
         ('A08582', 'W. Oughtred, The Circles of Proportion (as I think it was meant)', 1633, '1650', 1650.5, 153), ('A80180', 'J. A. Colom, The Lighting Colomne (in English)', 1654, '1625', 1625.5, 162),
         ('A80180', 'the same', 1654, '1645', 1645.5, 155), ('A80180', 'the same', 1654, '1655', 1655.5, 152), ('A51768', 'E. Sherburne, The Sphere of Marcus Manilius', 1675, '1700 completed', 1701.0, 137)]
for id_, who, printed, forw, y, m in DATED: print('DATED | %s | %s | %d | %s | %d | %.3f | %+.3f' % (id_, who, printed, forw, m, sky_at(y), m - sky_at(y)))
print('== the eight positions by the books\' marks (north and south: one azimuth; east and west: equal height; the four between: the line to the Guard halfway between upright and level, judged at its middle as those marks are): the rule, the sky of 1574 at latitude 50, the sky of the best year at latitude 40')
YEARS = range(1300, 1701)
def table(fn): return {y: fn(y) for y in YEARS}
def rms(off, ks=None, rule=None): ks = ks or tuple(score2.RULE); rule = rule or score2.RULE; return math.sqrt(sum((rule[b] - off[b]) ** 2 for b in ks) / len(ks))
def best(O, ks=None, rule=None):
    f = {y: rms(O[y], ks, rule) for y in O}; by = min(f, key=lambda y: (f[y], y)); ok = [y for y in f if f[y] <= f[by] + 2.0]; return by, f[by], min(ok), max(ok), f
# three readings of the four between: the line judged at its middle (this write-up and the page), where it leaves the star (my first), the two Guards (the Spanish books' mark)
M40 = table(lambda y: marks.offsets(y, 40, half='middle')); M50 = table(lambda y: marks.offsets(y, 50, half='middle'))
S40 = table(lambda y: marks.offsets(y, 40)); S50 = table(lambda y: marks.offsets(y, 50))
G40 = table(lambda y: marks.offsets(y, 40, half='guards')); G50 = table(lambda y: marks.offsets(y, 50, half='guards'))
by, br, lo, hi, f40 = best(M40); o74 = M50[1574]; ob = M40[by]
for b in sorted(score2.RULE): print('POS | %s | %d | %.3f | %+.3f | %.3f | %+.3f' % (score2.NAME[b], score2.RULE[b], o74[b], o74[b] - score2.RULE[b], ob[b], ob[b] - score2.RULE[b]))
print('FIG best_year %d' % by); print('FIG best_rms %.1f' % br); print('FIG best_span_lo %d' % lo); print('FIG best_span_hi %d' % hi); print('FIG rms_1574_lat40 %.1f' % f40[1574]); print('FIG rms_1574_lat50 %.1f' % rms(o74))
BIG, SMALL = (0, 45, 180, 225), (90, 135, 270, 315)
print('== which numbers carry the year (the books\' marks): all eight, the four large (north, north-east, south, south-west), the four small')
for lat, O in ((40, M40), (50, M50)):
    for name, ks in (('all', None), ('large', BIG), ('small', SMALL)):
        y_, r_, lo_, hi_, f_ = best(O, ks); print('PART | %d | %s | %d | %.1f | %d | %d' % (lat, name, y_, r_, lo_, hi_))
        print('FIG part_%s_%d_year %d' % (name, lat, y_)); print('FIG part_%s_%d_rms %.1f' % (name, lat, r_)); print('FIG part_%s_%d_lo %d' % (name, lat, lo_)); print('FIG part_%s_%d_hi %d' % (name, lat, hi_))
yl = best(M40, BIG)[0]; ol = M40[yl]
print('== the four between under three readings, latitude 50: the rule; the sky by the line at its middle, by the line where it leaves the star, by the two Guards')
for y in (1574, 1692):
    for b in (45, 135, 225, 315): print('HALF | %d | %s | %d | %.3f | %.3f | %.3f' % (y, score2.NAME[b], score2.RULE[b], M50[y][b], S50[y][b], G50[y][b]))
    for tag, O in (('mid', M50), ('star', S50), ('guards', G50)):
        d = {b: O[y][b] - score2.RULE[b] for b in score2.RULE}; w = max(d, key=lambda b: abs(d[b]))
        print('FIG worst_%s_%d %.1f' % (tag, y, abs(d[w]))); print('FIG worst_%s_pos_%d %s' % (tag, y, score2.NAME[w])); print('FIG over30_%s_%d %d' % (tag, y, sum(1 for b in d if abs(d[b]) > 30)))
print('== the years in which the sky, rounded to half degrees, gives the rule\'s four large numbers; and rules made by rounding the sky of known years, put through the fit of the four large numbers')
half_deg = lambda x: 30 * math.floor(x / 30 + 0.5)
for lat, tabs in ((40, (('mid', M40), ('star', S40), ('guards', G40))), (50, (('mid', M50), ('star', S50), ('guards', G50)))):
    for tag, O in tabs:
        ys = [y for y in YEARS if all(half_deg(O[y][b]) == score2.RULE[b] for b in BIG)]; assert ys == list(range(ys[0], ys[-1] + 1)), (lat, tag)
        print('ROUND | %d | %s | %d | %d' % (lat, tag, ys[0], ys[-1])); print('FIG round_%s_%d_lo %d' % (tag, lat, ys[0])); print('FIG round_%s_%d_hi %d' % (tag, lat, ys[-1]))
        # and the years in which ALL EIGHT numbers are the sky's, rounded to half degrees
        print('FIG round_all8_%s_%d %d' % (tag, lat, sum(1 for y in YEARS if all(half_deg(O[y][b]) == score2.RULE[b] for b in score2.RULE))))
# the north and the south alone, which the books mark themselves (the same under every reading of the four between)
for lat, O in ((40, M40), (50, M50)):
    ys = [y for y in YEARS if all(half_deg(O[y][b]) == score2.RULE[b] for b in (0, 180))]; assert ys == list(range(ys[0], ys[-1] + 1)), lat
    print('ROUND | %d | north and south alone | %d | %d' % (lat, ys[0], ys[-1])); print('FIG round_ns_%d_lo %d' % (lat, ys[0])); print('FIG round_ns_%d_hi %d' % (lat, ys[-1]))
# the east alone and the west alone (the books' mark: equal height): the years in which the sky rounds to the rule's number (the years tried end at 1700)
for lat, O in ((40, M40), (50, M50)):
    for name, b in (('east', 90), ('west', 270)):
        ys = [y for y in YEARS if half_deg(O[y][b]) == score2.RULE[b]]; assert ys == list(range(ys[0], ys[-1] + 1)), (lat, name)
        print('ROUND | %d | the %s alone | %d | %d' % (lat, name, ys[0], ys[-1])); print('FIG round_%s_%d_lo %d' % (name, lat, ys[0])); print('FIG round_%s_%d_hi %d' % (name, lat, ys[-1]))
for y in (1440, 1460, 1480, 1500):
    made = {b: half_deg(M40[y][b]) for b in score2.RULE}; y_, r_, lo_, hi_, f_ = best(M40, BIG, made)
    print('MADE | %d | %s | %d | %.1f | %d | %d' % (y, ', '.join('%g' % (abs(made[b]) / 60) for b in BIG), y_, r_, lo_, hi_))
print('== the year in which the rule\'s number for the east, and for the west, is the sky\'s (the books\' mark: equal height)')
for lat, O in ((40, M40), (50, M50)):
    for name, b in (('east', 90), ('west', 270)):
        yy = min(YEARS, key=lambda y: abs(O[y][b] - score2.RULE[b])); assert 1300 < yy < 1700 and abs(O[yy][b] - score2.RULE[b]) < 0.5, (lat, name, yy)
        print('OWN | %d | %s | %d | %.2f' % (lat, name, yy, O[yy][b] - score2.RULE[b])); print('FIG %s_right_%d %d' % (name, lat, yy))
# how far the rule's east (one and a half degrees under) is from the sky's, latitude 40, across the years that the fit cannot tell apart
eo = {y: abs(M40[y][90]) - 90 for y in range(1460, 1541)}; print('FIG east_off_lo %.0f' % min(eo.values())); print('FIG east_off_hi %.0f' % max(eo.values()))
print('LARGE | %d | 40 | %s' % (yl, ' | '.join('%s %.3f (the rule %d)' % (score2.NAME[b], ol[b], score2.RULE[b]) for b in sorted(score2.RULE))))
print('== the fit under six readings of the positions, latitude 40: the best year, its root mean square, the root mean square in 1574')
READ = [('east and west by equal height, the four between by the line at its middle (the reading of this write-up and of the page)', M40),
        ('the same, but the four between by the line where it leaves the star (my first reading of them)', S40),
        ('as the second sheet\'s program had it: all eight by the line where it leaves the star', table(lambda y: score2.sky_offsets(y, 40))),
        ('all by marks that the books give: the four between by the two Guards level or one above the other', G40),
        ('the Guard\'s place taken about the pole, every three hours', table(lambda y: looks3.moments(y, 40))),
        ('the reading of this write-up with the other Guard', table(lambda y: marks.offsets(y, 40, half='middle', guard=stars.PHERKAD)))]
for k, (name, O) in enumerate(READ):
    y_, r_, lo_, hi_, f_ = best(O); print('READ | %d | %s | %d | %.1f | %.1f' % (k, name, y_, r_, f_[1574])); print('FIG read%d_year %d' % (k, y_)); print('FIG read%d_rms %.1f' % (k, r_))
g74 = marks.offsets(1574, 50, half='guards'); dg = {b: g74[b] - score2.RULE[b] for b in score2.RULE}; wg = max(dg, key=lambda b: abs(dg[b]))
print('FIG guards_worst_1574 %.1f' % abs(dg[wg])); print('FIG guards_worst_pos_1574 %s' % score2.NAME[wg]); print('FIG guards_over30_1574 %d' % sum(1 for b in dg if abs(dg[b]) > 30))
dd = marks.detail(1574, 50, half='guards'); print('FIG guards_bearing_ne_1574 %.0f' % dd[45]['bearing']); print('FIG guards_middle_ne_1574 %.0f' % dd[45]['middle'])
s = marks.detail(1574, 50, east='bearing'); print('FIG sealed_east_lower_1574 %.1f' % (s[90]['guard_lower'] / 60)); print('FIG sealed_west_lower_1574 %.1f' % (s[270]['guard_lower'] / 60))
for lat in (30, 50):
    O = M50 if lat == 50 else table(lambda y: marks.offsets(y, 30, half='middle')); y_, r_, lo_, hi_, f_ = best(O); print('LAT | %d | %d | %.1f' % (lat, y_, r_))
print('LAT | 40 | %d | %.1f' % (by, br))
print('== what observers named in the books found, against my sky')
OBS = [('Gemma Frisius, 1547, as J. Palmer\'s book reports it', 1547.5, 189, 'A55065'), ('E. Wright, London, "about the year 1593 and 1594"', 1594.0, 172.5, 'A67154'),
       ('E. Wright, "at this time", in chapters added or rewritten after his first edition, beside tables for the end of 1610', 1611.0, 168, 'A67154'),
       ('J. A. Colom\'s book (printed 1654), for 1625', 1625.5, 162, 'A80180'), ('the same, for 1645', 1645.5, 155, 'A80180'), ('the same, for 1655', 1655.5, 152, 'A80180'),
       ('J. Palmer, Ecton, 1658', 1658.5, 150, 'A55065'), ('G. Sinclair, in a book printed in 1683, among observations that the book dates 1669 and 1670', 1670.5, 146, 'A60282')]
for name, y, m, book in OBS: print('OBS | %s | %.1f | %.1f | %.3f | %+.3f | %s' % (name, y, m, sky_at(y), m - sky_at(y), book))
print('FIG sinclair_1683 %+.1f' % (146 - sky_at(1683.5)))
d17 = sorted(abs(m - sky_at(y)) for id_, who, printed, forw, y, m in DATED if printed >= 1600); print('FIG dated17_n %d' % len(d17)); print('FIG dated17_worst %.1f' % d17[-1]); print('FIG dated17_next %.1f' % d17[-2])
print('FIG wright_1599_over %.1f' % (210 - truth(1599))); print('FIG wright_obs_over %.1f' % (210 - 172.5)); print('FIG rate_1658_3y %.2f' % (truth(1657) - truth(1660)))
for y in (1485, 1498, 1500, 1547, 1574, 1599, 1600, 1610, 1700): print('FIG sky_%d %.3f' % (y, truth(y)))
print('FIG angles_gap_sec %.1f' % max(3600 * abs(sky.polar_distance(stars.POLARIS, y + 0.5, sky.angles_1976) - sky.polar_distance(stars.POLARIS, y + 0.5, sky.angles_2006)) for y in range(1480, 1701)))
y210 = min(range(1300, 1701), key=lambda y: abs(truth(y) - 210)); print('FIG year_of_210 %d' % y210)
near = min(range(2000, 2201), key=lambda y: sky.polar_distance(stars.POLARIS, y + 0.5)); print('FIG nearest_year %d' % near); print('FIG nearest_min %.1f' % (60 * sky.polar_distance(stars.POLARIS, near + 0.5))); print('FIG sky_2026 %.1f' % (60 * sky.polar_distance(stars.POLARIS, 2026.94)))
