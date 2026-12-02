"""numbers-m.py -- the figures of the MENDED analysis (mend.py, M1 to M10; only copies whose chain an eye confirmed), added to numbers.json with
names that begin with m_.  A share has Wilson's interval (95 in 100); a median an interval from 10,000 redrawings of the copies (seed 20261202)."""
import csv, json, math, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M, analysis as A
W = '/home/agent2/wear/'; HERE = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(HERE, 'numbers.json'))); rng = np.random.default_rng(20261202)
N = {k: v for k, v in N.items() if not k.startswith('m_')}
f1 = lambda v: ('%.1f' % (v + 0.0 if abs(v) >= 0.05 else 0.0)).replace('-', '−'); f2 = lambda v: ('%.2f' % (v if abs(v) >= 0.005 else 0.0)).replace('-', '−'); nan = math.isnan   # nought is printed as nought, never as minus nought
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return max(0, c - h), min(1, c + h)
def share(key, V, f=lambda c: c['slope'] < 0):
    k = sum(1 for c in V if f(c)); n = len(V); N[key + '_k'] = k; N[key + '_n'] = n
    if n: lo, hi = wilson(k, n); N[key + '_pct'] = int(math.floor(100 * k / n + 0.5)); N[key + '_lo'] = int(math.floor(100 * lo + 0.5)); N[key + '_hi'] = int(math.floor(100 * hi + 0.5))
def median(key, v, fmt=f1):
    v = np.array(v, float); N[key + '_n'] = len(v)
    if len(v): b = np.median(rng.choice(v, (10000, len(v))), axis=1); N[key] = fmt(float(np.median(v))); N[key + '_lo'] = fmt(float(np.percentile(b, 2.5))); N[key + '_hi'] = fmt(float(np.percentile(b, 97.5)))
allc = M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')
ok = set(open(W + 'confirmed-1.txt').read().split()); C = [c for c in allc if c['identifier'] in ok and c['kind'] == 'log']
N['m_measured'] = len(allc); N['m_confirmed'] = sum(1 for c in allc if c['identifier'] in ok); N['m_unconfirmed'] = N['m_measured'] - N['m_confirmed']
N['m_dropped'] = sum(c['dropped'] for c in allc); N['m_dropped_copies'] = sum(c['dropped'] > 0 for c in allc); N['m_moved'] = sum(c['moved'] > 0 for c in allc)
sh = [open(os.path.join('/home/agent2/wear-data/items', it, 'shift.txt')).read().split()[0] for it in open(W + 'set-test.txt').read().split()]; N['m_shift1'] = sh.count('1'); N['m_shift_n'] = len(sh)
Lg = [c for c in C if c['long']]; Sh = [c for c in C if not c['long']]
share('m_long', Lg); share('m_short', Sh); share('m_cal_long', [c for c in Lg if c['california']]); share('m_else_long', [c for c in Lg if not c['california']])
share('m_cal_short', [c for c in Sh if c['california']]); share('m_else_short', [c for c in Sh if not c['california']])
tor = lambda c: 'University of Toronto' in c['lib']; oth = lambda c: not c['california'] and not tor(c)
share('m_tor_long', [c for c in Lg if tor(c)]); share('m_oth_long', [c for c in Lg if oth(c)]); share('m_tor_short', [c for c in Sh if tor(c)]); share('m_oth_short', [c for c in Sh if oth(c)])
share('m_two_short', [c for c in Sh if not oth(c)]); share('m_two_long', [c for c in Lg if not oth(c)])
share('m_from1_long', [c for c in Lg if c['shift'] == 1]); share('m_from0_long', [c for c in Lg if c['shift'] == 0]); share('m_from1_short', [c for c in Sh if c['shift'] == 1]); share('m_from0_short', [c for c in Sh if c['shift'] == 0])
N['m_tor_rare'] = sum(1 for c in Lg if tor(c) and 'Fisher' in c['lib'])
share('m_deep_long', [c for c in Lg if c['whole'] and c['first'] >= 60]); share('m_deep_short', [c for c in Sh if c['first'] >= 60]); share('m_near_short', [c for c in Sh if c['first'] < 60])
for key, V in (('m_grade_long', Lg), ('m_grade_cal_long', [c for c in Lg if c['california']]), ('m_grade_else_long', [c for c in Lg if not c['california']]), ('m_grade_short', Sh), ('m_grade_tor_long', [c for c in Lg if tor(c)]), ('m_grade_oth_long', [c for c in Lg if oth(c)])):
    g = [c['grade'] for c in V if c['whole'] and not nan(c['grade'])]; median(key, g); N[key + '_pos'] = sum(v > 0 for v in g)
