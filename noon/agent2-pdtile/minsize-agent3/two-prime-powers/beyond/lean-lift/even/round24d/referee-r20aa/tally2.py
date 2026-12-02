# Referee r20aa: how many of my multisets of twenty-four elements have pairs that are not pairs of equal elements.
import sys
from cnt24 import three_split
tot = 0; uneq = 0; both = 0; distinct = []
for fn in sys.argv[1:]:
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, n, els = [x.strip() for x in line.split('|')]
        n = int(n); B = [int(x) % n for x in els.split()]
        j0, cls = three_split(B, n)
        if [len(c) for c in cls] != [20, 2, 2]:
            continue
        tot += 1
        a = cls[1][0] != cls[1][1]; b = cls[2][0] != cls[2][1]
        uneq += (a or b); both += (a and b)
        distinct.append(len(set(B)))
print('multisets with first split (20,2,2):', tot, '; with a pair of two different elements:', uneq, '; with both pairs of different elements:', both,
      '; with twenty-four different elements:', sum(1 for d in distinct if d == 24))
