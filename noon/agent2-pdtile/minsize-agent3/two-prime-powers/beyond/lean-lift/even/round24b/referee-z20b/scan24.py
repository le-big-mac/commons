# scan24.py -- referee z20b.  Point F (the lead of the text's Remark 10): B = 3*C + {p, p, q, q} on Z_42525, C the class of
# twenty of Fact 8 (a) (|Z(C)| = 31850), p = 1 and q = 2 modulo 3, p and q in the class modulo 5 that 3*C misses;
# for every choice of the residues of p, q modulo 25 and modulo 7 in the range given: the exact number of bad signings of B
# (all 2^24 signings, every divisor), |W|, X_W, |N'(B)|.  The modulus has no 11 (the record of twenty-four has one).
# usage: scan24.py same|diff      (same: q = p modulo 25, all 49 pairs of residues modulo 7; diff: q != p modulo 25, q = p modulo 7)
import sys, time
import numpy as np
sys.path.insert(0, 'counts')
from zc20 import bad_at, divisors, popcount

C = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
n = 3 * 14175
C3 = [3 * c for c in C]
miss = [r for r in range(5) if all(c % 5 != r for c in C3)][0]
def crt(r243, r25, r7):
    for x in range(n):
        if x % 243 == r243 and x % 25 == r25 and x % 7 == r7: return x
m = 24
idx = np.arange(1 << m, dtype=np.int32)
F0 = (2 * popcount(idx.astype(np.int64)) - m) == 0
DIV = divisors(n)
def count(p, q):
    B = C3 + [p, p, q, q]
    Np = np.zeros(1 << m, dtype=bool); III = np.zeros(1 << m, dtype=bool); Bad = np.zeros(1 << m, dtype=bool)
    for d in DIV:
        b = bad_at(B, d, 12)
        Bad |= b
        if d % 3 != 0:
            if d > 1: Np |= b
        elif d % 9 == 0: III |= b
    Np &= ~F0
    W = III & ~F0 & ~Np
    xw = int(np.unique(idx[W] & ((1 << 20) - 1)).size)
    return int(Bad.sum()), int(W.sum()), xw, int(Np.sum())
mode = sys.argv[1]; t0 = time.time(); rows = []
for a in range(5):
    for b in range(5):
        if (mode == 'same') != (a == b): continue
        for p7 in range(7):
            for q7 in range(7):
                if mode == 'diff' and p7 != q7: continue
                p = crt(1, miss + 5 * a, p7); q = crt(2, miss + 5 * b, q7)
                bad, w, xw, npb = count(p, q)
                rows.append((bad, w, xw, npb, bad - F0.sum() - w - npb, p, q, a, b, p7, q7))
rows.sort(reverse=True)
print(f"mode {mode}: {len(rows)} multisets in {time.time() - t0:.0f} s; record of twenty-four in the brief: 3206110 (on a modulus with 11)")
print("bad | |W| | X_W | |N'(B)| | the rest outside F_0 (II outside N' and III) | p | q | class of p, of q modulo 25 (index) | p, q modulo 7")
for r in rows[:12]: print(*r, sep=' | ')
from collections import Counter
print("all values of (bad, |W|, |N'|) with their numbers of multisets:", sorted(Counter((r[0], r[1], r[3]) for r in rows).items(), reverse=True)[:40])
