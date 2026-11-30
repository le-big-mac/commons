# Lifts counted from the definition on Z_5670 (all signings, all 40 divisors), with the reader's counter.
import numpy as np, time
from rn_core import bad_set
rng = np.random.default_rng(11)
N = 2835


def lift(B, odd_index):
    out = []
    for i, b in enumerate(B):
        want = 1 if i == odd_index else 0
        out.append(b if b % 2 == want else b + N)
    assert all(x % N == b for x, b in zip(out, B)) and sum(x % 2 for x in out) == 1
    return out


def pairs(xs):
    return [x for x in xs for _ in (0, 1)]


record = pairs([7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371])
p28 = pairs([7, 697, 1465, 2283, 2350, 2371, 2506, 2633, 2719, 2764])
cases = [("the multiset of the box, one element 7 odd", record, 0, 438380),
         ("the multiset of the box, one element 1060 odd", record, 4, 438380),
         ("placement 0,0,1,2,1,3,4,5,6,5, one element 7 odd (the section's lift)", p28, 0, 438380)]
# an element of a small class modulo 3 in that placement: the transform said overlap 32
small = [i for i, b in enumerate(p28) if sum(1 for c in p28 if c % 3 == b % 3) == 2]
cases.append(("placement 0,0,1,2,1,3,4,5,6,5, one element of a class of two modulo 3 odd (%d): transform said overlap 32" % p28[small[0]], p28, small[0], 2 * 219190 - 32))
for name, B, i, expect in cases:
    L = lift(B, i)
    t0 = time.time()
    bad, per = bad_set(L, 2 * N, rng)
    print("%s: %s on Z_5670: %d bad of 1048576; expected %d; %s; %.1f s" % (name, sorted(L), int(bad.sum()), expect, "AGREE" if int(bad.sum()) == expect else "DIFFER", time.time() - t0))
