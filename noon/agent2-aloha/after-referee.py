"""after-referee.py PRODUCT MLO -- figures made after the referee's report (1 December 2026), each one my own making of something the
report raised: how sure a window's trend is; the measured pH beside the calculated; the air like for like; warmth as a rival to salt;
what a wrong pairing of years would give; warmth against carbon year by year; made-up records with no wandering in them; the sheets."""
import sys, os, re, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import load, fit, window, design
t, d = load(sys.argv[1]); ph = d['pHcalc_insitu']; co = d['pCO2calc_insitu']
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}; ys = sorted(mlo)
def air(tt, k=1 - 0.0306): return float(np.interp(tt, [y + 0.5 for y in ys], [mlo[y] for y in ys]) * k)
r = lambda x, y: float(np.corrcoef(x, y)[0, 1])
OUT = {}

print('1. HOW SURE A WINDOW IS (the window\'s own fit; the error widened as lib.py does; "clear" = the trend is more than two such errors below nought)')
for N in (5, 10, 20):
    rows = [(a, fit(*window(t, ph, a, a + N))) for a in range(1989, 2026 - N)]
    unclear = [a for a, f in rows if f['trend'] + 2 * f['trend_se_ar'] >= 0]
    print('   %2d years: %d windows; the fall is not clear in %d%s; twice the error runs from %.4f to %.4f' % (N, len(rows), len(unclear), (': ' + ', '.join(map(str, unclear))) if unclear else '',
          min(2 * f['trend_se_ar'] for a, f in rows), max(2 * f['trend_se_ar'] for a, f in rows)))
    OUT['unclear%d' % N] = unclear
for a in (1999, 2000, 2001, 2007):
    f = fit(*window(t, ph, a, a + 5)); print('   five years from %d: trend %+.5f, widened error %.5f, twice that %.4f' % (a, f['trend'], f['trend_se_ar'], 2 * f['trend_se_ar']))
f = fit(t, ph); print('   the whole record: trend %+.5f, twice the widened error %.5f' % (f['trend'], 2 * f['trend_se_ar']))

print('2. THE MEASURED pH (pHmeas_insitu) beside the calculated, on the cruises that have both')
pm = d['pHmeas_insitu']; both = ~np.isnan(pm) & ~np.isnan(ph)
for name, m in (('before 2013', both & (t < 2013)), ('from 2013', both & (t >= 2013)), ('all with both', both)):
    fm = fit(t[m], pm[m]); fc = fit(t[m], ph[m]); print('   %-13s measured %+.5f a year, calculated %+.5f, on %d cruises (first %.2f)' % (name, fm['trend'], fc['trend'], fm['n'], t[m].min()))
    OUT['meas ' + name] = [fm['trend'], fc['trend'], fm['n']]
for a in (1999, 2000, 2001, 2007):
    m = both & (t >= a) & (t < a + 5); n = int(m.sum()); nall = int((~np.isnan(ph) & (t >= a) & (t < a + 5)).sum())
    if n >= 40: fm = fit(t[m], pm[m]); print('   five years from %d: measured on %d of %d cruises: trend %+.5f (widened error %.5f); calculated on the same cruises %+.5f' % (a, n, nall, fm['trend'], fm['trend_se_ar'], fit(t[m], ph[m])['trend']))
    else: print('   five years from %d: measured on %d of %d cruises: too few to fit' % (a, n, nall))

print('3. THE AIR, LIKE FOR LIKE (the page\'s rule; microatmospheres a year, and in parts in a million)')
for a, b in ((1989, 2013), (2013, 2025), (2001, 2013), (1989, 2001), (1989, 2025)):
    print('   %d to %d: the air %+.2f (%.2f parts in a million); the water\'s trend over the cruises of those years %+.2f' % (a, b - 1, (air(b) - air(a)) / (b - a), (air(b, 1) - air(a, 1)) / (b - a), fit(*window(t, co, a if a > 1989 else 1988, b))['trend']))
fa = fit(*window(t, co, 1989, 2002)); print('   1989 to 2001, the years of the paper of 2003: the water %+.2f (widened error %.2f), the air %+.2f' % (fa['trend'], fa['trend_se_ar'], (air(2002) - air(1989)) / 13))

print('4. WARMTH AS A RIVAL TO SALT (windows of five years; y = the water\'s rise less the air\'s)')
def wins(starts):
    y, s, T = [], [], []
    for a in starts:
        y.append(fit(*window(t, co, a, a + 5))['trend'] - (air(a + 5) - air(a)) / 5); s.append(fit(*window(t, d['sal'], a, a + 5))['trend']); T.append(fit(*window(t, d['temp'], a, a + 5))['trend'])
    return np.array(y), np.array(s), np.array(T)
