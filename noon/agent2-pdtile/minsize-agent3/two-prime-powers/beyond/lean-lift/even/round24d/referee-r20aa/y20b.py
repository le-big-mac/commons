# Referee r20aa: Lemma Y20 on section 36's record of twenty as a class (the multiset stands in Z20's builds.py), and
# on variants of it (one pair made unequal modulo 5 or 7; the second pair moved).
import random
from y20lib import *
rec = [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]
print(analyse('record20 (Z20, builds.py)', 2835, rec), flush=True)
rng = random.Random(9)
for t in range(24):
    C = list(rec)
    k = rng.randrange(20)
    # move one element by a multiple of 3^4 (its residues modulo 5 and 7 change, its place in the 3-tree does not)
    C[k] = (C[k] + 81 * rng.randrange(1, 35)) % 2835
    r = analyse('record20 with one element moved by a multiple of 81 (%d)' % t, 2835, C)
    if r:
        print(r, flush=True)
print('RESULT: %d classes of twenty analysed, %d failures; largest |Y| %d, largest |N\'|+|Exc| %d, largest |Z| %d; with a value of theta taken twice: %d; |Y| above 544: %d' % (
    len(ROWS), len(FAILS), max(r['Y'] for r in ROWS), max(max(r['NpA'] + r['excA'], r['NpAp'] + r['excAp']) for r in ROWS),
    max(r['Z'] for r in ROWS), sum(1 for r in ROWS if r['twoA'] or r['twoAp']), sum(1 for r in ROWS if not r['Y<=544'])))
