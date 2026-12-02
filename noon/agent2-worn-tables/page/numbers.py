"""numbers.py COPIES.csv TABLES.csv CANDIDATES.csv TONES.csv PLAN.csv SETFILE SCORE.out TALLY.out PILOT-COPIES.csv -- every figure of the page and the
write-up, from the files, into numbers.json (and numbers.out for the eye).  A share has Wilson's interval (95 in 100); a median has an interval
from 10,000 redrawings of the copies (seed 20261202; the 2.5th and 97.5th in 100).  Figures of looks made AFTER the sheet was scored begin with x_."""
import csv, json, math, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import analysis as A, score1 as S
copies, tables, cands, tones, plan, setf, score, tally, pilot = sys.argv[1:10]
HERE = os.path.dirname(os.path.abspath(__file__)); N = {}; rng = np.random.default_rng(20261202)
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return max(0, c - h), min(1, c + h)
def share(key, k, n):
    lo, hi = wilson(k, n); N[key + '_k'] = k; N[key + '_n'] = n; N[key + '_pct'] = int(math.floor(100 * k / n + 0.5)); N[key + '_lo'] = int(math.floor(100 * lo + 0.5)); N[key + '_hi'] = int(math.floor(100 * hi + 0.5))
def f1(v): return ('%.1f' % v).replace('-', '−')
def f2(v): return ('%.2f' % v).replace('-', '−')
def median(key, v, fmt=f1):
    v = np.array(v, float); b = np.median(rng.choice(v, (10000, len(v))), axis=1); N[key] = fmt(float(np.median(v))); N[key + '_n'] = len(v); N[key + '_lo'] = fmt(float(np.percentile(b, 2.5))); N[key + '_hi'] = fmt(float(np.percentile(b, 97.5)))
T = list(csv.DictReader(open(tables))); cand = {r['identifier']: r for r in csv.DictReader(open(cands, encoding='utf-8'))}
import collections
c = collections.Counter(r['found'] for r in T); N['cand'] = len(T); N['refused'] = c['no-ocr']; N['nochain'] = c['none']; N['chain'] = c['table']
tb = [r for r in T if r['found'] == 'table']; N['pilot'] = sum(1 for r in tb if r['pilot']); N['other'] = sum(1 for r in tb if r['kind'] == 'other')
test = set(open(setf).read().split()); N['test'] = len(test)
P = collections.Counter(r['role'] for r in csv.DictReader(open(plan)) if r['identifier'] in test); N['planned'] = '{:,}'.format(sum(P.values()))
M = collections.Counter(r['role'] for r in csv.DictReader(open(tones)) if r['identifier'] in test); N['measured'] = '{:,}'.format(sum(M.values())); N['unmade'] = sum(P.values()) - sum(M.values())
N['measured_table'] = '{:,}'.format(M['table']); N['measured_before'] = '{:,}'.format(M['before']); N['measured_after'] = '{:,}'.format(M['after'])
C = S.load(copies, setf); Sh = S.load(copies, setf, 'short'); An = S.load(copies, setf, 'antilog')
allrows = [r for r in csv.DictReader(open(copies)) if r['identifier'] in test and not r['pilot']]
N['grey'] = sum(1 for r in allrows if float(r['chroma']) < 3); N['long_planned'] = sum(1 for r in tb if not r['pilot'] and r['kind'] == 'log' and int(r['hits']) >= 24)
nan = math.isnan
share('sign', sum(c['slope'] < 0 for c in C), len(C)); share('short', sum(c['slope'] < 0 for c in Sh), len(Sh))
median('grade', [c['grade'] for c in C if not nan(c['grade'])]); median('grade_short', [c['grade'] for c in Sh if not nan(c['grade'])]); median('slope', [c['slope'] for c in C])
p, k = S.profile(C); N['profile'] = ', '.join(('%+.2f' % v).replace('-', '−') for v in p); N['profile_n'] = k; N['R'] = f2(S.ratio(p))
for i in range(5): N['profile%d' % (i + 1)] = ('%+.2f' % p[i]).replace('-', '−')
Pm = np.array([[c['L%d' % j] for j in range(1, 6)] for c in C]); Pm = Pm[~np.isnan(Pm).any(1)]; Pm = Pm - Pm.mean(1, keepdims=True); Rb = []
for _ in range(10000):
    q = Pm[rng.integers(0, len(Pm), len(Pm))].mean(0); Rb.append((q[4] - q[2]) / (q[2] - q[0]) if q[2] - q[0] > 0.05 else np.nan)
