"""numbers2.py -- the figures of the looks made AFTER the first sheet was scored (all begin with x_), added to numbers.json: bleached scans left
out; the leaves before the table with covers out; the four leaves nearest before the table; the two cameras' sides; what each law of wear would
give for R through these very leaves; which law fits each copy best; the blind eye's calls against the key."""
import csv, json, math, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import analysis as A, score1 as S
W = '/home/agent2/wear/'; HERE = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(HERE, 'numbers.json')))
f2 = lambda v: ('%.2f' % v).replace('-', '−'); f1 = lambda v: ('%.1f' % v).replace('-', '−')
rows = list(csv.DictReader(open(W + 'tones-1.csv'))); by = {}
for r in rows: by.setdefault(r['identifier'], []).append(r)
C = S.load(W + 'copies-1.csv', W + 'set-test.txt'); Sh = S.load(W + 'copies-1.csv', W + 'set-test.txt', 'short'); nan = math.isnan
def fit(it):
    tb = [r for r in by[it] if r['role'] == 'table']; n = np.array([float(r['argument']) / 100000 for r in tb]); L = np.array([float(r['L']) for r in tb]); par = np.array([int(r['leaf']) % 2 for r in tb])
    lev, eff = A.levels(1 / n, L, par); return tb, n, L, par, lev, eff
# bleached
medL = {it: float(np.median([float(r['L']) for r in v if r['role'] == 'table'])) for it, v in by.items()}
for key, V in (('long', C), ('short', Sh)):
    keep = [c for c in V if medL[c['identifier']] < 97]; N['x_bleached_%s' % key] = len(V) - len(keep); N['x_unbleached_%s_k' % key] = sum(c['slope'] < 0 for c in keep); N['x_unbleached_%s_n' % key] = len(keep)
# sides: the level of the odd leaves less that of the even ones
sd = [abs(c['sides']) for c in C + Sh if not nan(c['sides'])]; N['x_sides_max'] = f1(max(sd)); N['x_sides_over5'] = sum(v > 5 for v in sd); N['x_sides_median'] = f1(float(np.median(sd)))
pairs = []
for c in C:
    tb, n, L, par, lev, eff = fit(c['identifier']); sl = {}
    for p in (0, 1):
        s = par == p
        if s.sum() >= 8 and (1 / n[s]).max() - (1 / n[s]).min() > 0.5: sl[p] = A.slope(1 / n[s], L[s], np.zeros(s.sum()))
    if len(sl) == 2: pairs.append((sl[0], sl[1]))
a = np.array([p[0] for p in pairs]); b = np.array([p[1] for p in pairs]); N['x_sides_n'] = len(pairs); N['x_sides_corr'] = f2(float(np.corrcoef(a, b)[0, 1])); N['x_sides_same'] = int(((a < 0) == (b < 0)).sum())
# before-leaves three ways, and the nearest four
def before(it, how):
    tb, n, L, par, lev, eff = fit(it); bf = [r for r in by[it] if r['role'] == 'before' and int(r['leaf']) % 2 in lev]
    if how == 'clean': bf = [r for r in bf if int(r['leaf']) >= 5 and float(r['L']) >= 50]
    if how == 'near': bf = sorted(bf, key=lambda r: -int(r['leaf']))[:4]
    v = [float(r['L']) - lev[int(r['leaf']) % 2] for r in bf]
    if len(v) < (3 if how == 'near' else 4) or nan(eff[0]): return float('nan')
    return float(np.median(v)) if how == 'median' else float(np.mean(v))
for how in ('median', 'clean', 'near'):
    B = {c['identifier']: before(c['identifier'], how) for c in C}
    flat = [B[c['identifier']] for c in C if not nan(B[c['identifier']]) and not nan(c['grade']) and abs(c['grade']) < 0.5]; steep = [c for c in C if not nan(B[c['identifier']]) and not nan(c['grade']) and c['grade'] >= 1.0]
    ink = S.med(flat); r = [(B[c['identifier']] - ink) / c['grade'] for c in steep]
    N['x_bump_%s' % how] = f2(S.med(r)); N['x_bump_%s_n' % how] = len(r); N['x_bump_%s_pos' % how] = sum(v > 0 for v in r); N['x_bump_%s_ink' % how] = f2(ink)
    if how == 'near': N['x_near_lighter'] = sum(B[c['identifier']] > 0 for c in steep)
