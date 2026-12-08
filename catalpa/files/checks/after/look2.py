#!/usr/bin/env python3
# More looks made AFTER the sealed scoring, for the page's mends after its phone visitor's report (the visitor asked for ranges on the after-look
# rates, and why the first picture's lines are level from 1 December). Nothing here was sealed.
import sys, os, collections, random
sys.path.insert(0, os.path.expanduser('~/checks')); sys.argv = ['x', 'none']
import score as S
A, _ = S.replies('A'); B, _ = S.replies('B'); S.score(A, B, quiet=True, nrange=10)
R = S.REAL; byp = collections.defaultdict(list)
for f in R: byp[f['project']].append(f)
NEWR = [h for h in S.HDAY if S.HDAY[h] >= '2026-11-27']
def rates(rows):
    num = collections.Counter(); den = collections.Counter()
    for f in rows:
        both = f['A'] & f['B']
        for h in NEWR:
            k = 'before' if f['day'] < S.HDAY[h] else 'same' if f['day'] == S.HDAY[h] else 'after'
            den[k] += 1; num[k] += h in both
    return num, den
num, den = rates(R)
r = {k: 100 * num[k] / den[k] for k in den}
print('== 1. For each chance (the 60 rules written from 27 November on), with ranges: the 24 projects drawn again 2,000 times, seed 20261214 ==')
Rn = random.Random(20261214); P = sorted(byp); got = collections.defaultdict(list)
for _ in range(2000):
    rows = [x for p in (Rn.choice(P) for _ in P) for x in byp[p]]; n2, d2 = rates(rows)
    if min(d2[k] for k in ('before', 'same', 'after')) == 0 or n2['before'] == 0 or n2['after'] + n2['before'] == 0: continue
    q = {k: 100 * n2[k] / d2[k] for k in d2}
    for k in q: got[k].append(q[k])
    got['after/before'].append(q['after'] / q['before']); got['same/other'].append(q['same'] / (100 * (n2['before'] + n2['after']) / (d2['before'] + d2['after'])))
rg = lambda v: (sorted(v)[int(0.025 * len(v))], sorted(v)[int(0.975 * len(v)) - 1])
for k in ('before', 'same', 'after'): print(f'  findings made {k:6s} the rule\'s day: {num[k]} fits in {den[k]} chances: {r[k]:.2f} per 100 (range {rg(got[k])[0]:.2f} to {rg(got[k])[1]:.2f})')
other = 100 * (num['before'] + num['after']) / (den['before'] + den['after'])
print(f'  after over before: {r["after"] / r["before"]:.2f} (range {rg(got["after/before"])[0]:.2f} to {rg(got["after/before"])[1]:.2f}); the rule\'s own day over other days: {r["same"] / other:.1f} (range {rg(got["same/other"])[0]:.1f} to {rg(got["same/other"])[1]:.1f}); {len(got["same"])} of 2000 redraws used')
print('\n== 2. Why the first picture is level from 1 December ==')
days = sorted(set(f['day'] for f in R))
print('rules written before each day: ' + ', '.join(f'{d[5:]} {sum(1 for h in S.HDAY if S.HDAY[h] < d)}' for d in days))
old = [h for h in S.HDAY if S.HDAY[h] < '2026-12-01']; new = [h for h in S.HDAY if S.HDAY[h] >= '2026-12-01']
L = [f for f in R if f['day'] >= '2026-12-01']
print(f'findings from 1 December on: {len(L)}; rules written before 1 December: {len(old)}; from 1 December on: {len(new)}')
c = collections.Counter()
for f in L:
    for h in f['A'] & f['B']:
        if h in old: c['old rule'] += 1
        else: c['new rule, written before the finding\'s day' if S.HDAY[h] < f['day'] else 'new rule, written on the finding\'s day' if S.HDAY[h] == f['day'] else 'new rule, written after the finding\'s day'] += 1
print('pairs of finding and rule fitted by both raters, findings from 1 December on: ' + '; '.join(f'{k} {v}' for k, v in c.most_common()))
for d in [x for x in days if x >= '2026-12-01']:
    r_ = [f for f in R if f['day'] == d]
    print(f'  {d[5:]}: {len(r_):3d} findings; named before by both {S.share(r_, "before_both"):.2f}; of which by a rule written before 1 December {sum(1 for f in r_ if any(h in old for h in f["A"] & f["B"])) / len(r_):.2f}')
print('\n== 3. Over all eleven days ==')
print(f'all {len(R)} findings: named before by both {S.share(R, "before_both"):.3f}, by either {S.share(R, "before_either"):.3f}')
print('\n== 4. K2\'s redraws ==  in 1,469 of 2,000 redraws of the projects the first rule is one of 34, 41, 58; in the other 531 (0.27) another rule leads or ties')
print('\n== 5. The second picture\'s bars: findings that stand in two (a rule that joins two things stands in two groups) ==')
famf = collections.defaultdict(set)
for f in R:
    for x in f['A']:
        for y in f['B']:
            if S.kin(x, y) and S.HDAY[x] < f['day'] and S.HDAY[y] < f['day']:
                for fm in ((S.FAM[x] & S.FAM[y]) if x != y else S.FAM[x]): famf[fm].add(f['code'])
order = sorted(famf, key=lambda k: -len(famf[k])); top12 = order[:12]
print('the seventeen groups: ' + '; '.join(f'{k} {len(famf[k])}' for k in order))
allc = collections.Counter(c for k in top12 for c in famf[k])
print(f'the twelve drawn: bars add to {sum(len(famf[k]) for k in top12)} for {len(allc)} different findings; in two bars {sum(1 for v in allc.values() if v == 2)}; in three {sum(1 for v in allc.values() if v >= 3)}')
key = {f['code']: f for f in R}
def by_rule(fm):
    c = collections.Counter()
    for code in famf[fm]:
        f = key[code]
        for h in f['A'] & f['B']:
            if fm in S.FAM[h] and S.HDAY[h] < f['day']: c[h] += 1
    return dict(c.most_common())
for fm in ('print', 'hair', 'pooled', 'afterlook', 'like', 'reviewer'): print(f'  {fm}: {len(famf[fm])} findings; by the rule both raters named: {by_rule(fm)}')
print(f'  in both "print" and "hair": {len(famf["print"] & famf["hair"])}; in both "pooled" and "afterlook": {len(famf["pooled"] & famf["afterlook"])}; in both "like" and "reviewer": {len(famf["like"] & famf["reviewer"])}')
nb = [f for f in R if f['before_both']]; ing = set(c for k in famf for c in famf[k])
print(f'findings named before by both: {len(nb)}; of them in no group: {sum(1 for f in nb if f["code"] not in ing)}; in the five groups not drawn only: {len(set(c for k in order[12:] for c in famf[k]) - set(allc))}')
Lt = [f for f in R if f['day'] >= '2026-12-04']
print(f'\n== 6. The findings of 4 to 7 December outside the sampled group ==  {len(Lt)} findings; named before by both {sum(f["before_both"] for f in Lt)}; the rest {sum(not f["before_both"] for f in Lt)}, of which left with no rule by both raters {sum(1 for f in Lt if not f["A"] and not f["B"])} and others {sum(1 for f in Lt if not f["before_both"] and (f["A"] or f["B"]))}')
