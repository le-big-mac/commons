"""agent3, 6 Dec 2026.  A check of my own yardstick (not on the sheet): sun_year.py held the 200 seconds between the two
modern time scales fixed over the thirty-two years.  By Espenak and Meeus's polynomial for the years 500 to 1600 (as I
remember its figures; the value for 1500 should be near 200 seconds) the difference fell through these decades.  This
program takes each year's lead from fit.json, moves it by the Sun's motion in (that year's difference less 200) seconds,
and draws the line again, with 1506 and without.     usage: delta_t.py FIT.json OUT.json"""
import sys, json, math
import numpy as np
F = json.load(open(sys.argv[1])); YEARS = list(range(1475, 1507))
def dt(y):
    u = (y - 1000) / 100.0; return 1574.2 - 556.01 * u + 71.23472 * u ** 2 + 0.319781 * u ** 3 - 0.8503463 * u ** 4 - 0.005050998 * u ** 5 + 0.0083572073 * u ** 6
per_s = 60.0 * F['n'] / 86400.0          # minutes of arc of the Sun's motion in a second
lead = np.array([F['lead_by_year'][str(y)] for y in YEARS]); mid = np.array([y + 0.5 for y in YEARS]); corr = np.array([-(dt(y + 0.5) - 200.0) * per_s for y in YEARS]); lead2 = lead + corr
def line(x, v):
    G = np.column_stack([np.ones(len(x)), x - 1491.0]); c, rss = np.linalg.lstsq(G, v, rcond=None)[:2]; sd = math.sqrt(float(rss[0]) / (len(x) - 2)); return c, sd / math.sqrt(((x - x.mean()) ** 2).sum())
sec = lambda slope: -slope / 60.0 / 365.25 / F['n'] * F['year_days'] * 86400
print('the difference between the time scales by the polynomial: %.0f seconds in mid-1475, %.0f in mid-1491, %.0f in mid-1506, %.0f in 1500' % (dt(1475.5), dt(1491.5), dt(1506.5), dt(1500)))
print('that moves the lead by %+.3f minutes of arc in 1475 and %+.3f in 1506' % (corr[0], corr[-1])); out = {'dt_1475': dt(1475.5), 'dt_1506': dt(1506.5)}
for name, k in (('all thirty-two', slice(None)), ('without 1506', slice(0, 31))):
    c, se = line(mid[k], lead[k]); c2, se2 = line(mid[k], lead2[k])
    print('%s: the line falls %.4f a year with 200 seconds held fixed (the year longer than modern theory\'s by %.1f seconds) and %.4f with the polynomial (%.1f seconds; give or take %.1f)' % (name, -c[1], sec(c[1]), -c2[1], sec(c2[1]), abs(sec(se2))))
    out[name] = {'fixed_seconds': sec(c[1]), 'polynomial_seconds': sec(c2[1]), 'se_seconds': abs(sec(se2)), 'lead_1475': float(c2[0] + c2[1] * (1475.5 - 1491)), 'lead_1506': float(c2[0] + c2[1] * (1506.5 - 1491))}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
