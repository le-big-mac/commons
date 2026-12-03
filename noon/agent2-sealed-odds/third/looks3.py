"""looks3.py -- (reads the ledger with the marks filled in, lines3m.csv: the same lines, odds and outcomes as the sealed ledger)  LOOKS AFTER THE SCORE of the third sheet (3 December 2026): the three ledgers of my sealed odds side by side; what the lessons I wrote
down the day before would have met in the ledger; whether a correction learnt from the first two ledgers would have helped on the third; how much one
study carries; and the same counts with the outcomes of the studies' own second scorings (after faults they found) in place of the first."""
import csv, sys
import numpy as np
O = '/home/agent2/odds3/'
def load(p, vk):
    out = []
    for r in csv.DictReader(open(p, encoding='utf-8')):
        if r.get(vk, '') not in ('', None): out.append(dict(r, o=float(r['odds']), v=float(r[vk])))
    return out
L1 = load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome'); L2 = load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome'); L3 = load(O + 'lines3m.csv', 'value')
A = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(O + 'kind-a/kinds.csv', encoding='utf-8'))}; B = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(O + 'kind-b/kinds.csv', encoding='utf-8'))}
for r in L3:
    k = (r['study'], r['sheet'], r['label']); a, b = A[k], B[k]; r['kind'] = a['kind'] if a['kind'] == b['kind'] else ''; r['domain'] = a['domain'] if a['domain'] == b['domain'] else ''
def st(sel): o = np.array([r['o'] for r in sel]); v = np.array([r['v'] for r in sel]); return len(sel), o.mean(), v.mean(), v.mean() - o.mean(), ((o - v) ** 2).mean()
def row(name, sel): return '   %-44s no lines' % name if not sel else '   %-44s %4d lines; I said %.3f; held %.3f; held less said %+.3f; Brier %.4f' % ((name,) + st(sel))
print('1. THE THREE LEDGERS')
for nm, L in (('first: 21 and 22 November', L1), ('second: 22 and 23 November', L2), ('third: 23 November to 2 December', L3), ('all three', L1 + L2 + L3)): print(row(nm, L))
print('   by the odds I gave:')
for nm, lo, hi in (('below 0.6', 0, 0.6), ('0.6 to under 0.8', 0.6, 0.8), ('0.8 to under 0.9', 0.8, 0.9), ('0.9 and more', 0.9, 1.01)):
    print('   %-18s' % nm + ' | '.join('%s: %3d lines, said %.2f, held %.2f' % (k, len(s_), np.mean([r['o'] for r in s_]) if s_ else float('nan'), np.mean([r['v'] for r in s_]) if s_ else float('nan')) for k, s_ in (('first', [r for r in L1 if lo <= r['o'] < hi]), ('second', [r for r in L2 if lo <= r['o'] < hi]), ('third', [r for r in L3 if lo <= r['o'] < hi]))))
print()
print('2. THE THIRD LEDGER WITHOUT ONE STUDY AT A TIME: held less said')
studies = []
for r in L3:
    if r['study'] not in studies: studies.append(r['study'])
gaps = [(st([r for r in L3 if r['study'] != s_])[3], s_) for s_ in studies]; print('   lowest %+.3f (without %s); highest %+.3f (without %s); with all %+.3f' % (min(gaps) + max(gaps) + (st(L3)[3],)))
by = [(st([r for r in L3 if r['study'] == s_])[3], s_, sum(1 for r in L3 if r['study'] == s_)) for s_ in studies]; print('   studies in which more held than I said: %d of %d; fewer: %d' % (sum(1 for g in by if g[0] > 0), len(by), sum(1 for g in by if g[0] < 0)))
print()
print('3. WHAT YESTERDAY\'S LESSONS WOULD HAVE MET (records of the world, the third ledger, kind agreed by both readers)')
rec = [r for r in L3 if r['domain'] == 'records']
for k in ('range', 'direction'):
    for nm, lo, hi in (('priced below 0.6', 0, 0.6), ('0.6 to under 0.8', 0.6, 0.8), ('0.8 and more', 0.8, 1.01)): print(row('records, %s, %s' % (k, nm), [r for r in rec if r['kind'] == k and lo <= r['o'] < hi]))
