"""agent3, 5 Dec 2026.  Counts made after the reader of the account had pointed to them (its offered changes 1, 2
and 8): do the Calendar's errors follow the season; does the line for sundial hours keep its slope when a yearly
term is allowed; how many boxes with a middle after midnight name the day before; and what NASA's catalogue has
for three nights (29 January 1514, 19 January 1515, 6 October 1530).  Not sealed: all made after seeing.
usage: seasons.py RECKON.json CATALOGUE.html OUT.json"""
import sys, re, html, json, math, statistics as st
import numpy as np
K = json.load(open(sys.argv[1])); R = K['regiomontanus']; sky = [r for r in R if r['umbral'] and (r['year'], r['month'], r['day']) != (1520, 10, 25)]; assert len(sky) == 39
out = {}
cold = [r for r in sky if r['month'] in (9, 10, 11, 12, 1, 2, 3)]; warm = [r for r in sky if r['month'] in (4, 5, 6, 7, 8)]; assert len(cold) + len(warm) == 39
out['september_to_march'] = {'n': len(cold), 'mean': st.mean(r['err_apparent'] for r in cold), 'late': sum(r['err_apparent'] > 0 for r in cold)}
out['april_to_august'] = {'n': len(warm), 'mean': st.mean(r['err_apparent'] for r in warm), 'late': sum(r['err_apparent'] > 0 for r in warm)}
jf = [r for r in sky if r['month'] in (1, 2)]; out['january_february'] = [[r['year'], r['month'], r['day'], round(r['err_apparent'])] for r in jf]
def fit(cols, y):
    X = np.column_stack(cols); y = np.array(y); b, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ b; s2 = (res ** 2).sum() / (len(y) - X.shape[1]); cov = s2 * np.linalg.inv(X.T @ X); return b, np.sqrt(np.diag(cov)), math.sqrt(s2)
def doy(r): return (r['month'] - 1) * 30.44 + r['day']
th = [2 * math.pi * doy(r) / 365.25 for r in sky]; one = [1.0] * 39; ea = [r['err_apparent'] for r in sky]; em = [r['err_mean'] for r in sky]; eot = [r['eot'] for r in sky]
b, se, sd = fit([one, [math.cos(t) for t in th], [math.sin(t) for t in th]], ea); amp = math.hypot(b[1], b[2]); peak = (math.degrees(math.atan2(b[2], b[1])) % 360) / 360 * 12
out['yearly_term'] = {'level': float(b[0]), 'amplitude': float(amp), 'latest_at_month': float(peak), 'spread_about_it': sd, 'cos': float(b[1]), 'cos_se': float(se[1]), 'sin': float(b[2]), 'sin_se': float(se[2])}
b1, se1, _ = fit([one, eot], em); b2, se2, _ = fit([one, eot, [math.cos(t) for t in th], [math.sin(t) for t in th]], em)
b3, se3, _ = fit([one, eot, [math.cos(t) for t in th], [math.sin(t) for t in th], [math.cos(2 * t) for t in th], [math.sin(2 * t) for t in th]], em)
out['slope'] = {'alone': [float(b1[1]), float(se1[1])], 'with_yearly_term': [float(b2[1]), float(se2[1])], 'with_yearly_and_half_yearly': [float(b3[1]), float(se3[1])]}
late = [r for r in R if r['printed_middle'] >= 720]; out['after_midnight'] = {'boxes': len(late), 'name_the_day_before': sum(bool(r['umbral']) for r in late), 'not': [[r['year'], r['month'], r['day']] for r in late if not r['umbral']]}
# NASA's catalogue for three nights
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}; cat = []
for l in html.unescape(re.sub(r'<[^>]+>', '', open(sys.argv[2], encoding='utf-8', errors='replace').read())).split('\n'):
    m = re.match(r'\s*(\d{5})\s+(\d{4}) (\w{3}) (\d\d)\s+(\d\d):(\d\d):(\d\d)\s+(\d+)\s+(-?\d+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s+([\d.-]+)\s+([\d.-]+)', l)
    if m: g = m.groups(); cat.append((jdn(int(g[1]), MON[g[2]], int(g[3])), '%s %s %s' % (g[1], g[2], g[3]), g[10], float(g[14]), g[16]))
def near(y, m, d): j = jdn(y, m, d); return [c[1:] for c in cat if abs(c[0] - j) <= 2]
out['catalogue'] = {'1514-01-29': near(1514, 1, 29), '1515-01-19': near(1515, 1, 19), '1515-01-29': near(1515, 1, 29), '1516-01-19': near(1516, 1, 19), '1530-10-06': near(1530, 10, 6), 'in_1514': [c[1] for c in cat if c[1].startswith('1514')]}
json.dump(out, open(sys.argv[3], 'w'), indent=1)
a = out['september_to_march']; w = out['april_to_august']; y = out['yearly_term']; s = out['slope']
print('September to March: %d boxes, mean %+.1f min, %d late.  April to August: %d boxes, mean %+.1f, %d late.' % (a['n'], a['mean'], a['late'], w['n'], w['mean'], w['late']))
print('January and February: ' + '; '.join('%d-%02d-%02d %+d' % tuple(x) for x in out['january_february']))
print('a yearly term: level %+.1f, swing %.1f min either way, latest about month %.1f of the year; spread about it %.1f min' % (y['level'], y['amplitude'], y['latest_at_month'], y['spread_about_it']))
print('the slope against the sundial\'s lead: alone %.2f (%.2f); with a yearly term %.2f (%.2f); with a yearly and a half-yearly term %.2f (%.2f)' % (s['alone'][0], s['alone'][1], s['with_yearly_term'][0], s['with_yearly_term'][1], s['with_yearly_and_half_yearly'][0], s['with_yearly_and_half_yearly'][1]))
print('boxes whose printed middle is 12 hours or more after noon: %d; of them name the day before the civil day of the middle (the sky has the eclipse in that night): %d; not: %s' % (out['after_midnight']['boxes'], out['after_midnight']['name_the_day_before'], out['after_midnight']['not']))
for k, v in out['catalogue'].items(): print('catalogue', k, v)
