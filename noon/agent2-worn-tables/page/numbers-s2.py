"""numbers-s2.py -- the figures of the SECOND sheet, added to numbers.json: names that begin with s2_ are counted as the sheet was sealed (mend.py;
the four tables that are not tables of logarithms count, the eight with a wrong end page do not), names that begin with e2_ are the mended
count (mend_e.py: rule M1 only at a table's ends, the four left out, the wrong end pages dropped).  Shares with Wilson's interval (95 in 100),
medians with an interval from 10,000 redrawings of the copies (seed 20261202).  Also e1_: the FIRST set counted with mend_e.py, to see whether
rule M1 mattered there (looked at after the fact)."""
import csv, json, math, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M, mend_e as ME
from math import comb
W = '/home/agent2/wear/'; HERE = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(HERE, 'numbers.json'))); rng = np.random.default_rng(20261202)
N = {k: v for k, v in N.items() if not k.startswith(('s2_', 'e2_', 'e1_'))}
f1 = lambda v: ('%.1f' % (v + 0.0 if abs(v) >= 0.05 else 0.0)).replace('-', '−'); f2 = lambda v: ('%.2f' % (v if abs(v) >= 0.005 else 0.0)).replace('-', '−'); nan = math.isnan
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return max(0, c - h), min(1, c + h)
def share(key, V, f=lambda c: c['slope'] < 0):
    k = sum(1 for c in V if f(c)); n = len(V); N[key + '_k'] = k; N[key + '_n'] = n
    if n: lo, hi = wilson(k, n); N[key + '_pct'] = int(math.floor(100 * k / n + 0.5)); N[key + '_lo'] = int(math.floor(100 * lo + 0.5)); N[key + '_hi'] = int(math.floor(100 * hi + 0.5)); N[key + '_coin'] = int(round(1 / (sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n)))   # a fair coin gives k or more of n once in so many tries
def median(key, v, fmt=f2):
    v = np.array(v, float); N[key + '_n'] = len(v)
    if len(v): b = np.median(rng.choice(v, (10000, len(v))), axis=1); N[key] = fmt(float(np.median(v))); N[key + '_lo'] = fmt(float(np.percentile(b, 2.5))); N[key + '_hi'] = fmt(float(np.percentile(b, 97.5)))
