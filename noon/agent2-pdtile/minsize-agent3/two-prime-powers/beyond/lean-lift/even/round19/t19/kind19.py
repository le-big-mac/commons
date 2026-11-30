"""Role T19.  The top of "the kind" (single elements at level 1 at every prime of 3*5*7*11*13*17*19), gone through
by types and counted exactly (lib19): S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, the seven others 12..18;
A_11 = ten elements outside S_3 and S_5 (j of them in S_7, j = 3..6: all types); A_13 = the thirteen elements outside
S_3 and S_5 less one element z (z in or outside A_11, in S_7 or among the seven others: all types that exist);
T_17 = three elements, one triple for each multiset of three of the kinds (S_3, S_5, S_7, others) that exists.
Asserted for every system: the count is 65526 - 2 [z is not in A_11], as Theorem 2 says (z not in A_11 means that z is
in T_11, the class of nine of 11).  usage: kind19.py SECONDS"""
import sys, time
from itertools import combinations_with_replacement
import lib19
from named19 import system
t0 = time.time(); SECS = float(sys.argv[1])
S3, S5, S7, K = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16, 17, 18]
P7 = [3, 5, 7, 11, 13, 17, 19]; cells = {'S_3': S3, 'S_5': S5, 'S_7': S7, 'others': K}
triples = []
for names in combinations_with_replacement(sorted(cells), 3):
    T = []; ok = True
    for nm in names:
        free = [x for x in cells[nm] if x not in T]
        if not free: ok = False; break
        T.append(free[-1])
    if ok: triples.append((names, T))
n_sys = 0; n_max = 0; n_less = 0; done = True
for j in range(3, 7):
    A11 = S7[:j] + K[:10 - j]
    zs = {}
    for z in S7 + K:
        key = ('in A_11' if z in A11 else 'not in A_11', 'in S_7' if z in S7 else 'among the others')
        zs.setdefault(key, z)
    for key, z in sorted(zs.items()):
        A13 = [x for x in S7 + K if x != z]
        for names, T in triples:
            if time.time() - t0 > SECS: done = False; break
            sing = {3: S3, 5: S5, 7: S7, 11: A11, 13: A13, 17: [x for x in range(19) if x not in T], 19: list(range(1, 19))}
            B, n = system(sing, P7); c = lib19.count(B, n)
            want = 65526 - 2 * (z not in A11)
            assert c == want, (j, key, names, c, want)
            n_sys += 1; n_max += c == 65526; n_less += c == 65524
print('systems counted: %d (%s); with 65526: %d; with 65524: %d; in every one the count is 65526 - 2 [z is not in A_11]; triples T_17 by kinds: %d; seconds %d' % (n_sys, 'all types' if done else 'stopped by the clock', n_max, n_less, len(triples), time.time() - t0))
