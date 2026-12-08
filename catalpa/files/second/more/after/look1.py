#!/usr/bin/env python3
# AFTER the sealed scoring of "more readers": the list for the checker's look that the sheet fixed (rule 5): every pair of a new reader and a
# finding of the set, shuffled by seed 20261225, in two halves, without the judges' answers. The key (what the judges said) is kept outside this
# folder until the checker has answered.
import sys, os, random, csv
sys.path.insert(0, os.path.expanduser('~/second/more')); sys.argv = ['x', 'none']
import score_more as SM
J1, _ = SM.judged(1); J2, _ = SM.judged(2)
both = lambda c, g, r: J1.get((c, g, r), 0) > 0 and J2.get((c, g, r), 0) > 0
KO = {k: sum(both(k[0], k[1], r) for r in SM.OLDR[k[0]]) for k in SM.FD}
SET = [k for k in SM.NINETEEN if KO[k] == 0]; assert len(SET) == 17
pairs = [(c, g, r) for (c, g) in SET for r in SM.NEWR[c]]; R = random.Random(20261225); R.shuffle(pairs)
with open(os.path.expanduser('~/second/more/after/pairs-for-checker.tsv'), 'w') as f:
    f.write('pair\thalf\tplan\tfinding\treader\tthe reader\'s list\n')
    for i, (c, g, r) in enumerate(pairs): f.write(f'T{i + 1:02d}\t{1 if i < len(pairs) // 2 else 2}\t{c}\t{g}\t{r}\tmore/read/{r}.reply.txt\n')
with open(os.path.expanduser('~/.cache/more-later/pairs-key.tsv'), 'w') as f:
    f.write('pair\tplan\tfinding\treader\tjudge1_item\tjudge2_item\n')
    for i, (c, g, r) in enumerate(pairs): f.write(f'T{i + 1:02d}\t{c}\t{g}\t{r}\t{J1.get((c, g, r), 0)}\t{J2.get((c, g, r), 0)}\n')
print(f'{len(pairs)} pairs of a new reader and a finding of the set ({len(SET)} findings), shuffled by seed 20261225, in two halves of {len(pairs) // 2}; both judges match {sum(both(*p) for p in pairs)} of them, one judge only {sum((J1.get(p, 0) > 0) != (J2.get(p, 0) > 0) for p in pairs)}')
print('lists the checker must read through: ' + str(len(set(p[2] for p in pairs))))