# what each law would give for R through these very leaves (the copies with all five groups), at one size for every copy
laws = {'inv': lambda n: 1 / n, 'log': lambda n: -np.log10(n), 'lin': lambda n: -n}
for key, f in laws.items():
    P = []
    for c in C:
        if any(nan(c['L%d' % k]) for k in range(1, 6)): continue
        tb, n, L, par, lev, eff = fit(c['identifier']); lev2, eff2 = A.levels(1 / n, -f(n), par); P.append([eff2[k] for k in range(5)])
    P = np.array(P); P = P - P.mean(1, keepdims=True); p = P.mean(0); N['x_R_%s' % key] = f2((p[4] - p[2]) / (p[2] - p[0]))
# which law leaves the least unexplained, copy by copy (tables with a span of four or more and a grade of 1 or more)
wins = {k: 0 for k in laws}; tot = {k: 0.0 for k in laws}; m = 0
for c in C:
    tb, n, L, par, lev, eff = fit(c['identifier'])
    if n.max() / n.min() < 4 or nan(c['grade']) or c['grade'] < 1: continue
    rs = {}
    for k, f in laws.items():
        x = f(n); bb = A.slope(x, L, par); rs[k] = sum((((L[par == g] - L[par == g].mean()) - bb * (x[par == g] - x[par == g].mean())) ** 2).sum() for g in set(par.tolist()))
    wins[min(rs, key=rs.get)] += 1; m += 1
    for k in laws: tot[k] += rs[k]
for k in laws: N['x_fit_%s' % k] = wins[k]; N['x_ss_%s' % k] = int(round(tot[k]))
N['x_fit_n'] = m
# the blind eye
rep = open(W + 'referee-report-1.raw.md', encoding='utf-8').read(); calls = {}
for mm in re.finditer(r'^\| (\d\d) \| ([^|]+) \|', rep, re.M):
    c = mm.group(2).strip(); calls[int(mm.group(1))] = 'A' if c.startswith('A') else 'B' if c.startswith('B') else '-'
key = list(csv.DictReader(open('/home/agent2/wear-referee/key/eye-key.csv'))); assert len(calls) == 16 == len(key)
R = []
for k in key:
    c = calls[int(k['sheet'])]; head = 'A' if k['row_A_is'] == 'head' else 'B'; R.append((k['kind'], float(k['grade']), 'none' if c == '-' else 'head' if c == head else 'end'))
big = [r for r in R if r[0] == 'log' and r[1] >= 1]; rest = [r for r in R if r not in big]
N['x_eye_n'] = len(R); N['x_eye_big'] = len(big); N['x_eye_big_head'] = sum(r[2] == 'head' for r in big); N['x_eye_big_end'] = sum(r[2] == 'end' for r in big); N['x_eye_big_none'] = sum(r[2] == 'none' for r in big)
N['x_eye_rest'] = len(rest); N['x_eye_rest_head'] = sum(r[2] == 'head' for r in rest); N['x_eye_rest_end'] = sum(r[2] == 'end' for r in rest); N['x_eye_rest_none'] = sum(r[2] == 'none' for r in rest)
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(HERE, 'numbers.out'), 'w') as f:
    for k_, v in N.items(): f.write('%s = %s\n' % (k_, v))
print(len(N), 'figures;', {k: v for k, v in N.items() if k.startswith('x_') and not k.startswith('x_old') and not k.startswith('x_mid') and not k.startswith('x_new') and not k.startswith('x_uc') and not k.startswith('x_grade') and not k.startswith('x_shallow')})