N['R_lo'] = f2(float(np.nanpercentile(Rb, 2.5))); N['R_hi'] = f2(float(np.nanpercentile(Rb, 97.5)))
flat = [c['before'] for c in C if not nan(c['before']) and not nan(c['grade']) and abs(c['grade']) < 0.5]; steep = [c for c in C if not nan(c['before']) and not nan(c['grade']) and c['grade'] >= 1.0]
ink = S.med(flat); N['ink'] = f2(ink); N['flat_n'] = len(flat); median('bump', [(c['before'] - ink) / c['grade'] for c in steep], f2)
deep = [c for c in C if c['first'] >= 60]; shal = [c for c in C if c['first'] < 60]; share('deep', sum(c['slope'] < 0 for c in deep), len(deep)); share('x_shallow', sum(c['slope'] < 0 for c in shal), len(shal))
median('x_grade_deep', [c['grade'] for c in deep if not nan(c['grade'])]); median('x_grade_shallow', [c['grade'] for c in shal if not nan(c['grade'])])
both = [c for c in C if not nan(c['slope_after'])]; median('standin_table', [c['slope'] for c in both]); median('standin_after', [c['slope_after'] for c in both]); share('standin_neg', sum(c['slope_after'] < 0 for c in both), len(both))
share('yellow', sum(c['slope_b'] > 0 for c in C), len(C))
N['anti_grades'] = ', '.join(('%+.2f' % c['grade']).replace('-', '−') for c in An); N['anti_n'] = len(An); N['anti_median'] = f2(S.med([c['grade'] for c in An]))
pl = [r for r in csv.DictReader(open(pilot)) if r['kind'] == 'log']; N['pilot_log'] = len(pl); N['pilot_neg'] = sum(float(r['slope']) < 0 for r in pl)
N['pilot_grade'] = f2(S.med([float(r['grade']) for r in pl if r['grade'] != 'nan'])); N['pilot_anti_grade'] = ', '.join(('%+.2f' % float(r['grade'])).replace('-', '−') for r in csv.DictReader(open(pilot)) if r['kind'] == 'antilog')
sc = [l for l in open(score) if l.startswith('SCORE: ')][0].split()[1:]; N['held'] = sc.count('H'); N['failed'] = sc.count('F'); N['lines'] = len(sc)
t = open(tally).read(); N['expected'] = re.search(r'expected ([\d.]+) to hold', t).group(1); N['brier'] = re.search(r'Brier score ([\d.]+)', t).group(1)
# looks afterwards: by period and by library
def yr(c): y = cand[c['identifier']]['year']; return int(y) if y.isdigit() else None
for key, lo, hi in (('x_old', 0, 1800), ('x_mid', 1800, 1880), ('x_new', 1880, 1931)):
    v = [c for c in C if yr(c) is not None and lo <= yr(c) < hi]; share(key, sum(c['slope'] < 0 for c in v), len(v))
uc = [c for c in C if cand[c['identifier']]['contributor'].startswith('University of California')]; share('x_uc', sum(c['slope'] < 0 for c in uc), len(uc))
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(HERE, 'numbers.out'), 'w') as f:
    for k_, v in N.items(): f.write('%s = %s\n' % (k_, v))
print(len(N), 'figures')
