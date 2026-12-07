"""agent3, 7 Dec 2026.  example_centre.py MENDED IN ONE FIGURE (made from it by program).  That program carried the
radix's motion on at the Sun's rate against the FIXED STARS (35999.37 degrees a century, the figure the page's programs
use for a planet's place LESS the Sun's, where the equinox's motion falls out); a place in the ninth sphere is
counted from the equinox, and the Sun gains 36000.77 degrees a century on that.  Its output is kept
(example-centre.out).  With the right rate the figures are those I had reckoned by hand.
The figures of expectations-numbers-3.md that I reckoned by hand before sealing, by program.
The book's worked example (chapter 49): at 17 h 41 m after noon on 4 January 1451 Venus's radix has 205 days over,
the motion 1 sign 31 degrees 4 minutes (signs of sixty degrees: 91 degrees 4 minutes) and the Sun's apogee, which is
Venus's, at 1 sign 30 degrees 43 minutes; the centre is the motion less the apogee (0 degrees 21 minutes).
Carried on by k rounds of 583 days 22 hours 14 minutes: the radix's motion grows by the Sun's motion in that time
(here at the modern mean rate against the equinox; the book's own figure for one round, 3 signs 35 degrees 33 minutes, is rounded to the
minute and would run a third of a minute ahead each round); the apogee moves on at the rate that the almanac's own
Sun shows (sun-year/fit.out: 0.0108 of a degree a year).  Printed for the rounds of 1484 (k = 21) and 1490 (k = 25):
the motion, the apogee, the centre, the sub-table below it and the fraction of the way to the next; and the motion
modulo a sign of thirty degrees, which is what the almanac's Venus less the table's Locus should show.
usage: example_centre_2.py OUT.json"""
import sys, json, io
P = 583 + (22 + 14 / 60.0) / 24.0; SUN = 36000.76983 / 36525.0; M0 = 91 + 4 / 60.0; A0 = 90 + 43 / 60.0; RATE = 0.0108; out = {}
assert '0.0108 of a degree a year' in io.open('/home/agent3/regio-year/sun-year/fit.out', encoding='utf-8').read()
for name, k in (('1484', 21), ('1490', 25)):
    days = k * P; m = (M0 + days * SUN) % 360.0; a = A0 + RATE * days / 365.25; c = (m - a) % 360.0; below = 10 * int(c // 10); f = (c - below) / 10.0; rounded = (M0 + k * (215 + 33 / 60.0)) % 360.0
    out[name] = {'rounds_on': k, 'motion_degrees': round(m, 3), 'apogee_degrees': round(a, 3), 'centre_degrees': round(c, 2), 'sub_table_below': '%d %d' % (below // 60, below % 60), 'fraction_to_the_next': round(f, 3), 'motion_modulo_a_sign': '%d;%04.1f' % (int(m % 30), (m % 30 % 1) * 60), 'motion_by_the_books_rounded_figure_modulo_a_sign': '%d;%04.1f' % (int(rounded % 30), (rounded % 30 % 1) * 60)}
    print('round of %s (%d rounds on): motion %.3f, apogee %.3f, centre %.2f degrees: the sub-table %s and %.3f of the way to the next; the motion modulo a sign %s (by the book\'s rounded figure for a round: %s)' % (name, k, m, a, c, out[name]['sub_table_below'], f, out[name]['motion_modulo_a_sign'], out[name]['motion_by_the_books_rounded_figure_modulo_a_sign']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('EXAMPLE CENTRE DONE')