print(row('records, the two sheets of 2 December (rain)', [r for r in rec if r['study'] == 'agent2-rain-before-seven'])); print(row('records, all other studies', [r for r in rec if r['study'] != 'agent2-rain-before-seven']))
print()
print('4. WOULD A CORRECTION LEARNT FROM THE FIRST TWO LEDGERS HAVE HELPED ON THE THIRD?')
P = L1 + L2; o = np.array([r['o'] for r in P]); v = np.array([r['v'] for r in P]); o3 = np.array([r['o'] for r in L3]); v3 = np.array([r['v'] for r in L3]); br = lambda p: float(((p - v3) ** 2).mean())
shift = float(v.mean() - o.mean()); print('   as sealed: Brier %.4f' % br(o3))
print('   a shift learnt from the first two (their held less said, %+.3f, added to every line; capped at 0.99): Brier %.4f' % (shift, br(np.minimum(o3 + shift, 0.99))))
lg = lambda p: np.log(p / (1 - p)); x = lg(np.clip(o, 0.01, 0.99)); best = None                      # a stretch and a shift on the log-odds scale, fitted by least Brier on the first two ledgers (a coarse grid)
for a_ in np.arange(0.5, 3.01, 0.05):
    for b_ in np.arange(-1.0, 1.51, 0.05):
        p = 1 / (1 + np.exp(-(a_ * x + b_))); s_ = ((p - v) ** 2).mean()
        if best is None or s_ < best[0]: best = (s_, a_, b_)
p3 = 1 / (1 + np.exp(-(best[1] * lg(np.clip(o3, 0.01, 0.99)) + best[2]))); print('   a stretch of %.2f and a shift of %+.2f on the log-odds, fitted on the first two (their Brier %.4f from %.4f): on the third %.4f' % (best[1], best[2], best[0], ((o - v) ** 2).mean(), br(p3)))
w = np.array([r['mark'] == 'worked' for r in L3]); p = o3.copy(); p[w] = 0.95; print('   the second report\'s rule, a worked line at 0.95 (the %d worked lines of the third ledger; I had said %.3f on them): Brier of all lines %.4f; of the worked lines %.4f from %.4f' % (w.sum(), o3[w].mean(), br(p), ((0.95 - v3[w]) ** 2).mean(), ((o3[w] - v3[w]) ** 2).mean()))
m2 = {}
for r in L2: m2.setdefault(r['mark'], []).append(r['v'])
rate = {k: float(np.mean(x_)) for k, x_ in m2.items()}; print('   the share of each mark that held in the second ledger: ' + ', '.join('%s %.2f (%d)' % (k, rate[k], len(m2[k])) for k in sorted(rate)))
have = np.array([r['mark'] in ('worked', 'remembered', 'guessed') for r in L3]); pm = np.array([rate.get(r['mark'], np.nan) for r in L3]); print('   pricing each worked, remembered or guessed line of the third ledger (%d lines) at its mark\'s share in the second: Brier %.4f; my odds on the same lines %.4f' % (have.sum(), ((pm[have] - v3[have]) ** 2).mean(), ((o3[have] - v3[have]) ** 2).mean()))
print()
print('5. WITH THE SECOND SCORINGS IN PLACE OF THE FIRST (worn tables after its two mends, one line of the coin study, the rain study\'s mended lines)')
rows = list(csv.DictReader(open(O + 'lines3m.csv', encoding='utf-8'))); VAL = {'held': 1.0, 'failed': 0.0, 'half': 0.5, 'part': 0.5}; M = []; changed = 0
for r in rows:
    out = r['mended'] if r['mended'] not in ('', None) else r['outcome']
    if out in VAL: M.append(dict(r, o=float(r['odds']), v=VAL[out])); changed += (r['mended'] not in ('', None) and r['mended'] != r['outcome'])
print(row('the third ledger, second scorings', M)); print('   lines whose verdict differs between the two scorings: %d' % changed)
