#!/usr/bin/env python3
# Looks made AFTER the sealed scoring and after the checker's second report (check-self-2.md), to reproduce its figures before I repeat them.
# Nothing here was sealed. Reads the sealed tables and replies through score.py's own functions, and the checker's judgments (its file, its verdicts).
import sys, os, csv, collections
sys.path.insert(0, os.path.expanduser('~/checks')); sys.argv = ['x', 'none']
import score as S
A, _ = S.replies('A'); B, _ = S.replies('B'); S.score(A, B, quiet=True, nrange=10)
R = S.REAL; L = [f for f in R if f['day'] >= '2026-12-04']
print('== 1. K1 and the edge ==')
print('the sealed output\'s ranges for K1: 0.412 to 0.523 over the projects, 0.413 to 0.567 over the reports; neither reaches 0.40, so by the sheet\'s words K1 is NOT at the edge.')
print('the sealed program said "at the edge" whenever any end of a range lay outside 0.12 to 0.40, which for a line that fails high is always so.')
print('\n== 2. What the half is made of ==')
both = [f for f in L if f['any_both']]
early = [f for f in both if f['before_both']]
same = [f for f in both if not f['before_both'] and any(S.HDAY[h] == f['day'] for h in f['A'] & f['B'])]
later = [f for f in both if not f['before_both'] and f not in same]
print(f'late findings {len(L)}; a rule in common, whenever written: {len(both)} ({len(both) / len(L):.3f}); of an earlier day {len(early)}; only of the same day {len(same)}; only of a later day {len(later)}')
print('a rule in common, whenever written, by day: ' + ', '.join(f'{d[5:]} {S.share([f for f in R if f["day"] == d], "any_both"):.2f}' for d in sorted(set(f['day'] for f in R))))
print('rules written before each day: ' + ', '.join(f'{d[5:]} {sum(1 for h in S.HDAY if S.HDAY[h] < d)}' for d in sorted(set(f['day'] for f in R))))
print('\n== 3. The raters ==')
bn = [f for f in R if f['A'] and f['B']]
fa = lambda f, D: D[f['code']][0]
print(f'both name a rule: {len(bn)}; a rule in common {sum(f["any_both"] for f in bn)} ({sum(f["any_both"] for f in bn) / len(bn):.3f}); the first-named the same {sum(fa(f, A) == fa(f, B) for f in bn)} ({sum(fa(f, A) == fa(f, B) for f in bn) / len(bn):.3f}); the whole answer the same {sum(A[f["code"]] == B[f["code"]] for f in bn)}')
print(f'agree on whether to name a rule: {sum(bool(f["A"]) == bool(f["B"]) for f in R)} of {len(R)} ({sum(bool(f["A"]) == bool(f["B"]) for f in R) / len(R):.3f})')
print('\n== 4. Per chance: a rule fitted (by both) to findings made before it was written, on its day, and after (rules written from 27 November on) ==')
days = sorted(set(f['day'] for f in R)); nday = collections.Counter(f['day'] for f in R)
num = collections.Counter(); den = collections.Counter()
for h in S.HDAY:
    if S.HDAY[h] < '2026-11-27': continue
    for f in R:
        k = 'before' if f['day'] < S.HDAY[h] else 'same' if f['day'] == S.HDAY[h] else 'after'
        den[k] += 1; num[k] += h in f['A'] and h in f['B']
print(f'rules written from 27 November on: {sum(1 for h in S.HDAY if S.HDAY[h] >= "2026-11-27")}')
for k in ('before', 'same', 'after'): print(f'  findings made {k:6s} the rule\'s day: {num[k]:4d} fits in {den[k]:6d} chances: {100 * num[k] / den[k]:.2f} per 100')
print(f'  after over before: {(num["after"] / den["after"]) / (num["before"] / den["before"]):.2f}; the same day over the rest: {(num["same"] / den["same"]) / ((num["before"] + num["after"]) / (den["before"] + den["after"])):.1f}')
print('\n== 5. The checker\'s judgments of the sample (its file ~/night/check/s153/judge153.tsv; its verdicts, counted by me) ==')
J = list(csv.DictReader(open(os.path.expanduser('~/night/check/s153/judge153.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
print('columns:', list(J[0].keys()))
key = {f['code']: f for f in R}
for st in sorted(set(j.get('set', '') for j in J)):
    rows = [j for j in J if j.get('set', '') == st]
    vcol = next(c for c in J[0] if c.lower().startswith('verdict') or c.lower() == 'judgment' or c.lower() == 'judgement')
    print(f'set "{st}": {len(rows)} rows; verdicts: {dict(collections.Counter(j[vcol] for j in rows))}')
    if st.startswith('named'):
        for k in ('design', 'scoring', 'page'):
            rr = [j for j in rows if key[j['code']]['kind'] == k]; print(f'   {k:8s} {len(rr):2d}: {dict(collections.Counter(j[vcol] for j in rr))}')
        fam = lambda j: 'nothing' if any(h in (34, 41, 58, 94, 95) for h in key[j['code']]['A'] & key[j['code']]['B'] if S.HDAY[h] < key[j['code']]['day']) else 'other'
        for fm in ('nothing', 'other'):
            rr = [j for j in rows if fam(j) == fm]; print(f'   rule of the family "nothing" among those named before: {fm:8s} {len(rr):2d}: {dict(collections.Counter(j[vcol] for j in rr))}')
print('\n== 6. The checker\'s verdicts on the 40, by the rule both raters named (a finding with two such rules stands under each) ==')
byrule = collections.defaultdict(collections.Counter)
for j in J:
    if j['set'] != 'named': continue
    f = key[j['code']]
    for h in sorted(f['A'] & f['B']):
        if S.HDAY[h] < f['day']: byrule[h][j['verdict']] += 1
for h in sorted(byrule, key=lambda h: -sum(byrule[h].values())): print(f'  rule {h:2d}: {sum(byrule[h].values())} sampled; counted {byrule[h]["count"]}; {dict(byrule[h])}')
import math
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); w = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - w) / d, (c + w) / d
lo, hi = wilson(20, 40); k1 = len(early) / len(L)
print(f'\n== 7. The quarter == 20 of 40: {20 / 40:.2f} (Wilson {lo:.2f} to {hi:.2f}); times K1\'s {k1:.3f}: {k1 * 0.5:.3f} ({k1 * lo:.3f} to {k1 * hi:.3f}, by the sample\'s range alone)')
