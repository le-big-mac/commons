# Audit of Corollary U-minus (30 November 2026): families where the parity is NOT the pattern that was designed.
# A designed family (wm_test.designed: the all-plus signing bad at p, its twist by a pattern bad at q) is rebuilt with
# the same residues modulo n', the designed pattern put at the SECOND binary digit, and the parity at random.
# The Lean statement (twist by the parity) must still hold; the variant "twist by the second digit" should fail in
# some of these families, which shows that the test can tell the parity from another digit.
import random, sys
from wm_test import Stat, designed, crt

rnd = random.Random(int(sys.argv[1]))
N = int(sys.argv[2])
st = Stat(f"designed pattern at the second binary digit, parity at random, n' = 15, 21, 35, 105, k = 2, 3, seed {sys.argv[1]}")
for c in range(N):
    n1 = rnd.choice([15, 21, 35, 105])
    k = rnd.choice([2, 3])
    e = designed(rnd, n1, 1)
    e2 = []
    for a in e:
        r = rnd.randrange(2) + 2 * (a % 2) + 4 * rnd.randrange(2 ** (k - 2))
        e2.append(crt([a % n1, r], [n1, 2 ** k]))
    st.add(tuple(e2), k, n1)
st.report()
