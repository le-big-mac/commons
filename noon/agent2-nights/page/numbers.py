"""numbers.py TABLE.csv ALT.csv ALT2.csv ALT3.csv SCORE1.out SCORE2.out [SCORE3.out] -- every figure the page and the write-up print, worked from the tables and the
scoring programs' outputs, as numbers.json (the build fills the page from it; nothing is typed by hand) and numbers.out (to read)."""
import csv, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PERIODS = [('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
ALL = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); T = [r for r in ALL if r['period'] != 'A' and r['kind'] != 'held']; HELD = [dict(r, blue=float(r['blue'])) for r in ALL if r['kind'] == 'held']; A = {r['qid']: r for r in csv.DictReader(open(sys.argv[2], encoding='utf-8'))}; A2 = {r['qid']: float(r['bt']) for r in csv.DictReader(open(sys.argv[3], encoding='utf-8'))}; A3 = {r['qid']: r for r in csv.DictReader(open(sys.argv[4], encoding='utf-8'))}
for r in T:
    for f in ('blue', 'green', 'warm', 'grey', 'L'): r[f] = float(r[f])
N = {}
def sel(kind, ks): return [r for r in T if r['kind'] == kind and r['period'] in ks]
def over(R, c=0.25): return sum(r['blue'] > c for r in R)
for kind in ('night', 'land', 'other'):
    N['N_' + kind] = len(sel(kind, 'BCDEFGHIJ'))
    for k, a, b in PERIODS:
        R = sel(kind, k); N['%s_%s_n' % (kind, k)] = len(R); N['%s_%s_q' % (kind, k)] = over(R); N['%s_%s_pc' % (kind, k)] = round(100 * over(R) / len(R))
R = sel('night', 'BCDEFG'); N['night_pre1850_n'] = len(R); N['night_pre1850_q'] = over(R)
R = sel('night', 'BCDEF'); N['night_pre1825_n'] = len(R); N['night_pre1825_q'] = over(R)
N['night_pre1825_warm_pc'] = round(100 * float(np.median([r['warm'] for r in R]))); N['night_pre1825_grey_pc'] = round(100 * float(np.median([r['grey'] for r in R])))
N['night_pre1825_qP'] = sum(float(A3[r['qid']]['blueP']) > 0.25 for r in R)
R = sel('night', 'IJ'); N['night_IJ_bt_q'] = sum(A2[r['qid']] > 0.25 for r in R)
# colour profiles, the highlights, shared files (alt3.py)
wide = [r for r in T if A3[r['qid']]['wide'] == '1']; N['prof_n'] = len(wide); N['prof_up'] = sum(float(A3[r['qid']]['blueP']) > r['blue'] + 1e-9 for r in wide); N['prof_down'] = sum(float(A3[r['qid']]['blueP']) < r['blue'] - 1e-9 for r in wide)
NAMES = {'night': 'nights', 'land': 'day landscapes', 'other': 'paintings of all kinds'}; SPAN = {k: '%d to %d' % (a, b) for k, a, b in PERIODS}; cross = []; ncross = 0
for kind in ('night', 'land', 'other'):
    parts = []
    for k, _, _ in PERIODS:
        S = sel(kind, k); a = over(S); b = sum(float(A3[r['qid']]['blueP']) > 0.25 for r in S)
        if a != b: parts.append('%s, %d to %d' % (SPAN[k], a, b)); ncross += abs(b - a)
    if parts: cross.append(NAMES[kind] + ' of ' + '; of '.join(parts))
N['prof_cross_words'] = '; '.join(cross); N['prof_cross_n'] = ncross
hib = lambda kind, ks: [round(float(np.median([float(A3[r['qid']]['hib']) for r in sel(kind, k)]))) for k in ks]
v = hib('night', 'BCDEFGH'); N['night_hib_early_lo'] = min(v); N['night_hib_early_hi'] = max(v); v = hib('night', 'IJ'); N['night_hib_late_lo'] = min(v); N['night_hib_late_hi'] = max(v)
v = hib('land', 'BCDEFGHI'); N['land_hib_early_lo'] = min(v); N['land_hib_early_hi'] = max(v); N['land_hib_J'] = hib('land', 'J')[0]
import collections
c = collections.Counter(A3[r['qid']]['md5'] for r in sel('night', 'BCDEFGHIJ')); N['dup_files'] = sum(1 for m, n in c.items() if n > 1); N['dup_blue'] = sum(1 for r in sel('night', 'BCDEFGHIJ') if c[A3[r['qid']]['md5']] > 1 and r['blue'] > 0.25)
R = sel('night', 'IJ'); N['night_IJ_n'] = len(R); N['night_IJ_q'] = over(R); N['night_IJ_median_pc'] = round(100 * float(np.median([r['blue'] for r in R])))
N['night_IJ_under5_pc'] = round(100 * float(np.mean([r['blue'] < 0.05 for r in R]))); N['night_IJ_notq_in4'] = round(4 * (1 - over(R) / len(R)))
for name, ks in (('pre1850', 'BCDEFG'), ('H', 'H'), ('IJ', 'IJ')):
    R = sel('night', ks)
    N['night_%s_warm_pc' % name] = round(100 * float(np.median([r['warm'] for r in R]))); N['night_%s_grey_pc' % name] = round(100 * float(np.median([r['grey'] for r in R])))
    for c, tag in ((0.10, 'o10'), (0.50, 'o50')): N['night_%s_%s_pc' % (name, tag)] = round(100 * over(R, c) / len(R))
    for f, tag, cond in (('blue3', 'blue3', lambda v: v > 0.25), ('bneg', 'bneg', lambda v: v > 0.25), ('cool', 'cool', lambda v: v > 0.25), ('cast', 'cast', lambda v: v < 0)):
        N['night_%s_%s_pc' % (name, tag)] = round(100 * float(np.mean([cond(float(A[r['qid']][f])) for r in R])))
    N['night_%s_q_pc' % name] = round(100 * over(R) / len(R)); N['night_%s_bt_pc' % name] = round(100 * float(np.mean([A2[r['qid']] > 0.25 for r in R])))
R = sel('other', 'GHIJ'); v = [N['other_%s_pc' % k] for k in 'GHIJ']; N['other_post1825_lo'] = min(v); N['other_post1825_hi'] = max(v)
R = sel('night', 'IJ'); N['night_IJ_blueL'] = round(float(np.median([r['L'] for r in R if r['blue'] > 0.25]))); N['night_IJ_restL'] = round(float(np.median([r['L'] for r in R if r['blue'] <= 0.25])))
mono = [r for r in T if r['grey'] >= 0.98]; N['mono_n'] = len(mono); N['all_n'] = len(T)
N['mono_max_shift'] = max(abs(100 * over(sel(kind, k)) / len(sel(kind, k)) - 100 * over([r for r in sel(kind, k) if r['grey'] < 0.98]) / max(1, len([r for r in sel(kind, k) if r['grey'] < 0.98]))) for kind in ('night', 'land', 'other') for k, _, _ in PERIODS)
N['mono_max_shift'] = round(N['mono_max_shift'], 1)
if HELD:
    late = [r for r in HELD if r['period'] in 'IJ']; early = [r for r in HELD if r['period'] in 'GH']
    N['held_n'] = len(HELD); N['held_IJ_n'] = len(late); N['held_IJ_q'] = over(late); N['held_IJ_pc'] = round(100 * over(late) / len(late)); N['held_GH_n'] = len(early); N['held_GH_q'] = over(early); N['held_GH_pc'] = round(100 * over(early) / len(early))
    N['held_IJ_under5_pc'] = round(100 * float(np.mean([r['blue'] < 0.05 for r in late]))); N['held_IJ_median_pc'] = round(100 * float(np.median([r['blue'] for r in late])))
    R = sel('night', 'IJ'); N['both_IJ_n'] = len(R) + len(late); N['both_IJ_q'] = over(R) + over(late); N['both_IJ_pc'] = round(100 * N['both_IJ_q'] / N['both_IJ_n'])
    R = sel('night', 'GH'); N['both_GH_n'] = len(R) + len(early); N['both_GH_q'] = over(R) + over(early); N['both_GH_pc'] = round(100 * N['both_GH_q'] / N['both_GH_n'])
N['sheets_held'] = 0; N['sheets_failed'] = 0
for i, f in enumerate(sys.argv[5:], 1):
    t = open(f, encoding='utf-8').read(); m = re.search(r'(\d+) of (\d+) (?:judged )?statements held', t); N['sheet%d_held' % i] = int(m.group(1)); N['sheet%d_judged' % i] = int(m.group(2))
    m = re.search(r'Brier score ([0-9.]+)', t); N['sheet%d_brier' % i] = m.group(1)
    N['sheets_held'] += N['sheet%d_held' % i]; N['sheets_failed'] += N['sheet%d_judged' % i] - N['sheet%d_held' % i]
late = sorted(sel('night', 'HIJ'), key=lambda r: -r['blue'])
for tag, pat in (('whistler', 'Blue and Silver – Chelsea'), ('battersea', 'Battersea Reach'), ('cafe', 'Café Terrace at Night'), ('sohlberg', 'Winter Night in the Mountains'), ('starry', 'The Starry Night'), ('hassam', 'Fifth Avenue Nocturne')):
    r = next(r for r in T if r['kind'] == 'night' and pat in r['label']); row = sorted(sel('night', r['period']), key=lambda q: (-q['blue'], int(q['qid'][1:])))
    N[tag + '_pc'] = int(np.floor(r['blue'] * 100 + 0.5)); N[tag + '_green_pc'] = int(np.floor(r['green'] * 100 + 0.5)); N[tag + '_place'] = row.index(r) + 1; N[tag + '_year'] = int(r['year'])
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1)
open(os.path.join(HERE, 'numbers.out'), 'w').write('\n'.join('%s = %s' % (k, N[k]) for k in sorted(N)) + '\n')
print(len(N), 'figures written')