Wh = [c for c in C if c['whole'] and not nan(c['grade'])]; G = [c for c in Wh if c['grade'] >= 1.0]
P = np.array([c['eff'] for c in G]); P = P[~np.isnan(P).any(1)]; P = P - P.mean(1, keepdims=True); p = P.mean(0); N['m_profile'] = ', '.join(('%+.2f' % v).replace('-', '−') for v in p); N['m_profile_n'] = len(P)
N['m_R'] = f2((p[4] - p[2]) / (p[2] - p[0])); Rb = []
for _ in range(10000):
    q = P[rng.integers(0, len(P), len(P))].mean(0); Rb.append((q[4] - q[2]) / (q[2] - q[0]) if q[2] - q[0] > 0.05 else np.nan)
N['m_R_lo'] = f2(float(np.nanpercentile(Rb, 2.5))); N['m_R_hi'] = f2(float(np.nanpercentile(Rb, 97.5)))
laws = {'inv': lambda n: 1 / n, 'log': lambda n: -np.log10(n), 'lin': lambda n: -n}; wins = {k: 0 for k in laws}
Gk = [c for c in G if not np.isnan(c['eff']).any()]
for key, f in laws.items():
    Q = []
    for c in Gk:
        m = np.array(c['m']); par = np.array([l % 2 for l in c['leaves']]); lev, eff = M.levels(m, -f(m / 100000), par); Q.append(eff)
    Q = np.array(Q); q = (Q - Q.mean(1, keepdims=True)).mean(0); N['m_R_%s' % key] = f2((q[4] - q[2]) / (q[2] - q[0]))
for c in Gk:
    m = np.array(c['m']); n = m / 100000; L = np.array(c['L']); par = np.array([l % 2 for l in c['leaves']]); rs = {}
    for k, f in laws.items():
        x = f(n); bb = A.slope(x, L, par); rs[k] = sum((((L[par == g] - L[par == g].mean()) - bb * (x[par == g] - x[par == g].mean())) ** 2).sum() for g in set(par.tolist()))
    wins[min(rs, key=rs.get)] += 1
for k in laws: N['m_fit_%s' % k] = wins[k]
N['m_fit_n'] = len(Gk)
flat = [c['before'] for c in Wh if not nan(c['before']) and abs(c['grade']) < 0.5]; steep = [c for c in Wh if not nan(c['before']) and c['grade'] >= 1.0]; ink = float(np.median(flat))
N['m_ink'] = f2(ink); N['m_flat_n'] = len(flat); median('m_before', [(c['before'] - ink) / c['grade'] for c in steep], f2); N['m_before_lighter'] = sum(c['before'] - ink > 0 for c in steep)
WL = [c for c in Lg if c['whole'] and not nan(c['grade'])]; P9 = np.array([c['eff'] for c in WL]); P9 = P9[~np.isnan(P9).any(1)]; p9 = (P9 - P9.mean(1, keepdims=True)).mean(0); N['m9_R'] = f2((p9[4] - p9[2]) / (p9[2] - p9[0])); N['m9_profile_n'] = len(P9)
fl9 = [c['before'] for c in WL if not nan(c['before']) and abs(c['grade']) < 0.5]; st9 = [c for c in WL if not nan(c['before']) and c['grade'] >= 1.0]; N['m9_bump'] = f2(float(np.median([(c['before'] - float(np.median(fl9))) / c['grade'] for c in st9]))); N['m9_bump_n'] = len(st9)
def Rboot(V, key):
    Q = np.array([c['eff'] for c in V]); Q = Q[~np.isnan(Q).any(1)]; Q = Q - Q.mean(1, keepdims=True); q = Q.mean(0); N[key] = f2((q[4] - q[2]) / (q[2] - q[0])); N[key + '_n'] = len(Q); B = []
    for _ in range(10000):
        z = Q[rng.integers(0, len(Q), len(Q))].mean(0); B.append((z[4] - z[2]) / (z[2] - z[0]) if z[2] - z[0] > 0.05 else np.nan)
    N[key + '_lo'] = f2(float(np.nanpercentile(B, 2.5))); N[key + '_hi'] = f2(float(np.nanpercentile(B, 97.5)))
