"""N24: Lemma F24 (a), four of its structures built on Z_245 = Z_(5*49) so that the number of the list is met or probed; the
signings bad at a divisor with 49 are counted exactly; each expectation is ASSERTED."""
import numpy as np
import cnt24, tab24
from build24 import crt
def count(B, n):
    bs = cnt24.bad_sets(B, n, [1] + [d for d in cnt24.divisors(n) if d % 49 == 0]); L = np.zeros_like(bs[1])
    for d in bs:
        if d % 49 == 0: L |= bs[d]
    return 2 * int(L.sum()), 2 * int((L & ~bs[1]).sum())
def mk(spec):
    """spec: list of (residue modulo 7, digit, residue modulo 5, how many)"""
    B = []
    for c, d, r, k in spec: B += [crt([c + 7 * d, r], [49, 5])] * k
    assert len(B) == 24; return sorted(B)
pairs = lambda cs: [(c, 0, 0, 2) for c in cs]
# (10,4,2^5): the class of ten is (4,1^6) modulo 49; its six single elements congruent modulo 5, the four others in the four other classes modulo 5
S1 = [(0, 0, r, 1) for r in (1, 2, 3, 4)] + [(0, d, 0, 1) for d in range(1, 7)] + [(1, 0, 0, 4)] + pairs(range(2, 7))
# (12,2^6): the class of twelve is (6,1^6) modulo 49; the six with one single element are (3,1,1,1,1) modulo 5
S2 = [(0, 0, 0, 2), (0, 0, 1, 1), (0, 0, 2, 1), (0, 0, 3, 1), (0, 0, 4, 1)] + [(0, d, 0, 1) for d in range(1, 7)] + pairs(range(1, 7))
# (9,5,2^5): the class of nine is (3,1^6) modulo 49; the class of five is (1^5) modulo 5 in one class modulo 49
S3 = [(0, 0, 0, 3)] + [(0, d, 0, 1) for d in range(1, 7)] + [(1, 0, r, 1) for r in range(5)] + pairs(range(2, 7))
# (7,7,2^5): one class of seven (1^7) modulo 49, the other in one class modulo 49 and (3,1,1,1,1) modulo 5
S4 = [(0, d, 0, 1) for d in range(7)] + [(1, 0, 0, 3)] + [(1, 0, r, 1) for r in (1, 2, 3, 4)] + pairs(range(2, 7))
for name, spec, key, want in (('(10,4,2^5)', S1, ((10, 4, 2, 2, 2, 2, 2), 0), 384), ('(12,2^6)', S2, ((12, 2, 2, 2, 2, 2, 2), 0), 384), ('(9,5,2^5)', S3, ((9, 5, 2, 2, 2, 2, 2), 0), 384), ('(7,7,2^5), one class of seven (1^7) modulo 49 and the other in one class modulo 49', S4, ((7, 7, 2, 2, 2, 2, 2), 0), 384)):
    B = mk(spec); v, vout = count(B, 245)
    print('%s on Z_245: %d signings bad at a divisor with 49 (%d of them outside sum 0); the number of the list of Lemma F24 (a): %d  B = %s' % (name, v, vout, tab24.F24B[key], B), flush=True)
    assert v == want and v <= tab24.F24B[key], (name, v)
print('all asserted')
