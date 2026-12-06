"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 42922c70...) from the fit's output, by the letter.
usage: score_sun_year.py SHEET SEAL FIT.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); F = json.load(open(sys.argv[3]))
shrink = F['lead_1475'] - F['lead_1506']; raw = F['lead_by_year']['1475'] - F['lead_by_year']['1506']; off = (F['year_days'] - F['year_alfonsine_remembered']) * 86400; move = (F['far_point_1506'] - F['far_point_1475']); ge = 60 * (F['greatest_equation_deg'] - 2)
items = [
 (1, 0.60, 0.3 <= shrink <= 0.9 and 0.3 <= raw <= 0.9, 'the lead shrinks by %.2f minutes of arc by the line through the thirty-two years (%.2f to %.2f), and by %.2f between the two end years taken alone' % (shrink, F['lead_1475'], F['lead_1506'], raw)),
 (2, 0.60, abs(off) <= 8, 'the book\'s year comes out %.1f seconds short of 365 days 5 hours 49 minutes 16 seconds' % -off),
 (3, 0.60, 0.15 <= move <= 0.45, 'the far point moves forward by %.2f of a degree' % move),
 (4, 0.85, abs(ge - 10) <= 0.5, 'the greatest equation is 2°%05.2f′' % ge),
 (5, 0.85, F['far_rows'] * 50 < F['rows'], '%d of %d rows stand more than 3 minutes of arc from the fit' % (F['far_rows'], F['rows'])),
 (6, 0.70, F['median_abs_left'] < 0.40, 'the middle size of what is left is %.3f minutes of arc' % F['median_abs_left']),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
