"""R20a: the totals of three multisets of frame24.py's families counted again by twenty-four/exactmulti.py
(another program: residues with multiplicities, the forms of exactn.py, met in the middle with a hash and an exact compare).
usage: cross.py"""
import sys, ast
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
want = ['A1 record rebuilt', 'A3 FORM(1) (4,4,4,2,2,2,2), pairs at 0, 1 modulo 7', 'B beta, deal 0', 'A5 FORM(1) (4,4,4,2,2,2,2), P at (0, 1), P\' at (0, 1) modulo 7']
mine = {}
for fn in ('fam-a.txt.out', 'fam-b.txt.out'):
    for line in open(fn):
        r = ast.literal_eval(line); mine[r['label']] = r['total_out']
k = 0
for fn in ('fam-a.txt', 'fam-b.txt'):
    for line in open(fn):
        label, n, bs = [x.strip() for x in line.split('|')]
        if label in want:
            B = [int(x) for x in bs.split()]
            items = sorted((b, B.count(b)) for b in set(B))
            total, first = exactmulti.count_multi(items, int(n))
            assert total == 2704156 + mine[label], (label, total, mine[label])
            print('%s: exactmulti.py %d bad signings = 2704156 + %d, as frame24.py has it' % (label, total, mine[label]), flush=True)
            k += 1
assert k == len(want)
print('RESULT: %d totals agree between frame24.py (my forms) and exactmulti.py' % k)
