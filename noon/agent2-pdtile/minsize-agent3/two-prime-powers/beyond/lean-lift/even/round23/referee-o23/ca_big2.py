# COUNTS-A: the same neighbours of the brief's and of Proposition X's multiset as ca_big.py (same seed, same order),
# now with the whole count of each (all divisors), |N(B)|, its case, and the count of its reduction modulo N/3.
# Prints every multiset with |N(B)| >= 237838 or a count >= 947100.
# usage: ca_big2.py SEED NUMBER SECONDS
import sys, time, random
from ca_count import Counter, divisors, classes
from ca_search import BRIEF, PROPX, PR, N, to_res, from_res, case_of

seed, number, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
DS = [d for d in divisors(N) if d % 3 != 0]
done = 0
top = []
nref = 0
ninM = 0
for k in range(number + 2):
    if time.time() - t0 > secs:
        break
    if k == 0:
        B = list(BRIEF)
    elif k == 1:
        B = list(PROPX)
    else:
        R = to_res(rnd.choice([BRIEF, PROPX]))
        for _ in range(rnd.choice([1, 1, 2, 3])):
            p = rnd.choice(PR[1:])
            if rnd.random() < 0.5:
                i, j = rnd.sample(range(23), 2)
                R[i][p], R[j][p] = R[j][p], R[i][p]
            else:
                R[rnd.randrange(23)][p] = R[rnd.randrange(23)][p]
        B = from_res(R)
    C = Counter(B, N)
    total, res = C.by_least()
    nN = 2 * int(C.badmask(DS).sum())
    cs, bound = case_of(B)
    done += 1
    if cs == 'M':
        ninM += 1
    if total > bound:
        nref += 1
        print('REFUTATION: case', cs, 'count', total, 'bound', bound, sorted(B), res)
    top.append((nN, total, cs, k))
    if nN >= 237838 or total >= 947100:
        n3 = N // 3
        t3, r3 = Counter([b % n3 for b in B], n3).by_least()
        print('multiset number %d: case %s; count %d; |N(B)| = %d; by least divisor %s' % (k, cs, total, nN, res))
        print('   classes modulo 3, 5, 7, 11, 13, 17, 19, 23:', [classes(B, q) for q in PR])
        print('   elements:', sorted(B))
        print('   reduced modulo %d (prime to 3): count %d; by least divisor %s; elements %s'
              % (n3, t3, r3, sorted(b % n3 for b in B)))
        sys.stdout.flush()
print('seed %d: multisets counted with all divisors: %d (in the setting M: %d); seconds %.0f; counts above the bound of '
      'their case (947100 in the setting M): %d' % (seed, done, ninM, time.time() - t0, nref))
print('the five largest |N(B)| (|N(B)|, count, case, number):', sorted(top, reverse=True)[:5])
print('the five largest counts (count, |N(B)|, case, number):', sorted(((t, n_, c, k) for n_, t, c, k in top), reverse=True)[:5])
