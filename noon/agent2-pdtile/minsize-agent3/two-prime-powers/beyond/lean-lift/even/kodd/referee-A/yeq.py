# Referee A: the equality case of Lemma Y on Z_(3q): row 0 with the columns 1, 2 empty; rows 1, 2 with the other columns empty; q + 1 single elements.
from wlib import *
def c2(s, p, t, q):
    for x in range(p * q):
        if x % p == s and x % q == t: return x
for q in (5, 7, 11, 13):
    L = 3 * q
    D = [c2(0, 3, t, q) for t in range(3, q)] + [c2(s, 3, t, q) for s in (1, 2) for t in (1, 2)]
    a = analyse(L, D)
    print(f"Z_{L}: D = {sorted(D)} ({len(D)} elements): share = {Fr(a['new_other'][L], 2**len(D))}, bound 2^-(q) = {Fr(1, 2**q)}")
