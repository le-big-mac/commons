"""Referee (part b): my numbers for all structures against the author's function lib13.lam and its term3 (read, not changed)."""
import sys
sys.path.append('/home/agent3/lean/lift-check/even/twelve/t13')
import lib13
from rlib import *
n = 0; diff = []
for q in (5, 7, 11, 13):
    for R in range(0, 13 - q + 1):
        for s in parts(13 - R, q):
            n += 1
            if lib13.lam(s, R) * 8192 != lamF(s, R): diff.append((q, s, R, str(lib13.lam(s, R) * 8192), str(lamF(s, R))))
print('structures compared with lib13.lam:', n, ' different:', diff)
n = 0; diff = []
for k in (1, 2, 3):
    for s in parts(13, k):
        n += 1
        if lib13.term3(s) != term(s): diff.append(s)
print('3-splits compared with lib13.term3:', n, ' different:', diff)
print('E3(1..12) of lib13 equal to mine (recomputed from the recursion):', all(lib13.E3[m] == E3[m] for m in range(1, 13)))
print('BB of lib13 equal to mine:', all(lib13.BB[m] == BB[m] for m in range(1, 13)))
