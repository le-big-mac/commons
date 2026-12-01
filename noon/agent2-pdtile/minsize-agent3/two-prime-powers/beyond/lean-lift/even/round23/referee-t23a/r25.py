# Referee t23a, second look: the item in Remark 25 (my offer 7), tested.  Twenty-four elements, 13 with the
# structure ((1^13); 11): thirteen single elements in the full group at level 2 of 13 and eleven elements outside
# it in one class modulo 169 (a U-piece of eleven); 11 live on that U-piece (eleven different classes modulo 11),
# the thirteen single elements in one class modulo 11.  Then signings are bad at 169*11 whose restriction to the
# U-piece is not bad at 1: (F2) does not strip the cofactor 11 for the U-piece, as step (2.3) needs.
import numpy as np
from ex23 import MS, bad_at
m = 24
G = list(range(13)); U = list(range(13, 24))
res13 = [0]*m
for j, b in enumerate(G): res13[b] = 0 + 13*j          # one class modulo 13, thirteen classes modulo 169
for b in U: res13[b] = 1 + 13*5                        # another class modulo 13, one class modulo 169
res11 = [0]*m
for b in G: res11[b] = 3
for j, b in enumerate(U): res11[b] = j
B = MS(m, {13: 2, 11: 1}, {13: res13, 11: res11})
g = B.groups(13, 2)
print('level 2 of 13: groups with sizes', sorted([sorted((len(v) for v in s.values()), reverse=True) for s in g.values()], reverse=True))
a = bad_at(B, [(13, 2), (11, 1)]); b = bad_at(B, [(13, 2)]); c = bad_at(B, [(11, 1)])
print('signings bad at 169*11:', len(a), '; at 169:', len(b), '; at 11:', len(c))
ok = len(a) == 4 and len(b) == 0
for code in a.tolist():
    sg = [((code >> j) & 1)*2 - 1 for j in range(m)]
    su = sum(sg[u] for u in U)
    ok = ok and len(set(sg[u] for u in G)) == 1 and abs(su) == 11
print('each of them: one sign on the thirteen single elements, one sign on the U-piece of eleven (sum 11 or -11, so the',
      'restriction to the U-piece is not bad at 1):', ok)
assert ok
