import sys; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
print('E3(9) =', E3tab(9)[9], '; 36*126*84 =', math.comb(9, 2)*math.comb(9, 4)*math.comb(9, 3), '; 36*126*36*3 =', math.comb(9, 2)*math.comb(9, 4)*math.comb(9, 2)*3)
for name, k3 in (('(two, four, three)', 3), ('(two, four, two)', 2)):
    kinds = set()
    for D in itertools.combinations(range(9), 2):
        for Q in itertools.combinations(range(9), 4):
            for W in itertools.combinations(range(9), k3):
                v = [0]*8
                for e in range(9): v[(e in D) + 2*(e in Q) + 4*(e in W)] += 1
                kinds.add(tuple(v))
    print('kinds of triples of sets', name, 'up to renaming the nine elements:', len(kinds))