A2 = (W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt')
def way(pre, mod, anch, conf):
    allc = mod.copies(*A2, cands=W + 'candidates-23.csv', anchors=W + anch); ok = set(open(W + conf).read().split()); C = [c for c in allc if c['identifier'] in ok and c['kind'] == 'log']
    N[pre + 'measured'] = len(allc); N[pre + 'count'] = len(C); Sh = [c for c in C if not c['long']]; N[pre + 'long_n'] = len(C) - len(Sh)
    two = lambda c: c['california'] or 'University of Toronto' in c['lib']
    share(pre + 'short', Sh); share(pre + 'two', [c for c in Sh if two(c)]); share(pre + 'oth', [c for c in Sh if not two(c)]); share(pre + 'cal', [c for c in Sh if c['california']]); share(pre + 'tor', [c for c in Sh if 'University of Toronto' in c['lib']])
    N[pre + 'first_min'] = min(c['first'] for c in Sh); N[pre + 'first_150'] = sum(c['first'] >= 150 for c in Sh)
    g = [c['grade'] for c in Sh if c['whole'] and not nan(c['grade'])]; median(pre + 'grade', g); N[pre + 'grade_pos'] = sum(v > 0 for v in g)
    Wh = [c for c in C if c['whole'] and not nan(c['grade'])]; flat = [c['before'] for c in Wh if not nan(c['before']) and abs(c['grade']) < 0.5]; steep = [c for c in Wh if not nan(c['before']) and c['grade'] >= 1.0]; ink = float(np.median(flat))
    N[pre + 'ink'] = f2(ink); N[pre + 'flat_n'] = len(flat); median(pre + 'before', [(c['before'] - ink) / c['grade'] for c in steep]); N[pre + 'before_lighter'] = sum(c['before'] - ink > 0 for c in steep)
    both = [c for c in C if not nan(c['slope_after'])]; median(pre + 'standin_table', [c['slope'] for c in both]); median(pre + 'standin_after', [c['slope_after'] for c in both]); share(pre + 'after', both, lambda c: c['slope_after'] < 0); share(pre + 'after_tables', both)
    G = [c for c in Wh if c['grade'] >= 1.0]; P = np.array([c['eff'] for c in G]); P = P[~np.isnan(P).any(1)]; p = (P - P.mean(1, keepdims=True)).mean(0)
    N[pre + 'profile'] = ', '.join(('%+.2f' % v).replace('-', '−') for v in p); N[pre + 'profile_n'] = len(P); N[pre + 'R'] = f2((p[4] - p[2]) / (p[2] - p[0]))
    S = [c['sides'] for c in C if c['sides']]; N[pre + 'sides_n'] = len(S); N[pre + 'sides_corr'] = f2(float(np.corrcoef([s[0] for s in S], [s[1] for s in S])[0, 1])); N[pre + 'sides_same'] = sum((s[0] < 0) == (s[1] < 0) for s in S)
    N[pre + 'dropped'] = sum(c['dropped'] for c in C); N[pre + 'leaves'] = sum(c['n'] for c in C)
    return C
Cs = way('s2_', M, 'anchors-2.csv', 'confirmed-2.txt'); Ce = way('e2_', ME, 'anchors-2e.csv', 'confirmed-2e.txt')
# after the referee's third look (found after the fact, none of it sealed): how far the mended count leans on a table's first pages, the size
# in bands, the other libraries one by one, and whether the print on the pages explains the fall (ink.py)
import analysis as A_
def slope_of(c, keep=lambda i, c: True, xf=lambda n: 1 / n):
    idx = [i for i in np.argsort(c['m']) ]; idx = [i for k, i in enumerate(idx) if keep(k, c)]
    n = np.array(c['m'])[idx] / 100000; L = np.array(c['L'])[idx]; par = np.array([c['leaves'][i] % 2 for i in idx])
    return A_.slope(xf(n), L, par)
She = [c for c in Ce if not c['long']]
for key, drop in (('e2_drop1', 1), ('e2_drop2', 2)):
    v = [slope_of(c, lambda k, c, d=drop: k >= d) for c in She]; N[key + '_k'] = sum(x < 0 for x in v); N[key + '_n'] = len(v); N[key + '_coin'] = int(round(1 / (sum(comb(len(v), i) for i in range(N[key + '_k'], len(v) + 1)) / 2 ** len(v))))
v = [-slope_of(c, xf=lambda n: n) for c in She]; N['e2_lin_k'] = sum(x < 0 for x in v); N['e2_lin_n'] = len(v)       # on the page's number itself: below nought here means lighter toward the end
g = [c['grade'] for c in She if c['whole'] and not nan(c['grade'])]; N['e2_fall1'] = sum(x >= 1 for x in g); N['e2_rise1'] = sum(x <= -1 for x in g); N['e2_near0'] = sum(abs(x) < 0.5 for x in g)
N['e2_grade_coin2'] = '%.2f' % min(1.0, 2 * sum(comb(len(g), i) for i in range(N['e2_grade_pos'], len(g) + 1)) / 2 ** len(g))
for key, word in (('e2_ia', 'Internet Archive'), ('e2_loc', 'Library of Congress'), ('e2_duke', 'Duke')):
    V = [c for c in She if word in c['lib']]; N[key + '_k'] = sum(c['slope'] < 0 for c in V); N[key + '_n'] = len(V)
assert N['e2_ia_n'] + N['e2_loc_n'] + N['e2_duke_n'] == N['e2_oth_n'], 'the other libraries are not these three'
def ink_figures(pre, V, inkfile):
    INK = {(r['identifier'], int(r['leaf'])): float(r['ink']) for r in csv.DictReader(open(W + inkfile))}; s0, s1, bi, co, mi = [], [], [], [], []; num = den = 0.0
    for c in V:
        lv = c['leaves']; x = 100000 / np.array(c['m']); L = np.array(c['L']); par = np.array([l % 2 for l in lv]); ink = np.array([INK[(c['identifier'], l)] for l in lv]); sides = sorted(set(par.tolist())); k = len(sides)
        X0 = np.stack([(par == s_).astype(float) for s_ in sides] + [x], 1); X1 = np.column_stack([X0, ink]); b0 = np.linalg.lstsq(X0, L, rcond=None)[0]; b1 = np.linalg.lstsq(X1, L, rcond=None)[0]; bI = np.linalg.lstsq(X0, ink, rcond=None)[0]
        s0.append(b0[k]); s1.append(b1[k]); co.append(b1[k + 1]); bi.append(bI[k]); mi.append(float(ink.mean())); rL = L - X0 @ b0; rI = ink - X0 @ bI; num += float(rL @ rI); den += float(rI @ rI)
    s0, s1, bi, co = map(np.array, (s0, s1, bi, co)); n = len(V)
    N[pre + 'ink_n'] = n; N[pre + 'ink_more_k'] = int((bi > 0).sum()); N[pre + 'ink_more_pct'] = int(round(100 * 0.9 * float(np.median(bi)) / float(np.median(mi)))); N[pre + 'ink_coef_neg'] = int((co < 0).sum())
    N[pre + 'ink_with_k'] = int((s1 < 0).sum()); N[pre + 'ink_without_k'] = int((s0 < 0).sum()); N[pre + 'ink_pooled'] = f2(num / den); N[pre + 'ink_slope_with'] = f2(float(np.median(s1))); N[pre + 'ink_slope_without'] = f2(float(np.median(s0)))
ink_figures('e2_', She, 'ink-2.csv')
if os.path.exists(W + 'ink-1.csv') and sum(1 for _ in open(W + 'ink-1.csv')) > 6400:
    ok1_ = set(open(W + 'confirmed-1.txt').read().split()); C1m = [c for c in M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv') if c['identifier'] in ok1_ and c['kind'] == 'log']
    ink_figures('m_short_', [c for c in C1m if not c['long']], 'ink-1.csv'); ink_figures('m_long_', [c for c in C1m if c['long']], 'ink-1.csv')
# the design, and what the eye found
T = [r for r in csv.DictReader(open(W + 'tables-23.csv')) if r['identifier'] in set(open(W + 'set-23.txt').read().split())]; P = list(csv.DictReader(open(W + 'plan-23.csv')))
byL = {}
for r in csv.DictReader(open(W + 'tones-2.csv')):
    if r['role'] == 'table': byL.setdefault(r['identifier'], []).append(float(r['L']))
N['s2_white'] = sum(1 for it, v in byL.items() if float(np.median(v)) >= 97)
N['s2_candidates'] = sum(1 for _ in csv.DictReader(open(W + 'candidates-23.csv', encoding='utf-8'))); N['s2_tables'] = len(T); N['s2_pictures'] = len(P); N['s2_fetched'] = sum(1 for _ in csv.DictReader(open(W + 'tones-2.csv')))
K1 = list(csv.DictReader(open('/home/agent2/wear-referee/key/chains-s2-key.csv'))); KE = list(csv.DictReader(open('/home/agent2/wear-referee/key/chains-s2e-key.csv'))); KF = list(csv.DictReader(open('/home/agent2/wear-referee/key/chains-s2e-final-key.csv')))
N['s2_sheets'] = len(K1); N['s2_nosheet'] = len(T) - len(K1); N['e2_sheets_first'] = len(KE); N['e2_sheets'] = len(KF); N['e2_extra'] = sum(1 for _ in open(W + 'class-m1ends-2.txt') if _.strip()); N['e2_again'] = sum(1 for _ in csv.DictReader(open(W + 'need-s2e.csv')))
E = list(csv.DictReader(open(W + 'eye-2.csv'))); N['e2_notlog'] = sum(r['what'] == 'notlog' for r in E); N['e2_trim'] = sum(r['what'] == 'drop' for r in E); N['e2_trim_e'] = sum(r['what'] == 'drop' and r['why'].startswith('e') for r in E)
N['e2_moved'] = sum(1 for _ in csv.DictReader(open(W + 'anchors-2e.csv'))); N['s2_moved'] = sum(1 for _ in csv.DictReader(open(W + 'anchors-2.csv')))
m = re.search(r'all the main table: (\d+); first numbers read on counted pages: (\d+) agree with the program, (\d+) do not', open(W + 'confirm-2e.out').read()); N['e2_confirmed'] = int(m.group(1)); N['e2_read_agree'] = int(m.group(2)); N['e2_read_off'] = int(m.group(3))
m = re.search(r'all the main table: (\d+); first numbers read on counted pages: (\d+) agree with the program, (\d+) do not', open(W + 'confirm-2.out').read()); N['s2_confirmed'] = int(m.group(1)); N['s2_read_agree'] = int(m.group(2)); N['s2_read_off'] = int(m.group(3))
t = open(W + 'score-2.tally.out').read(); m = re.search(r'held both ways: (\d+) of 8; not held: (\d+); left out as not scorable one way: (\d+); expected by my odds over the (\d+) scored lines: ([\d.]+); Brier score ([\d.]+)', t)
N['s2_held_both'], N['s2_not_held'], N['s2_not_scorable'], N['s2_scored'] = (int(m.group(i)) for i in (1, 2, 3, 4)); N['s2_expected'] = m.group(5); N['s2_brier'] = m.group(6)
N['s2_letters'] = re.search(r'^SCORE: (.*)$', open(W + 'score-2.first.out').read(), re.M).group(1); N['e2_letters'] = re.search(r'^SCORE: (.*)$', open(W + 'score-2e.first.out').read(), re.M).group(1)
# both sets' short tables together (the first set as its mended count has it), and the first set counted with M1 only at the ends
N['both_short_k'] = N['m_short_k'] + N['e2_short_k']; N['both_short_n'] = N['m_short_n'] + N['e2_short_n']; lo, hi = wilson(N['both_short_k'], N['both_short_n']); N['both_short_pct'] = int(math.floor(100 * N['both_short_k'] / N['both_short_n'] + 0.5)); N['both_short_lo'] = int(math.floor(100 * lo + 0.5)); N['both_short_hi'] = int(math.floor(100 * hi + 0.5))
ok1 = set(open(W + 'confirmed-1.txt').read().split()); C1 = [c for c in ME.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv') if c['identifier'] in ok1 and c['kind'] == 'log']
share('e1_short', [c for c in C1 if not c['long']]); share('e1_long', [c for c in C1 if c['long']])
# how many titles name tables or logarithms: the first set's short tables were found by such titles, the second set's mostly not
DG = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))['groups']; tt = lambda g: sum(1 for r in DG[g] if re.search(r'table|tafel|logarithm|tavole', r[2], re.I))
assert len(DG['fresh']) == N['e2_short_n'] and len(DG['short']) == N['m_short_n']
N['m_short_tabletitle'] = tt('short'); N['e2_tabletitle'] = tt('fresh'); N['e2_textbooks'] = N['e2_short_n'] - tt('fresh'); N['m_short_near_n'] = N['m_near_short_n']
for tag, f in (('ed2', 'editions-2.out'), ('ed1s', 'editions-1s.out'), ('ed1l', 'editions-1l.out')):      # copies of one edition (editions.py)
    t = open(W + f).read(); m = re.search(r'(\d+) copies, (\d+) of them in (\d+) editions', t); N[tag + '_copies'], N[tag + '_n'] = int(m.group(2)), int(m.group(3))
    m = re.search(r'WITHIN: spread of the slope within an edition \(sd\) ([\d.]+); dealt at random: median ([\d.]+); as small or smaller in (\d+) of 10000', t); N[tag + '_sd'], N[tag + '_sd_random'], N[tag + '_deals'] = m.group(1), m.group(2), '{:,}'.format(int(m.group(3)))
    m = re.search(r'ONE WAY: editions whose copies all go one way: (\d+) of', t); N[tag + '_oneway'] = int(m.group(1))
def deals_of(f, start, which='dealt at random'):
    t = open(W + f).read(); t = t[t.index(start):]; m = re.search(r'WITHIN a family the slope spreads by ([\d.]+) \(sd\); dealt at random: median ([\d.]+), as small or smaller in (\d+) of 10000; dealt among copies of the same kind of library: median ([\d.]+), as small or smaller in (\d+) of 10000', t); return m
m = deals_of('families.out', 'second set'); N['fam2_author_deals'] = '{:,}'.format(int(m.group(3))); N['fam2_author_sd'] = m.group(1); N['fam2_author_sd_random'] = m.group(2)
m = deals_of('families-title.out', 'second set'); N['fam2_title_deals'] = '{:,}'.format(int(m.group(3)))
m = deals_of('families-titleyear.out', 'second set'); N['ed2_deals_lib'] = '{:,}'.format(int(m.group(5))); assert m.group(1) == N['ed2_sd'] and '{:,}'.format(int(m.group(3))) == N['ed2_deals'], 'editions.py and families.py differ on the printings'
m = deals_of('families-titleyear.out', 'first set, short'); N['ed1s_deals_lib'] = '{:,}'.format(int(m.group(5)))
t = open(W + 'families.out').read(); m = re.search(r'second set[^\n]*in (\d+) families of two or more: (\d+)', t); N['fam2_author_n'], N['fam2_author_copies'] = int(m.group(1)), int(m.group(2))
t = open(W + 'pair-profiles.out').read(); m = re.search(r'second set +as measured +: (\d+) pairs; same printing (\d+) pairs, mean correlation of the two profiles ([+-][\d.]+) \(median [+-][\d.]+\); same title, another year \d+ pairs, mean [+-][\d.]+; all other pairs mean ([+-][\d.]+); a difference as large in (\d+) of 10000', t)
N['pp2_pairs'] = int(m.group(2)); N['pp2_same'] = m.group(3).replace('-', '−'); N['pp2_other'] = m.group(4).replace('-', '−'); N['pp2_deals'] = '{:,}'.format(int(m.group(5)))
N['e2_unread'] = N['s2_tables'] - N['s2_white'] - N['e2_notlog'] - N['e2_count']; assert N['e2_unread'] == 1 and N['s2_white'] == 3
for k in ('s2_candidates', 's2_pictures', 's2_fetched'): N[k + '_c'] = '{:,}'.format(N[k])
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1, ensure_ascii=False)
for k in sorted(N):
    if k.startswith(('s2_', 'e2_', 'e1_', 'both_')): print(k, N[k])
