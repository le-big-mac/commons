"""agent3, 6 Dec 2026.  The year of the book's Sun.  One circle set off centre is fitted to the Sun's places read from
Regiomontanus's own printing on the aspects' days of all thirty-two years, 1475 to 1506 (map/YEAR/days.md for 1475 to
1483 and 1488; first-printing/days-YEAR/days.md and days-rest.md for the others):

    place = L + q,   L = L0 + n * t,   q = -atan( e sin a / (1 + e cos a) ),   a = L - A,   A = A0 + r * t / 365.25

t being the day's number from 1 January 1491 (days of equal length), with five figures free: L0, the daily motion n,
the distance off centre e, the far point A0 and its yearly motion r.  The readings give degrees and minutes within a
sign; the sign is taken as the one that puts the place nearest the fit.  A row more than 3 minutes of arc from the fit
is named and left out, and the fit made again until no row moves (the sheet says so).
Then: the book's year (360 degrees over n); the lead of the book's evenly moving Sun over modern theory's (Meeus's
mean longitude of date less 20.5 seconds of arc of aberration, at noon by a steady clock at Nuremberg, 200 seconds
between the two modern time scales) in every year, each year given a level of its own on top of the one fit, and the
straight line through those thirty-two levels; and the give-or-take of the year's length three ways: from that line's
scatter, from the left-overs drawn again in runs of 10 and of 20 rows with every row kept in its place, and from
whole years drawn again (300 drawings each, seed 1498).
usage: sun_year.py OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares

R = '/home/agent3/regio-year/'; LON_N = 11 + 5 / 60.0; DT = 200.0; YEARS = list(range(1475, 1507))
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']


def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083


def wrap(x): return (x + 180.0) % 360.0 - 180.0


def place(x):
    x %= 360.0; d = int(x % 30); return '%d°%04.1f′ of %s' % (d, (x % 30 - d) * 60, SIGNS[int(x // 30)])


def hms(days):
    f = (days - 365) * 24; h = int(f); m = int((f - h) * 60); s = ((f - h) * 60 - m) * 60
    return '365 days %d hours %d minutes %.1f seconds' % (h, m, s)


J0 = jdn(1491, 1, 1); rows = []; unread = 0
for y in YEARS:
    paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]
    seen = set()
    for p in paths:
        if not os.path.exists(p): continue
        for ln in open(p, encoding='utf-8').read().splitlines():
            if not ln.startswith('day |'): continue
            f = [x.strip() for x in ln.split('|')]
            if len(f) < 5 or not (f[1].isdigit() and f[2].isdigit()) or (int(f[1]), int(f[2])) in seen: continue
            seen.add((int(f[1]), int(f[2])))
            if not (f[3].isdigit() and f[4].isdigit()): unread += 1; continue
            rows.append((y, int(f[1]), int(f[2]), jdn(y, int(f[1]), int(f[2])) - J0, int(f[3]) + int(f[4]) / 60.0))
yr = np.array([r[0] for r in rows]); t = np.array([r[3] for r in rows], float); within = np.array([r[4] for r in rows])
print('rows: %d in %d years (%d to %d a year); Sun not read in %d more' % (len(rows), len(YEARS), min((yr == y).sum() for y in YEARS), max((yr == y).sum() for y in YEARS), unread))


def model(p, tt):
    L0, n, e, A0, r = p; L = L0 + n * tt; a = np.radians(L - A0 - r * tt / 365.25)
    return L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))


def left(p, tt, w):          # minutes of arc: the place, with the sign that puts it nearest the fit, less the fit
    return 60.0 * ((w - model(p, tt) + 15.0) % 30.0 - 15.0)


F98 = json.load(open(R + 'sun-circle/fit-1498.json'))['equal days']; p0 = [F98['L0'] - F98['n'] * (jdn(1498, 1, 1) - J0), F98['n'], F98['e'], F98['far_point'] - 0.0093 * 7, 0.0093]; XS = [1, 1e-6, 1e-3, 1, 1e-2]
keep = np.ones(len(rows), bool); p = least_squares(lambda q: left(q, t, within), p0, x_scale=XS, loss='soft_l1', f_scale=1.0).x
for _ in range(10):
    far = np.abs(left(p, t, within)) > 3.0
    if np.array_equal(~far, keep) and _ > 0: break
    keep = ~far; p = least_squares(lambda q: left(q, t[keep], within[keep]), p, x_scale=XS).x
res = left(p, t, within); far = np.abs(res) > 3.0; assert np.array_equal(~far, keep)
year_days = 360.0 / p[1]; ge = math.degrees(math.asin(p[2])); A75, A06 = p[3] + p[4] * (jdn(1475, 7, 1) - J0) / 365.25, p[3] + p[4] * (jdn(1506, 7, 1) - J0) / 365.25
out = {'rows': len(rows), 'unread': unread, 'far_rows': int(far.sum()), 'kept': int(keep.sum()), 'L0_1491': p[0] % 360.0, 'n': p[1], 'e': p[2], 'far_point_1491': p[3] % 360.0, 'far_point_yearly': p[4], 'year_days': year_days,
       'greatest_equation_deg': ge, 'median_abs_left': float(np.median(np.abs(res[keep]))), 'far_point_1475': A75 % 360.0, 'far_point_1506': A06 % 360.0}
print('far rows (more than 3 minutes of arc from the fit): %d of %d, one in %.0f' % (far.sum(), len(rows), len(rows) / max(1, far.sum())))
for i in np.where(far)[0]: print('   %d-%02d-%02d read %d %02d: %+.0f minutes of arc from the fit' % (rows[i][0], rows[i][1], rows[i][2], int(within[i]), round((within[i] % 1) * 60), res[i]))
out['far_list'] = [{'year': rows[i][0], 'month': rows[i][1], 'day': rows[i][2], 'off': float(res[i])} for i in np.where(far)[0]]
print('the fit to %d rows: greatest equation %d°%05.2f′; far point %s in mid-1475, %s in mid-1506 (%.4f of a degree a year, %.2f in the thirty-one years); what is left: middle size %.3f minutes of arc' % (
    keep.sum(), int(ge), (ge - int(ge)) * 60, place(A75), place(A06), p[4], A06 - A75, out['median_abs_left']))
print('the book\'s year: %.7f days = %s (daily motion %.9f degrees)' % (year_days, hms(year_days), p[1]))

# the lead over modern theory, year by year: each year a level of its own on top of the one fit
def modern(tt):
    T = (J0 + tt - LON_N / 360.0 + DT / 86400.0 - 2451545.0) / 36525.0; return 280.46646 + 36000.76983 * T + 0.0003032 * T * T - 20.5 / 3600.0
lead = []; mid = []
for y in YEARS:
    k = keep & (yr == y); lvl = float(np.mean(res[k])); tm = jdn(y, 7, 1) - J0; lead.append(60.0 * wrap(p[0] + p[1] * tm - modern(tm)) + lvl); mid.append(y + 0.5)
lead = np.array(lead); mid = np.array(mid); G = np.column_stack([np.ones(32), mid - 1491.0]); c, rss = np.linalg.lstsq(G, lead, rcond=None)[:2]; sd = math.sqrt(float(rss[0]) / 30); se_slope = sd / math.sqrt(((mid - mid.mean()) ** 2).sum())
out['lead_by_year'] = {str(y): float(v) for y, v in zip(YEARS, lead)}; out['lead_1475'] = float(c[0] + c[1] * (1475.5 - 1491)); out['lead_1506'] = float(c[0] + c[1] * (1506.5 - 1491)); out['lead_slope_per_year'] = float(c[1]); out['lead_slope_se'] = se_slope; out['lead_scatter'] = sd
print('the lead of the book\'s evenly moving Sun over modern theory\'s, year by year (minutes of arc): ' + ' '.join('%.2f' % v for v in lead))
print('the straight line through the thirty-two: %.2f in mid-1475, %.2f in mid-1506: it shrinks by %.2f (%.4f a year, give or take %.4f; the years scatter %.3f about the line)' % (out['lead_1475'], out['lead_1506'], out['lead_1475'] - out['lead_1506'], c[1], se_slope, sd))
Tm = (J0 - 2451545.0) / 36525.0; n_mod = (36000.76983 + 2 * 0.0003032 * Tm) / 36525.0; year_mod = 360.0 / n_mod; out['year_modern_days'] = year_mod
ALF = 365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0; out['year_alfonsine_remembered'] = ALF
print('modern theory\'s year about 1491: %s; the book\'s is longer by %.1f seconds; the Alfonsine year as I remember it, 365 days 5 hours 49 minutes 16 seconds, is longer by %.1f; the book\'s less the remembered Alfonsine: %+.1f seconds' % (hms(year_mod), (year_days - year_mod) * 86400, (ALF - year_mod) * 86400, (year_days - ALF) * 86400))
# the year's give-or-take, three ways.  (1) from the line's scatter: a slope in minutes of arc a year is a change of the daily motion
sec_per = lambda dn: abs(360.0 / (p[1] + dn) - year_days) * 86400; g1 = sec_per(se_slope / 60.0 / 365.25)
rng = np.random.default_rng(1498); idx = np.where(keep)[0]; fitted = model(p, t[idx]); r_deg = res[idx] / 60.0; order = np.argsort(t[idx]); gs = {}
for B in (10, 20):
    got = []
    for _ in range(300):
        starts = rng.integers(0, len(idx) - B + 1, size=int(math.ceil(len(idx) / B))); rr = np.concatenate([r_deg[order][s:s + B] for s in starts])[:len(idx)]; w = np.empty(len(idx)); w[order] = (fitted[order] + rr) % 30.0
        q = least_squares(lambda v: left(v, t[idx], w), p, x_scale=XS).x; got.append((360.0 / q[1], math.degrees(math.asin(q[2])), q[4]))
    g = np.std(np.array(got), axis=0); gs[B] = g; print('  left-overs drawn again in runs of %d rows: the year give or take %.1f seconds; the greatest equation %.3f minutes of arc; the far point\'s yearly motion %.4f of a degree' % (B, g[0] * 86400, 60 * g[1], g[2]))
got = []
for _ in range(300):
    ys = rng.choice(YEARS, 32); k = np.concatenate([np.where(keep & (yr == y))[0] for y in ys]); q = least_squares(lambda v: left(v, t[k], within[k]), p, x_scale=XS).x; got.append((360.0 / q[1], math.degrees(math.asin(q[2])), q[4]))
g3 = np.std(np.array(got), axis=0); print('  whole years drawn again: the year give or take %.1f seconds; the greatest equation %.3f minutes of arc; the far point\'s yearly motion %.4f of a degree' % (g3[0] * 86400, 60 * g3[1], g3[2]))
print('  from the scatter of the thirty-two years about their line: the year give or take %.1f seconds' % g1)
out['year_se_seconds'] = {'line': g1, 'runs_10': float(gs[10][0] * 86400), 'runs_20': float(gs[20][0] * 86400), 'years': float(g3[0] * 86400)}
out['greatest_equation_se_arcmin'] = {'runs_10': float(60 * gs[10][1]), 'runs_20': float(60 * gs[20][1]), 'years': float(60 * g3[1])}; out['far_point_yearly_se'] = {'runs_10': float(gs[10][2]), 'runs_20': float(gs[20][2]), 'years': float(g3[2])}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
