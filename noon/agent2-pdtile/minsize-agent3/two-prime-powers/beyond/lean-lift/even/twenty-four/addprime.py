"""agent3, 1 December 2026.  A multiset of pairs on Z_n carried to Z_(n q) for a further prime q (11 or 13, or both one
after the other): the residues modulo n are kept, and the residues modulo q are searched by annealing (one pair gets
another residue; or the residue of another pair; or two pairs exchange).  Counts by pairsmitm.py (a test modulo a prime
near 2^58: upper bounds); the best is recounted exactly by exactpairs.py.
usage: addprime.py n:b1,...,bK q SECONDS SEED [T0 T1]"""
import sys, time, math, random
from pairsmitm import Setup
from exactpairs import count_exact
n, bs = sys.argv[1].split(':'); n = int(n); P0 = [int(x) for x in bs.split(',')]; q = int(sys.argv[2]); SECONDS = float(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
T0 = float(sys.argv[5]) if len(sys.argv) > 5 else 30.0; T1 = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
K = len(P0); N = n * q; assert n % q != 0
S = Setup(N, K); S0 = Setup(n, K); base = S0.count(P0)
e_n = q * pow(q, -1, n) % N; e_q = n * pow(n, -1, q) % N
def build(R): return [(p * e_n + r * e_q) % N for p, r in zip(P0, R)]
R = [rng.randrange(q) for _ in range(K)]; cur = S.count(build(R)); best = cur; bestR = list(R); t0 = time.time(); evals = 0
print('Z_%d, %d pairs, count %d there; with the prime %d: start %d' % (n, K, base, q, cur), flush=True)
while time.time() - t0 < SECONDS:
    frac = (time.time() - t0) / SECONDS; temp = T0 * (T1 / T0) ** ((frac * 4) % 1.0)
    R2 = list(R); kind = rng.random(); i = rng.randrange(K); j = rng.randrange(K)
    if kind < 0.3: R2[i], R2[j] = R2[j], R2[i]
    elif kind < 0.6: R2[i] = R2[j]
    else: R2[i] = (R2[i] + rng.randrange(1, q)) % q
    if R2 == R: continue
    c2 = S.count(build(R2)); evals += 1
    if c2 > best: best = c2; bestR = list(R2); print('BEST %d (+%d) at %.0f s: residues modulo %d: %s' % (c2, c2 - base, time.time() - t0, q, R2), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp): R, cur = R2, c2
B = build(bestR); ex, first = count_exact(B, N)
print('counts made %d; best %d; EXACT %d (%s), %d more than on Z_%d; first bad at multiples of %d: %s' % (evals, best, ex, 'EQUAL' if ex == best else 'DIFFERENT', ex - base, n, q, ', '.join('%d: %d' % (d, v) for d, v in sorted(first.items()) if d % q == 0)))
print('END Z_%d pairs at %s' % (N, sorted(B)))
