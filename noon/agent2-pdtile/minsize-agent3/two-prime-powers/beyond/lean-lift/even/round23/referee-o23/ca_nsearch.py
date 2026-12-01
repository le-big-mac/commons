# COUNTS-A: search on the modulus prime to 3, Z_37182145 = Z_(5*7*11*13*17*19*23), for twenty-three elements with many
# bad signings (there the count is |N(B)|; Lemma B23 says at most 237866; Corollary P23's lower end is 237838).
# Start: the brief's multiset reduced.  Moves: exchange or copy a residue at one prime.  A count above 237866 prints
# REFUTATION.
# usage: ca_nsearch.py SEED SECONDS TEMP
import sys, time, random, math
from ca_count import Counter, classes
from ca_search import BRIEF

PR = [5, 7, 11, 13, 17, 19, 23]
N3 = 1
for p in PR:
    N3 *= p


def crt(res):
    x = 0
    for p in PR:
        M = N3 // p
        x += res[p] * M * pow(M, -1, p)
    return x % N3


seed, secs, temp = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
R = [{p: b % p for p in PR} for b in BRIEF]
B = [crt(r) for r in R]
cur, res = Counter(B, N3).by_least()
print('start (the brief\'s multiset reduced modulo %d): %d %s' % (N3, cur, res))
best = (cur, sorted(B), res)
ncount = 1
nref = 0
hist = {}
while time.time() - t0 < secs:
    R2 = [dict(r) for r in R]
    for _ in range(rnd.choice([1, 1, 2])):
        p = rnd.choice(PR)
        if rnd.random() < 0.6:
            i, j = rnd.sample(range(23), 2)
            R2[i][p], R2[j][p] = R2[j][p], R2[i][p]
        else:
            R2[rnd.randrange(23)][p] = R2[rnd.randrange(23)][p]
    B2 = [crt(r) for r in R2]
    if sorted(B2) == sorted(B):
        continue
    new, res2 = Counter(B2, N3).by_least()
    ncount += 1
    hist[new] = hist.get(new, 0) + 1
    if new > 237866:
        nref += 1
        print('REFUTATION of Lemma B23:', new, sorted(B2), res2)
    if new > best[0]:
        best = (new, sorted(B2), res2)
        print('  best so far %d %s; classes at 5, 7, 11, 13: %s at %.0f s'
              % (new, res2, [classes(B2, q) for q in (5, 7, 11, 13)], time.time() - t0))
        sys.stdout.flush()
    if new >= cur or rnd.random() < math.exp((new - cur) / temp):
        R, B, cur = R2, B2, new
print('seed %d, temp %s: exact counts %d in %.0f s; counts above 237866: %d' % (seed, temp, ncount, time.time() - t0, nref))
print('the largest count met on the modulus prime to 3:', best[0], '; by least divisor', best[2])
print('   multiset:', best[1])
print('the six largest counts met (count: times):', sorted(hist.items(), reverse=True)[:6])
