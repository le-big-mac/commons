"""agent3, 29 November 2026.  Thirteen elements on Z_30030: how many bad signings a lift of a multiset on Z_15015 can
have.  For each parity pattern chi the lifted multiset has |Bad| + |chi.Bad| - |Bad meet chi.Bad| bad signings, so the
question is the least overlap.  Two multisets: the one with 1260 (the single elements of 3, 5, 7 apart) and the shared
pattern with 1254."""
from itertools import product
import numpy as np
from even_lift13 import bad_set
def overlaps(bad, m):
    # for every chi: the number of pairs (e, e') of bad signings with e * e' = chi, that is |Bad meet chi.Bad|
    idx = {}
    def code(eps): return sum((1 if e < 0 else 0) << i for i, e in enumerate(eps))
    codes = np.array(sorted(code(e) for e in bad), dtype=np.int64)
    cnt = np.zeros(1 << m, dtype=np.int64)
    for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << m)     # the product of sign vectors is XOR of the codes
    return cnt
APART = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
SHARED = [0, 1, 2, 3, 10014, 5010, 9015, 13020, 6300, 14595, 7875, 1155, 8085]
L = 15015
for name, B in (('apart', APART), ('shared', SHARED)):
    bad = bad_set(B, L); m = len(B); cnt = overlaps(bad, m)
    least = int(cnt.min()); n_least = int((cnt == least).sum())
    print('%s: %d bad signings on Z_%d; least overlap of Bad with a twist of itself: %d (for %d of %d parity patterns); so a lift to Z_%d has at most %d bad signings of %d'
          % (name, len(bad), L, least, n_least, 1 << m, 2 * L, 2 * len(bad) - least, 1 << m), flush=True)
    c = int(np.argmin(cnt)); chi = [(-1 if (c >> i) & 1 else 1) for i in range(m)]
    B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
    c2 = len(bad_set(B2, 2 * L))
    print('   a lift with that pattern:', B2, 'counted from the definition on Z_%d:' % (2 * L), c2, 'EQUAL' if c2 == 2 * len(bad) - least else 'DIFFERENT')
