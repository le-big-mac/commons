"""List II B of result.md by kinds: the second triple (first split (7,1,1) of 3; (5,1,1,1,1), R = 0 of 5; a full group
of seven single elements of 7 and two elements F outside it), ONE configuration for each kind up to renaming the
elements (a kind = the numbers of elements in the 8 regions of A2, C, F) and each of the three positions of F;
realised on Z_735; every count from the definition (all 512 signings, all 12 divisors)."""
import time
from itertools import combinations
from lib import *

m = 9; t0 = time.time(); n = 735; divs = divisors(n)
pos = {'same subclass': (1, 1), 'same group, two subclasses': (1, 8), 'two groups': (1, 2)}
seen = set(); tab = {}; nconf = 0
for A2 in combinations(range(m), 2):
    for C in combinations(range(m), 4):
        for F in combinations(range(m), 2):
            vt = [0] * 8
            for e in range(m): vt[(e in A2) + 2 * (e in C) + 4 * (e in F)] += 1
            if tuple(vt) in seen: continue
            seen.add(tuple(vt))
            r3 = [0] * m; r3[A2[0]] = 1; r3[A2[1]] = 2
            r5 = [0] * m
            for j, e in enumerate(C): r5[e] = j + 1
            for name, (f1, f2) in pos.items():
                r49 = [0] * m; j = 0
                for e in range(m):
                    if e not in F: r49[e] = 7 * j; j += 1
                r49[F[0]] = f1; r49[F[1]] = f2
                B = [crt((r3[e], r5[e], r49[e]), (3, 5, 49))[0] for e in range(m)]
                assert first_split(B, 3, 1)[1] == (7, 1, 1) and full_structure(B, 5, 1) == ((5, 1, 1, 1, 1), 0)
                assert live_levels(B, 7, 2) == [2] and full_structure(B, 7, 2) == ((1, 1, 1, 1, 1, 1, 1), 2)
                bd = {d: bad_at(B, d) for d in divs}
                tot = int(union(bd.values(), m).sum()); assert tot == (94 if name == 'same subclass' else 90), (B, tot)
                key = (name, tot); tab[key] = tab.get(key, 0) + 1; nconf += 1
print('B by kinds: kinds of (A2, C, F):', len(seen), '; configurations gone through (kinds times three positions of F):', nconf)
for (name, tot), k in sorted(tab.items()): print('   position of F: %s; bad signings of 512: %d; configurations: %d' % (name, tot, k))
print('asserted: 94 when F is in one subclass, 90 otherwise; seconds: %.0f' % (time.time() - t0))