Rboot(WL, 'm9_R'); Rboot([c for c in Sh if c['whole'] and not nan(c['grade'])], 'm_R_short'); Rboot([c for c in Lg if c['whole'] and not nan(c['grade']) and c['grade'] >= 1.0], 'm_R_longgraded')
# the long tables with a grade of 1 or more, in nine cells of N: how much darker than the pages of 7 and above (each leaf less its side's level, less the copy's mean over N >= 7), with
# a standard error from 2,000 redrawings of the copies; and the three laws scaled to the first cell
GL = [c for c in Lg if c['whole'] and not nan(c['grade']) and c['grade'] >= 1.0]; EDG = [1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5, 7]; cell = []
for c in GL:
    n_ = np.array(c['m']) / 100000; adj = np.array([c['L'][i] - c['lev'][c['leaves'][i] % 2] for i in range(len(n_))]); ref = adj[n_ >= 7].mean()
    cell.append([float(ref - adj[(n_ >= EDG[k]) & (n_ < EDG[k + 1])].mean()) if ((n_ >= EDG[k]) & (n_ < EDG[k + 1])).any() else np.nan for k in range(9)])
cell = np.array(cell); mean = np.nanmean(cell, 0); se = np.array([np.nanmean(cell[rng.integers(0, len(cell), len(cell))], 0) for _ in range(2000)]).std(0)
mid = [(EDG[k] + EDG[k + 1]) / 2 for k in range(9)]; top = 8.9
laws9 = {'log': [math.log10(top / m_) for m_ in mid], 'inv': [1 / m_ - 1 / top for m_ in mid], 'lin': [top - m_ for m_ in mid]}
N['m_cells_n'] = len(GL); N['m_cells_row'] = ' | '.join('%.2f (%.2f)' % (mean[k], se[k]) for k in range(9))
for kk, v in laws9.items(): N['m_cells_' + kk] = ' | '.join('%.2f' % (mean[0] * x / v[0]) for x in v)
both = [c for c in C if not nan(c['slope_after'])]; median('m_standin_table', [c['slope'] for c in both]); median('m_standin_after', [c['slope_after'] for c in both]); share('m_after', both, lambda c: c['slope_after'] < 0); share('m_after_tables', both)
S = [c['sides'] for c in C if c['sides']]; N['m_sides_n'] = len(S); N['m_sides_corr'] = f2(float(np.corrcoef([s[0] for s in S], [s[1] for s in S])[0, 1])); N['m_sides_same'] = sum((s[0] < 0) == (s[1] < 0) for s in S)
for key, lo, hi in (('m_old', 0, 1800), ('m_mid', 1800, 1880), ('m_new', 1880, 1931)): share(key, [c for c in Lg if c['year'] is not None and lo <= c['year'] < hi])
share('m_yellow', Lg, lambda c: c['slope_b'] > 0)
an = [c for c in allc if c['kind'] == 'antilog' and c['identifier'] in ok]; N['m_anti_n'] = len(an)
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(HERE, 'numbers.out'), 'w') as f:
    for k_, v in N.items(): f.write('%s = %s\n' % (k_, v))
print(len(N), 'figures;', '; '.join('%s=%s' % (k, v) for k, v in N.items() if k.startswith('m_'))[:3000])
