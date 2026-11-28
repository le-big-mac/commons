"""(X6) by exhaustion: X(B) = P(B flat at some level and sigma(B) != 0) for EVERY multiset B of n elements of Z_(3^b)
that contains 0 (X does not change when B is translated), all signings.  usage: test_x6.py n b
Also: Lemma 4, z(B) <= 1/4, for those B that have elements in at least two classes modulo 3."""
import sys, itertools
from fractions import Fraction as F
import numpy as np

n = int(sys.argv[1]); b = int(sys.argv[2]); L = 3 ** b
idx = np.arange(1 << n)
E = (1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)).astype(np.int8)          # 2^n x n
it = itertools.combinations_with_replacement(range(L), n - 1)
best = F(0); count = 0; at_best = 0; hist = {}; zbest = F(0); nbr = 0
while True:
    chunk = list(itertools.islice(it, 4000))
    if not chunk:
        break
    B = np.zeros((len(chunk), n), dtype=np.int64); B[:, 1:] = np.array(chunk, dtype=np.int64)
    N = len(chunk)
    sig = E.sum(axis=1)                                                      # 2^n
    anyflat = np.zeros((N, 1 << n), dtype=bool)
    for i in range(1, b + 1):
        m = 3 ** i
        onehot = (B[:, :, None] % m == np.arange(m)[None, None, :]).astype(np.int8)      # N x n x m
        S = np.einsum('sk,nkc->nsc', E, onehot, dtype=np.int16).reshape(N, 1 << n, 3, m // 3)   # residue x = t*(m/3) + c
        anyflat |= np.all((S[:, :, 0, :] == S[:, :, 1, :]) & (S[:, :, 1, :] == S[:, :, 2, :]), axis=2)
    X = (anyflat & (sig != 0)[None, :]).sum(axis=1)
    Zc = (anyflat & (sig == 0)[None, :]).sum(axis=1)
    branch = np.array([len(set(x % 3 for x in row)) >= 2 for row in B])
    for x in X:
        hist[int(x)] = hist.get(int(x), 0) + 1
    count += N
    best = max(best, F(int(X.max()), 1 << n))
    if branch.any():
        zbest = max(zbest, F(int(Zc[branch].max()), 1 << n)); nbr += int(branch.sum())
print(f"n = {n}, Z_{L}: {count} multisets containing 0; largest X = {best}; number of multisets by 2^n X: {dict(sorted(hist.items()))}")
print(f"   Lemma 4: {nbr} of them have elements in two classes modulo 3 or more; largest z = {zbest} (bound 1/4)")
