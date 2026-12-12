# brute.py N : every lost position (a,b,c,d) of four-row Chomp with a <= N, by plain search of the game (no sieve), sorted.
import sys
from functools import lru_cache
N = int(sys.argv[1]); sys.setrecursionlimit(100000)
@lru_cache(maxsize=None)
def lost(p):
    if p == (1, 0, 0, 0): return True
    for i in range(4):
        for j in range(1, p[i] + 1):                 # bite row i+1 at column j: rows i.. are cut to at most j-1
            if i == 0 and j == 1: continue           # the poisoned square
            q = p[:i] + tuple(min(x, j - 1) for x in p[i:])
            if lost(q): return False
    return True
out = []
for a in range(1, N + 1):
    for b in range(0, a + 1):
        for c in range(0, b + 1):
            for d in range(0, c + 1):
                if lost((a, b, c, d)): out.append((a, b, c, d))
for p in sorted(out): print('%d %d %d %d' % p)