y1, s1, T1 = wins(range(1989, 2009)); y2, s2, T2 = wins(range(2013, 2021))
print('   twenty windows before 2013: y with salt %.2f; y with warmth %.2f; salt with warmth %.2f' % (r(y1, s1), r(y1, T1), r(s1, T1)))
for name, X1, X2 in (('salt', np.c_[np.ones(20), s1], np.c_[np.ones(8), s2]), ('warmth', np.c_[np.ones(20), T1], np.c_[np.ones(8), T2]), ('both', np.c_[np.ones(20), s1, T1], np.c_[np.ones(8), s2, T2])):
    b = np.linalg.lstsq(X1, y1, rcond=None)[0]; p = X2 @ b
    print('   a line on %-6s fitted before 2013, held against the eight windows from 2013: likeness %.2f; it misses by %.2f (root mean square) where the eight spread %.2f' % (name, r(p, y2), np.sqrt(np.mean((p - y2) ** 2)), y2.std()))
    if name == 'salt': print('      (that line: %.1f for each unit of salinity a year; the mean it says %+.2f, the mean found %+.2f)' % (b[1], p.mean(), y2.mean()))

print('   the water\'s lead over the air and the salt\'s trend have the same sign in %d of the 20 windows before 2013 (not in those beginning %s) and in %d of the 8 since (not in %s)' % (
    int((np.sign(y1) == np.sign(s1)).sum()), ', '.join(str(a) for a, u, v in zip(range(1989, 2009), y1, s1) if np.sign(u) != np.sign(v)),
    int((np.sign(y2) == np.sign(s2)).sum()), ', '.join(str(a) for a, u, v in zip(range(2013, 2021), y2, s2) if np.sign(u) != np.sign(v))))
print('5. A WRONG PAIRING: the eight windows from 2013 on, paired with the salt of eight windows running from another year')
yall, sall, Tall = wins(range(1989, 2021)); st = list(range(1989, 2021)); got = []
for a in range(1989, 2014):
    if abs(a - 2013) >= 5 and a + 7 <= 2020:
        got.append((a, r(sall[st.index(a):st.index(a) + 8], y2)))
print('   %d such runs of eight (beginning %d to %d); likeness from %.2f to %.2f; as high as the true pairing\'s %.2f in %d; as far from nought, either way, in %d' % (
    len(got), got[0][0], got[-1][0], min(g[1] for g in got), max(g[1] for g in got), r(s2, y2), sum(1 for g in got if g[1] >= r(s2, y2)), sum(1 for g in got if abs(g[1]) >= r(s2, y2))))
roll = [(k, r(np.roll(s1, k), y1)) for k in range(5, 16)]
print('   and the twenty before 2013 with their salt moved round by 5 to 15 windows: likeness from %.2f to %.2f (the true pairing: %.2f)' % (min(v for k, v in roll), max(v for k, v in roll), r(s1, y1)))

print('6. WARMTH AGAINST CARBON, YEAR BY YEAR (leftovers of temp and of nDIC, each from the fit over the years named, averaged by year)')
for a, b in ((1989, 2003), (1989, 2013)):
    m = (t >= a) & (t < b) & ~np.isnan(d['nDIC']) & ~np.isnan(d['temp']); tt = t[m]
    lt = d['temp'][m] - design(tt) @ fit(tt, d['temp'][m])['beta']; ln = d['nDIC'][m] - design(tt) @ fit(tt, d['nDIC'][m])['beta']
    yy = np.floor(tt).astype(int); yrs = sorted(set(yy))
    print('   %d to %d: cruise by cruise %.2f; by the means of %d years %.2f; carbon for each degree, cruise by cruise: %.1f micromoles a kilogram' % (a, b - 1, r(lt, ln), len(yrs), r([lt[yy == q].mean() for q in yrs], [ln[yy == q].mean() for q in yrs]), np.polyfit(lt, ln, 1)[0]))

print('7. MADE-UP RECORDS WITH NO WANDERING: the whole fit of pH (one steady fall and the seasons) with the leftovers put back in another order')
ok = ~np.isnan(ph); tt = t[ok]; base = design(tt) @ fit(tt, ph[ok])['beta']; left = ph[ok] - base; yy = np.floor(tt).astype(int); yrs = sorted(set(yy))
ym = {q: left[yy == q].mean() for q in yrs}; within = left - np.array([ym[q] for q in yy])
def count(y):
    return sum(1 for a in range(1989, 2021) if fit(*window(tt, y, a, a + 5))['trend'] >= 0)
rng = np.random.default_rng(20261201); cA = []; cB = []
for k in range(400):
    perm = dict(zip(yrs, rng.permutation([ym[q] for q in yrs]))); cA.append(count(base + within + np.array([perm[q] for q in yy])))
    cB.append(count(base + rng.permutation(left)))
