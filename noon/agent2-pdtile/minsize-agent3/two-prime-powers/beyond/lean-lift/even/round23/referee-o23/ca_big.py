# COUNTS-A: all the assertions of ca_tests.check (Lemma B23 with (B11) to (B23), Tool 2''' at 11, 13, 17, 19, 23,
# Lemma C23 (a)) on multisets on Z_111546435 = Z_(3*5*7*11*13*17*19*23): the brief's, Proposition X's, and random
# neighbours of them (one to three residues changed or exchanged at random primes).
# usage: ca_big.py SEED SECONDS
import sys, time, random
from ca_search import BRIEF, PROPX, PR, N, to_res, from_res
from ca_tests import check, Stats

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
st = Stats()
t0 = time.time()
check(BRIEF, N, st, 'the brief\'s multiset')
check(PROPX, N, st, 'Proposition X\'s multiset')
while time.time() - t0 < secs:
    R = to_res(rnd.choice([BRIEF, PROPX]))
    for _ in range(rnd.choice([1, 1, 2, 3])):
        p = rnd.choice(PR[1:])
        if rnd.random() < 0.5:
            i, j = rnd.sample(range(23), 2)
            R[i][p], R[j][p] = R[j][p], R[i][p]
        else:
            R[rnd.randrange(23)][p] = R[rnd.randrange(23)][p]
    check(from_res(R), N, st, 'neighbour')
print('seed %d, %.0f s: multisets on Z_%d counted (all divisors prime to 3): %d; no assertion failed'
      % (seed, time.time() - t0, N, st.nmult))
print('by kind:')
for k in sorted(st.kind):
    print('   %s: %d' % (k, st.kind[k]))
print('the largest met:')
for k in sorted(st.mx):
    v, extra = st.mx[k]
    print('   %s: %d' % (k, v))
