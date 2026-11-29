"""List II of result.md, gone through from the definition (all 512 signings, every divisor of the modulus).
A: every critical configuration: nine labelled elements, a set A2 of two (the single elements modulo 3), a set C of
   four (the single elements modulo 5), a set W of three (the heavy class modulo 7); realised on Z_105.
B: the second triple: A2, C as before, a set F of two elements outside the full group of 7, in three positions
   (same subclass; same group, different subclasses; different groups); realised on Z_735 = Z_(3*5*49)."""
import sys, time
from itertools import combinations
from lib import *

which = sys.argv[1]; t0 = time.time(); m = 9
tab = {}; nconf = 0; venn = {}
def residues3(A2):
    r = [0] * m; r[A2[0]] = 1; r[A2[1]] = 2; return r
def residues5(C):
    r = [0] * m
    for j, e in enumerate(C): r[e] = j + 1
    return r
if which == 'A':
    n = 105; divs = divisors(n)
    for A2 in combinations(range(m), 2):
        r3 = residues3(A2)
        for C in combinations(range(m), 4):
            r5 = residues5(C)
            for W in combinations(range(m), 3):
                r7 = [0] * m; j = 0
                for e in range(m):
                    if e not in W: j += 1; r7[e] = j
                B = [crt((r3[e], r5[e], r7[e]), (3, 5, 7))[0] for e in range(m)]
                assert first_split(B, 3, 1)[1] == (7, 1, 1) and full_structure(B, 5, 1) == ((5, 1, 1, 1, 1), 0) and full_structure(B, 7, 1) == ((3, 1, 1, 1, 1, 1, 1), 0)
                bd = {d: bad_at(B, d) for d in divs}
                tot = int(union(bd.values(), m).sum()); per = tuple(int(bd[d].sum()) for d in divs)
                assert tot == 96, (B, tot)
                key = (tot, per); tab[key] = tab.get(key, 0) + 1; nconf += 1
                vt = [0] * 8
                for e in range(m): vt[(e in A2) + 2 * (e in C) + 4 * (e in W)] += 1
                venn[tuple(vt)] = venn.get(tuple(vt), 0) + 1
    print('A: critical configurations on Z_105 gone through (labelled triples A2, C, W):', nconf)
    print('   kinds up to renaming the elements (numbers of elements in the 8 regions of A2, C, W):', len(venn))
    print('   divisors of 105 in order:', divs)
    for (tot, per), k in sorted(tab.items()): print('   bad signings of 512: %d; bad at each divisor: %s; configurations: %d' % (tot, per, k))
    print('   every one has exactly 96 bad signings: checked by assertion')
else:
    n = 735; divs = divisors(n); pos = {'same subclass': (1, 1), 'same group, two subclasses': (1, 8), 'two groups': (1, 2)}
    for A2 in combinations(range(m), 2):
        r3 = residues3(A2)
        for C in combinations(range(m), 4):
            r5 = residues5(C)
            for F in combinations(range(m), 2):
                for name, (f1, f2) in pos.items():
                    r49 = [0] * m; j = 0
                    for e in range(m):
                        if e not in F: r49[e] = 7 * j; j += 1
                    r49[F[0]] = f1; r49[F[1]] = f2
                    B = [crt((r3[e], r5[e], r49[e]), (3, 5, 49))[0] for e in range(m)]
                    assert first_split(B, 3, 1)[1] == (7, 1, 1) and full_structure(B, 5, 1) == ((5, 1, 1, 1, 1), 0)
                    assert live_levels(B, 7, 2) == [2] and full_structure(B, 7, 2) == ((1, 1, 1, 1, 1, 1, 1), 2)
                    bd = {d: bad_at(B, d) for d in divs}
                    tot = int(union(bd.values(), m).sum()); assert tot <= 94, (B, tot)
                    key = (name, tot); tab[key] = tab.get(key, 0) + 1; nconf += 1
    print('B: configurations of the second triple on Z_735 gone through (labelled A2, C, F, three positions of F):', nconf)
    for (name, tot), k in sorted(tab.items()): print('   position of F: %s; bad signings of 512: %d; configurations: %d' % (name, tot, k))
    print('   every one has at most 94 bad signings: checked by assertion')
print('seconds: %.0f' % (time.time() - t0))