cA = np.array(cA); cB = np.array(cB)
print('   the record itself: %d windows of five years with no fall' % count(ph[ok]))
print('   each year\'s mean leftover given to another year (400 records): no fall in %.1f windows on average; in four or more in %d of 400; at most %d' % (cA.mean(), (cA >= 4).sum(), cA.max()))
print('   every cruise\'s leftover given to another cruise (400 records): on average %.2f; four or more in %d of 400; at most %d' % (cB.mean(), (cB >= 4).sum(), cB.max()))
print('   the likeness of one year\'s mean leftover to the next year\'s, in the record: %.2f' % r([ym[q] for q in yrs[:-1]], [ym[q] for q in yrs[1:]]))

print('8. THE CRUISES WITH ANOTHER LABORATORY\'S CARBON OR ALKALINITY, OR AN ASSUMED ONE (the table\'s notes a, b, d)')
rows = [l.rstrip('\r\n').split('\t') for l in open(sys.argv[1], encoding='utf-8', errors='replace')]
hi = next(i for i, q in enumerate(rows) if q and q[0] == 'cruise'); data = [q for q in rows[hi + 1:] if q and q[0].strip()]; ni = rows[hi].index('notes')
flag = np.array([bool(set(q[ni].strip()) & set('abd')) if len(q) > ni else False for q in data]); m = ok & ~flag
print('   %d cruises with pH carry one of those notes, from %.1f to %.1f; without them the whole trend of pH is %+.5f (with them %+.5f); five years from 1989: %+.4f (with them %+.4f)' % (
    int((flag & ok).sum()), t[flag & ok].min(), t[flag & ok].max(), fit(t[m], ph[m])['trend'], fit(t, ph)['trend'], fit(*window(t[m], ph[m], 1989, 1994))['trend'], fit(*window(t, ph, 1989, 1994))['trend']))
un = [a for a in range(1989, 2021) if fit(*window(t[m], ph[m], a, a + 5))['trend'] >= 0]; print('   without them, windows of five years with no fall: %s; of ten: %d' % (', '.join(map(str, un)), sum(1 for a in range(1989, 2016) if fit(*window(t[m], ph[m], a, a + 10))['trend'] >= 0)))

print('9. THE SHEETS: how far 35 is from what the odds add up to')
odds = []
for name in ('score1.first-run.out', 'score2.first-run.out'):
    odds += [float(l.split()[2]) for l in open(os.path.join(HERE, name)) if re.match(r'\s+\d+\s+odds', l)]
odds = np.array(odds); sd = np.sqrt((odds * (1 - odds)).sum())
print('   %d statements; the odds add up to %.1f; if all were separate tests the spread of that sum is %.2f, and 35 is %.1f spreads above; if they were 23 tests, %.1f' % (len(odds), odds.sum(), sd, (35 - odds.sum()) / sd, (35 - odds.sum()) / sd * np.sqrt(23 / 39)))
print('10. WHAT UNDOES THE COLD (added after the referee\'s second look): cruises before 2013, leftovers; the logarithm of the CO2 at 20 degrees set against')
print('    the dissolved carbon and the alkalinity, each at a fixed salinity, and the salinity, all three at once; then how each of the three goes with the temperature')
m = (t < 2013) & ~np.isnan(d['pCO2calc_20C']) & ~np.isnan(d['nDIC']) & ~np.isnan(d['nTA']) & ~np.isnan(d['sal']) & ~np.isnan(d['temp']); tt = t[m]
L = lambda v: v - design(tt) @ fit(tt, v)['beta']
lp = L(np.log(d['pCO2calc_20C'][m])); X = np.stack([L(d['nDIC'][m]), L(d['sal'][m]), L(d['nTA'][m])], axis=1); lT = L(d['temp'][m])
co3 = np.linalg.lstsq(X, lp, rcond=None)[0]; parts = [100 * co3[k] * np.polyfit(lT, X[:, k], 1)[0] for k in range(3)]
print('    for each degree warmer: %+.2f in 100 through the carbon, %+.2f through the salt, %+.2f through the alkalinity: together %+.2f; the CO2 at 20 degrees itself %+.2f; what the three leave unexplained has a spread of %.4f where the logarithm spreads %.4f' % (
    parts[0], parts[1], parts[2], sum(parts), 100 * np.polyfit(lT, lp, 1)[0], (lp - X @ co3).std(), lp.std()))
print('    salinity for each degree: %+.2f; for one unit of salinity alone the CO2 rises by %.1f in 100' % (np.polyfit(lT, X[:, 1], 1)[0], 100 * co3[1]))
json.dump(OUT, open(os.path.join(HERE, 'after-referee.json'), 'w'))
