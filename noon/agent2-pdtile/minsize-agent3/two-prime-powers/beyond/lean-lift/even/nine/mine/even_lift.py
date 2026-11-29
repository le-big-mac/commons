"""agent3, 29 November 2026.  Can the worst multisets for nine, ten and eleven elements be lifted to an even modulus
so that the share of bad signings doubles?  On Z_(2L), L odd, a root of unity is plus or minus a root of order
dividing L, so a signing is bad on Z_(2L) iff it or its twist by the parities of the elements is bad for the
reduction modulo L.  Here: the bad set modulo L from the definition (all signings, every divisor, integer reduction
modulo the cyclotomic polynomial: eng.redmat), a search over the parity patterns for one whose twist of the bad set
misses the bad set, and a direct count on Z_(2L) of the lifted multiset, every divisor of 2L, the even ones too."""
import sys
from itertools import product
import numpy as np
from eng import redmat, divisors
def bad_mask(B, n):
    m = len(B); S = np.array(list(product((1, -1), repeat=m)), dtype=np.int64); bad = np.zeros(len(S), dtype=bool)
    for d in divisors(n):
        R = redmat(d); M = np.array([R[b % d] for b in B], dtype=np.int64)
        bad |= ~np.any(S @ M, axis=1)
    return S, bad
if __name__ == '__main__':
    # known cases first: the multisets that section 17 of the note names as attaining its least shares of good signings (1/2, 5/16, 9/16, 25/64, 1/2), counted on their moduli
    for B, n, want in (([0, 1, 2, 3, 9], 30, 16), ([0, 0, 1, 2, 2, 4], 6, 44), ([0, 3, 9, 12, 32, 141, 202], 210, 56), ([0, 0, 0, 0, 1, 2, 2, 4], 6, 156), ([0, 1, 2], 12, 4)):
        S, bad = bad_mask(B, n); print('known:', B, 'on Z_%d:' % n, int(bad.sum()), 'of', 2 ** len(B), '(the least share of good signings in the table of section 17 gives %d)' % want, 'EQUAL' if int(bad.sum()) == want else 'DIFFERENT')
    cases = [('nine', [0, 0, 0, 1, 2, 3, 39, 75, 90], 105), ('ten', [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45), ('eleven', [0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155)]
    for name, B, L in cases:
        m = len(B); S, bad = bad_mask(B, L); nb = int(bad.sum())
        badset = set(map(tuple, S[bad].tolist()))
        print(name, 'on Z_%d:' % L, nb, 'bad signings of', 2 ** m, flush=True)
        ok = []
        for chi in product((1, -1), repeat=m):
            c = np.array(chi, dtype=np.int64)
            if not any(tuple(r) in badset for r in (S[bad] * c).tolist()): ok.append(chi)
        print('   parity patterns whose twist of the bad set misses the bad set:', len(ok), 'of', 2 ** m)
        if ok:
            chi = ok[0]
            B2 = sorted((b if ((b % 2 == 1) == (c == -1)) else b + L) % (2 * L) for b, c in zip(B, chi))
            assert sorted(x % L for x in B2) == sorted(B)
            S2, bad2 = bad_mask(B2, 2 * L); c2 = int(bad2.sum())
            print('   example on Z_%d:' % (2 * L), B2, ': bad signings counted directly:', c2, 'of', 2 ** m, '=', 'twice %d' % nb if c2 == 2 * nb else 'NOT twice')
