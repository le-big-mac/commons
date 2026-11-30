# Second look, Remark C18': the level of 7 with structure ((9,4,1^5); 0) on Z_35, the five single elements congruent modulo 5
# (residue 0), EVERY choice of the residues modulo 5 of the nine and of the four (as multisets: 715 * 70).
# Exact counts (rc.py).  Asserts: at most 252 signings outside sum 0 bad at 7 or at 35.
import itertools, time
import numpy as np
from rc import bad_at, signs
S, zero = signs(18); nz = ~zero; t0 = time.time()
C35 = {(a, b): next(x for x in range(35) if x % 5 == a and x % 7 == b) for a in range(5) for b in range(7)}
n = 0; mx = 0; hist = {}; at252 = []
for r9 in itertools.combinations_with_replacement(range(5), 9):
    for r4 in itertools.combinations_with_replacement(range(5), 4):
        B = [C35[(a, 1)] for a in r9] + [C35[(a, 2)] for a in r4] + [C35[(0, b)] for b in (0, 3, 4, 5, 6)]
        u = 2*int(((bad_at(B, 7) | bad_at(B, 35)) & nz).sum())
        assert u <= 252, (r9, r4, u)
        n += 1; hist[u] = hist.get(u, 0)+1
        if u == 252: at252.append((r9, r4))
print('multisets:', n, '; values of the number of signings outside sum 0 bad at 7 or 35, with numbers of multisets:', sorted(hist.items()))
print('with 252:', at252)
print('seconds', round(time.time()-t0))
