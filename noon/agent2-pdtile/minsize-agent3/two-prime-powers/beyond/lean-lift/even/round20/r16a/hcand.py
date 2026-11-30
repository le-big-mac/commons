"""R16a: Hypothesis H on candidates.  Exact |N'| (lib18.bad_at) of multisets of twenty elements on Z_175 = Z_(25*7) that are NOT
one full group of five even sizes of at most 8 at a level of 5: the residues modulo 25 by a named structure with a class of ten
or twelve (and a second level inside it), or a full group with two elements outside; the residues modulo 7 by random placements
of ten units with sizes (4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (8,2,2,2,2,2,2).  ASSERTED: |N'| <= 2106 for each.  Printed: for each
structure the largest |N'| met.  usage: hcand.py SEED PLACEMENTS"""
import sys, random
import numpy as np
from collections import Counter
import lib18
seed, NPL = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); M = 20; AM = lib18.signs(M); SUM = AM.sum(axis=1, dtype=np.int64)
def r25(first, second): return [f + 5 * s for f, s in zip(first, second)]
# each structure: residues modulo 25 of the twenty elements, as ten units of two elements (index 2k, 2k+1)
S = {
 '(12,2,2,2,2), the twelve (4,2,2,2,2) at level 2': r25([0] * 12 + [1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 8),
 '(12,2,2,2,2), the twelve in one class at level 2': r25([0] * 12 + [1, 1, 2, 2, 3, 3, 4, 4], [0] * 20),
 '(12,2,2,2,2), the twelve two groups (1^5) and a pair at level 2': r25([0] * 12 + [1, 1, 2, 2, 3, 3, 4, 4], [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 0] + [0] * 8),
 '(12,2,2,2,2), the twelve (6,1,1,1,1) and a pair at level 2': r25([0] * 12 + [1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 0, 0] + [0] * 8),
 '(10,4,2,2,2), the ten (2,2,2,2,2) at level 2': r25([0] * 10 + [1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 10),
 '(10,4,2,2,2), the ten two groups (1^5) at level 2': r25([0] * 10 + [1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0, 1, 2, 3, 4, 0, 1, 2, 3, 4] + [0] * 10),
 '(10,4,2,2,2), the ten (6,1,1,1,1) at level 2': r25([0] * 10 + [1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 0, 0, 1, 2, 3, 4] + [0] * 10),
 '(10,4,2,2,2), the ten in one class at level 2': r25([0] * 10 + [1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 20),
 '((4,4,4,4,2); 2) at level 2': r25([0] * 18 + [1, 1], [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 0, 0]),
 '(8,8,2,1,1) at level 1': r25([0] * 8 + [1] * 8 + [2, 2, 3, 4], [0] * 20),
 '(10,6,2,1,1) at level 1': r25([0] * 10 + [1] * 6 + [2, 2, 3, 4], [0] * 20),
}
def crt(a, b): return (a * 126 + b * 50) % 175          # 126 = 1 mod 25, 0 mod 7; 50 = 0 mod 25, 1 mod 7
divs = [5, 7, 25, 35, 175]
best = Counter(); where = {}
for name, res in S.items():
    for t in range(NPL):
        sz = rng.choice([(2, 2, 2, 1, 1, 1, 1), (2, 2, 2, 1, 1, 1, 1), (3, 2, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1)]); lab = [c for c, s in enumerate(sz) for _ in range(s)]; rng.shuffle(lab)
        r7 = [lab[b // 2] for b in range(M)]
        if t % 5 == 4: r7[rng.randrange(M)] = rng.randrange(7)
        A = [crt(res[b], r7[b]) for b in range(M)]
        anyb = np.zeros(len(AM), dtype=bool)
        for d in divs: anyb |= lib18.bad_at(A, d, AM)
        npr = 2 * int((anyb & (SUM != 0)).sum())
        assert npr <= 2106, ('Hypothesis H', name, A, npr)
        if npr > best[name]: best[name] = npr; where[name] = A
for name in S: print('%-66s largest |N\'| met in %d placements modulo 7: %d' % (name + ':', NPL, best[name]))
print('all asserted: |N\'| <= 2106; the largest of all: %d' % max(best.values()))
