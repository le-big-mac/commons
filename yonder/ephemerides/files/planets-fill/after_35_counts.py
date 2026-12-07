"""agent3, 7 Dec 2026.  My own count of figures that the page's referee gave at its thirty-fifth look
(reader-32/report-reader-35.md):
 (a) finding 1: if the reckoner's day is the FIRST NOON AFTER his tables' moment (chapter 25), how far the tables'
     Saturn and Jupiter at even pace stand from the modern ones, from the six rounds of each (after-31-counts.json:
     how long after the modern moment each round's first noon falls);
 (b) finding 6: chapter 25's hours and motion for passing from one round of Venus to the next (1 hour 46 minutes;
     3 signs 35 degrees 33 minutes), four times, against the two shifts (after-34-counts.json, after-33-counts.json)
     and the move of the almanac's place less Locus (venus-places.json);
 (c) finding 8: the rounds of Venus and Mars by chapter 14's figures.
usage: after_35_counts.py OUT.json"""
import sys, json
D = '/home/agent3/regio-year/planets-fill/'; A31 = json.load(open(D + 'after-31-counts.json'))['after_the_moment']; out = {}
RS, RJ = (35999.3728565 - 1222.1138488) / 36525.0, (35999.3728565 - 3034.9056606) / 36525.0
for p, rate in (('Saturn', RS), ('Jupiter', RJ)):
    o = A31[p]; lo, hi = max(o) - 1.0, min(o); assert lo < hi; out[p] = {'tables_moment_after_modern_days': [round(lo, 2), round(hi, 2)], 'degrees': [round(lo * rate, 2), round(hi * rate, 2)]}
    print('%s: the rounds\' first noons fall %.2f to %.2f days after the modern moment; if each is the first noon after the tables\' moment, that moment is %.2f to %.2f days after the modern one: %.2f to %.2f degrees at the Sun\'s gain on the planet' % (p, min(o), max(o), lo, hi, lo * rate, hi * rate))
h4 = 4 * (1 + 46 / 60.0) / 24.0; A34 = json.load(open(D + 'after-34-counts.json')); A33 = json.load(open(D + 'after-33-counts.json')); PL = json.load(open(D + 'venus-places.json'))
s84 = (0.75, A34['1484']['shift_where_D_vanishes']); s90 = (0.05, A34['1490']['shift_where_D_vanishes']); m4 = (4 * (3 * 60 + 35 + 33 / 60.0)) % 30.0; kd = (PL['1490']['left_median'] - PL['1484']['left_median']) % 1800.0
out['venus'] = {'four_times_the_hours_days': round(h4, 3), 'shift_1484': s84, 'shift_1490': s90, 'foretold_1490': [round(s84[0] + h4 - 1, 2), round(s84[1] + h4 - 1, 2)], 'four_times_the_motion_mod_sign_minutes': round(m4 * 60, 1), 'almanac_place_less_locus_moves_minutes': round(kd, 1)}
print('Venus: four times 1 h 46 m is %.3f of a day; the first round\'s shift %.2f to %.2f with that, less a day, gives %.2f to %.2f, where the second round has %.2f to %.2f; four times 3 signs 35;33 is %d;%02.0f modulo a sign, where the almanac\'s place less Locus moves on by %d;%04.1f' % (h4, s84[0], s84[1], s84[0] + h4 - 1, s84[1] + h4 - 1, s90[0], s90[1], int(m4), (m4 % 1) * 60, int(kd // 60), kd % 60))
rv = 583 + (22 + 14 / 60.0) / 24.0; rm = 779 + (22 + 23 / 60.0) / 24.0; out['rounds'] = {'venus_days': round(rv, 3), 'mars_days': round(rm, 4), 'mars_falls_back_a_day_in_years': round(rm / (780.0 - rm) / 365.25, 1)}
print('by chapter 14\'s figures: Venus\'s round %.3f days (with 583 for the print\'s 582); Mars\'s %.4f days: a count begun afresh falls back a day once in %.1f years' % (rv, rm, out['rounds']['mars_falls_back_a_day_in_years']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 35 COUNTS DONE')
