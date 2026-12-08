#!/usr/bin/env python3
# Looks made AFTER the sealed scoring of "which second reader?". Nothing here was sealed.
#   1. the findings no reader has, and those all four have: by the checker's mark, by group, by weight, by plan
#   2. the draw for the checker's look: 30 pairs that both judges matched and 30 that neither did, by a seeded lot, in one shuffled list
import sys, os, csv, random, collections
sys.path.insert(0, os.path.expanduser('~/second')); sys.argv = ['x', 'none']
import score as S
J1, _ = S.judged(1); J2, _ = S.judged(2)
had = {}; rows = []
for p in S.PLANS:
    c = p['plan']
    for fd in S.FIND[c]:
        n = 0
        for rid in [r for r in S.ARM if S.PL[r] == c]:
            a, b = J1.get((c, fd['g'], rid), 0), J2.get((c, fd['g'], rid), 0); both = a > 0 and b > 0; n += both
            rows.append((c, fd['g'], rid, both, a > 0 or b > 0))
        had[(c, fd['g'])] = (n, fd)
print('== 1. Findings by how many of the four readers have them ==')
for k, name in ((0, 'no reader'), (4, 'all four readers')):
    F = [fd for (n, fd) in had.values() if n == k]
    print(f'had by {name}: {len(F)} findings; by the checker\'s mark: {dict(collections.Counter(f["needs"] + (":" + f["kind"] if f["kind"] else "") for f in F))}; by group: {dict(collections.Counter(f["group"] for f in F))}; by weight: {dict(collections.Counter(f["weight"] for f in F))}')
print('findings had by no reader, plan by plan: ' + ', '.join(f'{c} {sum(1 for (cc, g), (n, fd) in had.items() if cc == c and n == 0)}' for c in sorted(set(k[0] for k in had))))
print('by the checker\'s mark, the share had by no reader: ' + '; '.join(f'{m}: {sum(1 for n, fd in had.values() if fd["needs"] == m and n == 0)} of {sum(1 for n, fd in had.values() if fd["needs"] == m)}' for m in ('sheet', 'beyond')) + '; beyond by kind: ' + '; '.join(f'{k}: {sum(1 for n, fd in had.values() if fd["kind"] == k and n == 0)} of {sum(1 for n, fd in had.values() if fd["kind"] == k)}' for k in ('program', 'files', 'seen')))
print('\n== 2. The draw for the checker\'s look (seed 20261219) ==')
R = random.Random(20261219)
yes = sorted(r for r in rows if r[3]); no = sorted(r for r in rows if not r[4])
sy = R.sample(yes, 30); sn = R.sample(no, 30); allp = sy + sn; R.shuffle(allp)
with open(os.path.expanduser('~/second/after/pairs-for-checker.tsv'), 'w') as g:
    g.write('pair\tplan\tfinding\treader\n')
    for i, r in enumerate(allp): g.write(f'S{i + 1:02d}\t{r[0]}\t{r[1]}\t{r[2]}\n')
with open(os.path.expanduser('~/.cache/second-later/pairs-key.tsv'), 'w') as g:
    g.write('pair\tplan\tfinding\treader\tboth_judges\tarm\n')
    for i, r in enumerate(allp): g.write(f'S{i + 1:02d}\t{r[0]}\t{r[1]}\t{r[2]}\t{int(r[3])}\t{S.ARM[r[2]]}\n')
print(f'{len(yes)} pairs matched by both judges, {len(no)} by neither; 30 of each drawn, shuffled into after/pairs-for-checker.tsv (the key is kept outside this folder until the checker has judged)')
