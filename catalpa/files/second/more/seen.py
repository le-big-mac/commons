#!/usr/bin/env python3
# Two things I had seen of the first round that bear on this sheet, made again from my own tables before the seal (8 Dec 2026):
#   1. how much the first round's readers differ from one another in strength
#   2. what the checker's look at sixty pairs, and the two judges, say of the nineteen findings that none of the first four has
import sys, os, csv, statistics
sys.path.insert(0, os.path.expanduser('~/second')); sys.argv = ['x', 'none']
import score as S
B = os.path.expanduser('~/second/'); J1, _ = S.judged(1); J2, _ = S.judged(2)
both = lambda c, g, r: J1.get((c, g, r), 0) > 0 and J2.get((c, g, r), 0) > 0
print('== 1. The readers\' own strength ==')
dev = []; z = []
for p in S.PLANS:
    c = p['plan']; rs = [r for r in S.ARM if S.PL[r] == c]; pf = {fd['g']: sum(both(c, fd['g'], r) for r in rs) / 4 for fd in S.FIND[c]}
    exp = sum(pf.values()); var = sum(q * (1 - q) for q in pf.values()) * 3 / 4          # the variance of a reader's count about its plan's mean, if the four were alike
    for r in rs:
        cnt = sum(both(c, fd['g'], r) for fd in S.FIND[c]); dev.append(cnt - exp)
        if var > 0: z.append((cnt - exp) ** 2 / var)
print(f'52 readers: a reader\'s count of findings less its plan\'s mean: spread {statistics.pstdev(dev):.2f} findings, from {min(dev):+.2f} to {max(dev):+.2f}; its square over what four alike readers would give: mean {sum(z) / len(z):.2f} ({len(z)} readers in plans with any spread; 1.0 = alike)')
print('\n== 2. The nineteen ==')
nin = [(p['plan'], fd['g']) for p in S.PLANS for fd in S.FIND[p['plan']] if not any(both(p['plan'], fd['g'], r) for r in S.ARM if S.PL[r] == p['plan'])]; assert len(nin) == 19
six = list(csv.DictReader(open(B + 'after/checker-sixty.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)); key = {r['pair']: r for r in csv.DictReader(open(B + 'after/pairs-key.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
on = [r for r in six if (r['plan'], r['finding']) in nin]; acc = [r for r in on if int(r['item']) > 0]
print(f'the checker\'s sixty pairs: {len(on)} are pairs of a reader and one of the nineteen (all unmatched by both judges: {all(key[r["pair"]]["both_judges"] == "0" for r in on)}); the checker gives the reader an item in {len(acc)} of them, on {len(set((r["plan"], r["finding"]) for r in acc))} of the nineteen: ' + ', '.join(sorted(set(r['plan'] + ' ' + r['finding'] for r in acc))) + '; how sure: ' + ', '.join(sorted(set(r['how_sure'] for r in acc))))
for c, g in nin:
    one = [r for r in S.ARM if S.PL[r] == c and (J1.get((c, g, r), 0) > 0) != (J2.get((c, g, r), 0) > 0)]
    if one: print(f'   {c} {g}: one judge alone matches it for {len(one)} of its four readers')
print(f'pairs of the first round on which the two judges differ: {sum(1 for k in J1 if not k[2].startswith("foreign") and (J1[k] > 0) != (J2[k] > 0))}')
