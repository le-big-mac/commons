"""agent3, 1 December 2026.  A multiset of pairs on Z_n carried to Z_(n q) for a further prime q by placing the pairs on
the classes modulo q in two patterns, a few random arrangements of each: (A) the two small pairs (those outside the
large class modulo 3) share one class and the other pairs are spread as evenly as can be over the q - 1 other classes;
(B) all pairs spread as evenly as can be over the q classes.  Every multiset is counted exactly (exactpairs.py).
usage: handprime.py n:b1,...,bK q [TRIALS] [SEED]"""
import sys, collections, random
from exactpairs import count_exact
n, bs = sys.argv[1].split(':'); n = int(n); P = [int(x) for x in bs.split(',')]; q = int(sys.argv[2]); TR = int(sys.argv[3]) if len(sys.argv) > 3 else 4
rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1); K = len(P); N = n * q; assert n % q
e_n = q * pow(q, -1, n) % N; e_q = n * pow(n, -1, q) % N
def build(R): return sorted((p * e_n + r * e_q) % N for p, r in zip(P, R))
base, _ = count_exact(P, n); big = collections.Counter(p % 3 for p in P).most_common(1)[0][0]; small = [i for i, p in enumerate(P) if p % 3 != big]; assert len(small) == 2
best = (base, None, None)
for pat in 'AB':
    for trial in range(TR):
        order = [i for i in range(K) if pat == 'B' or i not in small]; rng.shuffle(order); R = [0] * K
        classes = list(range(1, q)) if pat == 'A' else list(range(q))
        for k, i in enumerate(order): R[i] = classes[k % len(classes)]
        B = build(R); ex, first = count_exact(B, N)
        print('pattern %s, trial %d: %d (%d more than the %d on Z_%d); first bad at multiples of %d: %s' % (pat, trial, ex, ex - base, base, n, q, ', '.join('%d: %d' % (d, v) for d, v in sorted(first.items()) if d % q == 0)), flush=True)
        if ex > best[0]: best = (ex, B, pat)
print('END best %d on Z_%d, pattern %s, pairs at %s' % (best[0], N, best[2], best[1]))
