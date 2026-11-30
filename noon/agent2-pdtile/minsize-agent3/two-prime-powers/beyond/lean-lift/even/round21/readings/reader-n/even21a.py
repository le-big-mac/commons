"""Reader, a side computation (not asked): the multisets with 248460 of T21's Proposition T2, family (a) ((i) to (viii), j = 1,
h = 0: the class of nine and the class of eleven share one further element w).  The eight sets that do not belong to 17
or 19, by type (a = |Y in S7|, b = |Z in S7|, c = 1 if w is a single element of 7): the least overlap of their union with
its twist over the patterns that are not constant (own integer transform)."""
import time
import numpy as np
from words21 import M, N, predicted
def fwht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < a.size:
        v = a.reshape(-1, 2 * h); x = v[:, :h].copy(); y = v[:, h:].copy(); v[:, :h] = x + y; v[:, h:] = x - y; h *= 2
    return a
t0 = time.time(); least = None; types = 0
S3 = [0, 1]; S5 = [2, 3, 4, 5]; S7 = list(range(6, 12)); K = list(range(12, 21))
for a in range(6):
    for b in range(4):
        for c in (0, 1):
            if c > a or c > b or a + b - c > 6 or (1 - c) > 5 - a or (1 - c) > 3 - b:
                continue
            Y = S7[:a] + K[:5 - a]
            w = S7[0] if c else K[0]
            restS7 = S7[a:]; restK = K[5 - a:]
            Z = [w] + restS7[:b - c] + restK[:3 - b - (1 - c)]
            assert len(Z) == 3 and len(set(Z) & set(Y)) == 1 and len(set(Z) & set(S7)) == b and len(set(Y) & set(S7)) == a
            s = dict(S3=set(S3), S5=set(S5), S7=set(S7), T11=set(S3 + S5 + Y), T13=set(S3 + S5 + Z), T17=set(range(5)), T19=set(range(3)))
            core = np.zeros(N, dtype=bool)
            for name, arr in predicted(s):
                if name not in ('17', '19'):
                    core |= arr
            n = int(core.sum()); assert n == 248434, n
            F = fwht(core); A = fwht(F * F) // N
            inner = A[1:N - 1]; m = int(inner.min()); types += 1
            print('type (a = %d, b = %d, c = %d): the eight sets have %d signings; least overlap with the twist: %d; %.0f s' % (a, b, c, n, m, time.time() - t0), flush=True)
            least = m if least is None else min(least, m)
print('types with j = 1: %d; the least overlap over them: %d; so a lift of a multiset of family (a) has at most %d' % (types, least, 2 * 248460 - least))
