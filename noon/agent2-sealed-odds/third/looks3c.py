"""looks3c.py -- LOOKS AFTER THE REFEREE (3 December 2026): what the referee's report asked for or found, counted again by me from the ledgers.
How much one study (the peel study, 86 lines about one sum) carries; the studies' own differences, each study counted once; the lines priced below
one half, folded to the side I favoured; the corrections without that study, with other sizes of shift, and with the worked rule on the marks that
the score files print (marks known before the outcomes were looked at for this report)."""
import csv, math
import numpy as np
O = '/home/agent2/odds3/'
def load(p, vk): return [dict(r, o=float(r['odds']), v=float(r[vk])) for r in csv.DictReader(open(p, encoding='utf-8')) if r.get(vk, '') not in ('', None)]
L1 = load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome'); L2 = load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome'); L3 = load(O + 'lines3m.csv', 'value'); S3 = load(O + 'lines3.csv', 'value')
rng = np.random.default_rng(20261203)
def boot(sel, f, n=10000):
    by = {}
    for r in sel: by.setdefault(r['study'], []).append((r['o'], r['v'], r.get('p', 0)))
    arrs = [np.array(x) for x in by.values()]; out = []
    for _ in range(n): a = np.concatenate([arrs[i] for i in rng.integers(0, len(arrs), len(arrs))]); out.append(f(a))
    return np.percentile(out, 2.5), np.percentile(out, 97.5)
gap = lambda a: a[:, 1].mean() - a[:, 0].mean()
def row(name, sel): o = np.array([r['o'] for r in sel]); v = np.array([r['v'] for r in sel]); lo, hi = boot(sel, gap); return '   %-46s %4d lines; I said %.3f; held %.3f; held less said %+.3f (%+.3f to %+.3f)' % (name, len(sel), o.mean(), v.mean(), v.mean() - o.mean(), lo, hi)
NP = [r for r in L3 if r['study'] != 'agent2-peel']; PE = [r for r in L3 if r['study'] == 'agent2-peel']
print('1. ONE STUDY'); print(row('the third ledger', L3)); print(row('without the peel study', NP)); print('   the peel study: %d lines; I said %.3f; held %.3f' % (len(PE), np.mean([r['o'] for r in PE]), np.mean([r['v'] for r in PE])))
tot = sum(r['v'] - r['o'] for r in L3); pe = sum(r['v'] - r['o'] for r in PE); print('   the surplus (lines held less lines said, summed): %.1f lines; of it the peel study %.1f' % (tot, pe))
studies = []
for r in L3:
    if r['study'] not in studies: studies.append(r['study'])
g = [np.mean([r['v'] - r['o'] for r in L3 if r['study'] == s_]) for s_ in studies]; k = sum(1 for x in g if x > 0); n = len(g); p = sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
print('   each study counted once: the mean of the %d studies\' differences %+.3f; %d of %d above nought (a fair coin gives %d or more with chance %.3f)' % (n, np.mean(g), k, n, k, p))
print('   by the odds I gave, without the peel study:')
for nm, lo, hi in (('below 0.6', 0, 0.6), ('0.6 to under 0.8', 0.6, 0.8), ('0.8 to under 0.9', 0.8, 0.9), ('0.9 and more', 0.9, 1.01)):
    s_ = [r for r in NP if lo <= r['o'] < hi]; print('      %-18s %3d lines; I said %.3f; held %.3f' % (nm, len(s_), np.mean([r['o'] for r in s_]), np.mean([r['v'] for r in s_])))
print()
print('2. THE LINES PRICED BELOW ONE HALF (more of them holding than I said means I was too sure that they would fail)')
low = [r for r in L3 if r['o'] < 0.5]; print('   %d lines; I said %.3f; held %.3f' % (len(low), np.mean([r['o'] for r in low]), np.mean([r['v'] for r in low])))
conf = np.array([max(r['o'], 1 - r['o']) for r in L3]); right = np.array([r['v'] if r['o'] >= 0.5 else 1 - r['v'] for r in L3]); print('   folded to the side I favoured, all %d lines: I gave my side %.3f on average and it was right %.3f of the time' % (len(L3), conf.mean(), right.mean()))
print()
print('3. THE CORRECTIONS AGAIN')
P = L1 + L2; s12 = float(np.mean([r['v'] for r in P]) - np.mean([r['o'] for r in P])); s1 = float(np.mean([r['v'] for r in L1]) - np.mean([r['o'] for r in L1])); s2 = float(np.mean([r['v'] for r in L2]) - np.mean([r['o'] for r in L2]))
def gain(sel, price, label):
    for r in sel: r['p'] = price(r)
    d = lambda a: ((a[:, 0] - a[:, 1]) ** 2 - (a[:, 2] - a[:, 1]) ** 2).mean(); a = np.array([(r['o'], r['v'], r['p']) for r in sel]); lo, hi = boot(sel, d); print('   %-64s gain %.4f (%+.4f to %+.4f)' % (label, d(a), lo, hi))
