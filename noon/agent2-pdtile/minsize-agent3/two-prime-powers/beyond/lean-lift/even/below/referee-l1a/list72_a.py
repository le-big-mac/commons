# list72_a.py (referee): a plain listing of the patterns prime to 3 with kappa <= LIMIT, from the definitions
# (smallest prime first; every prime absent or with a rank), tallied by (kappa+, need); held against the walk of wts_a.py.
import sys, time
from fractions import Fraction as Fr
LIMIT = int(sys.argv[1])
def primes_upto(n):
    return [p for p in range(5, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
ps = primes_upto(LIMIT + 1)
tally = {}
count = 0
def rec(idx, s, npr):
    # the pattern so far has npr primes (all below ps[idx]) and the value s; choose the next prime and its rank
    global count
    for i in range(idx, len(ps)):
        p = ps[i]
        if s + p - 1 > LIMIT:
            break                      # p (and every larger prime) as the largest prime gives kappa > LIMIT
        j = 1
        while True:
            sp = (j - 1) * (p - 1)
            s2 = s if s > sp else sp
            kap = s2 + p - 1
            if kap > LIMIT:
                break
            n1 = npr + 1
            kp = kap if n1 == 1 else kap + 1
            need = p + 2 * s2 if (s2 >= 1 or n1 == 1) else p + 1
            key = (kp, need)
            tally[key] = tally.get(key, 0) + 1
            count += 1
            rec(i + 1, s2, n1)
            j += 1
t0 = time.time()
rec(0, 0, 0)
print('plain listing, kappa <= %d: %d patterns, %d keys (kappa+, need); %.1f s' % (LIMIT, count, len(tally), time.time() - t0))
w = {}
for (kp, need), c in tally.items():
    w[kp] = w.get(kp, 0) + c
ref = {}
for line in open('w_a.txt'):
    k, c = line.split(); ref[int(k)] = int(c)
# the listing has every pattern with kappa+ <= LIMIT (kappa <= kappa+)
d = [k for k in range(0, LIMIT + 1) if w.get(k, 0) != ref[k]]
print('w_k from the listing equal to the walk\'s for k = 0..%d: %s (differences at %s)' % (LIMIT, not d, d))
W = sum(Fr(w.get(k, 0), 2 ** (k - 1)) for k in range(4, LIMIT + 1))
print('W_%d from the listing = %.18f' % (LIMIT, float(W)))
