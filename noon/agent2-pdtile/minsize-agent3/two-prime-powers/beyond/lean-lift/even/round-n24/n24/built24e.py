"""N24: the kinds 11, 13, 17, 19, one built multiset each (N22's C2 to C5 one size up): the full group of q has one big class
T and single elements; T with one single element has the structure with the largest number at 5 and at 7 (and at 11 for 13),
and the single elements of q are congruent modulo 5, 7 (and 11).  The numbers at divisors prime to 15 (252, 76, 6, 2) are
ASSERTED to be met; |N_q| is asserted to be at most the number of Lemma C24 and printed."""
import random
import cnt24, tab24
from build24 import build, show
rng = random.Random(2414)
def lay(p, big, T):
    """residues modulo p for the elements 0..23: the first `big` elements of T and all elements from T on (the single elements of q) in one class, the other elements of T in p - 1 other classes"""
    c = rng.sample(range(p), p); assert T - big == p - 1
    return [c[0]] * big + c[1:] + [c[0]] * (24 - T)
def qlist(q, T):
    c = rng.sample(range(q), q); assert 24 - T == q - 1
    return [c[0]] * T + c[1:]
# 11: ((14,1^10); 0); T with a single element: (11,1^4) at 5 and (9,1^6) at 7
B, n = build([lay(5, 10, 14), lay(7, 8, 14), qlist(11, 14)], [5, 7, 11]); r = show('K11', B, n)
assert r['a11'] == 252 and 924 + 252 <= r['N11'] <= tab24.M11, r
# 13: ((12,1^12); 0); T with a single element: (9,1^4) at 5, (7,1^6) at 7, (3,1^10) at 11
B, n = build([lay(5, 8, 12), lay(7, 6, 12), lay(11, 2, 12), qlist(13, 12)], [5, 7, 11, 13]); r = show('K13', B, n)
assert r['a13'] == 76 and 252 + 76 <= r['N13'] <= tab24.M13, r
# 17: ((8,1^16); 0); T with a single element: (5,1^4) at 5 and (3,1^6) at 7
B, n = build([lay(5, 4, 8), lay(7, 2, 8), qlist(17, 8)], [5, 7, 17]); r = show('K17', B, n)
assert r['a17'] == 6 and r['N17'] <= tab24.M17, r
# 19: ((6,1^18); 0); T with a single element: (3,1^4) at 5 and (1^7) at 7
B, n = build([lay(5, 2, 6), lay(7, 0, 6), qlist(19, 6)], [5, 7, 19]); r = show('K19', B, n)
assert r['a19'] == 2 and r['N19'] <= tab24.M19, r
print('all asserted')