for sh, nm in ((s12, 'the first two ledgers together'), (s1, 'the first ledger alone'), (s2, 'the second ledger alone')): gain(L3, lambda r, sh=sh: min(r['o'] + sh, 0.99), 'a shift of %+.3f (the shortfall of %s)' % (sh, nm))
gain(NP, lambda r: min(r['o'] + s12, 0.99), 'the shift of %+.3f, without the peel study' % s12)
gain(L3, lambda r: 0.95 if r['mark'] == 'worked' else r['o'], 'a worked line at 0.95 (marks read from the sheets too: %d lines)' % sum(1 for r in L3 if r['mark'] == 'worked'))
gain(S3, lambda r: 0.95 if r['mark'] == 'worked' else r['o'], 'a worked line at 0.95 (only the marks the score files print: %d lines)' % sum(1 for r in S3 if r['mark'] == 'worked'))
gain(NP, lambda r: 0.95 if r['mark'] == 'worked' else r['o'], 'a worked line at 0.95, without the peel study (%d lines)' % sum(1 for r in NP if r['mark'] == 'worked'))
w = [r for r in L3 if r['mark'] == 'worked']; ws = [r for r in S3 if r['mark'] == 'worked']
print('   the worked lines: %d of %d held with the marks read from the sheets; %d of %d on the marks the score files print; they lie in %d studies, %d of them in the peel study; priced at 0.9 or more: %d; below 0.8: %d' % (sum(1 for r in w if r['v'] == 1), len(w), sum(1 for r in ws if r['v'] == 1), len(ws), len(set(r['study'] for r in w)), sum(1 for r in w if r['study'] == 'agent2-peel'), sum(1 for r in w if r['o'] >= 0.9), sum(1 for r in w if r['o'] < 0.8)))
print()
print('4. THE SECOND SCORINGS: lines whose second verdict differs from the first, in any way')
rows = list(csv.DictReader(open(O + 'lines3m.csv', encoding='utf-8'))); d = [(r['study'], r['sheet'], r['label'], r['outcome'], r['mended']) for r in rows if r['mended'] not in ('', None) and r['mended'] != r['outcome']]
print('   %d: %s' % (len(d), '; '.join('%s %s: %s to %s' % (a.replace('agent2-', ''), c, e, f) for a, b, c, e, f in d)))

print()
print('5. KINDS AND DOMAINS WITHOUT THE LARGEST STUDY (kinds where the two readers agree)')
A = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(O + 'kind-a/kinds.csv', encoding='utf-8'))}; B = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(O + 'kind-b/kinds.csv', encoding='utf-8'))}
for r in L3:
    k_ = (r['study'], r['sheet'], r['label']); a, b = A.get(k_), B.get(k_); r['kind'] = a['kind'] if a and b and a['kind'] == b['kind'] else ''; r['domain'] = a['domain'] if a and b and a['domain'] == b['domain'] else ''
def plain(name, sel): print('   %-52s %4d lines; I said %.3f; held %.3f' % (name, len(sel), np.mean([r['o'] for r in sel]), np.mean([r['v'] for r in sel])))
for k_ in ('exact', 'range', 'direction'): plain('kind: %s, without the largest study' % k_, [r for r in NP if r['kind'] == k_])
for d_ in ('mathematics', 'simulation', 'records'): plain('domain: %s, without the largest study' % d_, [r for r in NP if r['domain'] == d_])
plain('simulation lines of the largest study', [r for r in PE if r['domain'] == 'simulation']); plain('all simulation lines', [r for r in L3 if r['domain'] == 'simulation'])
print()
print('6. THE LESSON OF 2 DECEMBER WITHOUT THE STUDY IT WAS DRAWN FROM (records of the world, priced at 0.8 or more, without the rain study)')
NR = [r for r in L3 if r['study'] != 'agent2-rain-before-seven' and r['domain'] == 'records' and r['o'] >= 0.8]
plain('ranges', [r for r in NR if r['kind'] == 'range']); plain('directions', [r for r in NR if r['kind'] == 'direction'])
RN = [r for r in L3 if r['study'] == 'agent2-rain-before-seven' and r['o'] >= 0.8]; plain('the rain study\'s own lines at 0.8 or more', RN)
