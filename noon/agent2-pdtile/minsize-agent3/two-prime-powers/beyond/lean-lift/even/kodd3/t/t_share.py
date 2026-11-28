# t_share.py: evidence only (no theorem): K_other, by listing all signings and all divisors, of decorations on Z_g
# (g = 105, 165, 1155 ...) with exactly one element in each nonzero class modulo each prime of g, with and without
# shared singles (an element that is not 0 modulo two primes), plus 0 to 2 elements 0.
#  usage: t_share.py g seed seconds
import sys, time, random
from fractions import Fraction
import numpy as np
from tl import *
g = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
S = sorted(set(factor(g))); n = len(S); rng = random.Random(seed)
gg, w = crt_weights(S)
divs = [d for d in divisors(g)]
def K_other(D):
    Dn = np.array(D); r = len(D); E = signs(r).astype(np.int32)
    vals = []
    for d in divs:
        Q = E @ redtable(d)[Dn % d].astype(np.int32)
        ex = (Q[:, 1:] == 0).all(axis=1) if Q.shape[1] > 1 else np.ones(len(E), dtype=bool)
        v = -Q[:, 0].astype(np.int64)
        vals.append(np.where(ex & ((v - r) % 2 == 1), v, 10 ** 6))   # 10^6: no value of the other parity here
    V = np.sort(np.stack(vals, axis=1), axis=1)
    distinct = (V[:, 0] != 10 ** 6).astype(np.int64) + ((V[:, 1:] != V[:, :-1]) & (V[:, 1:] != 10 ** 6)).sum(axis=1)
    return Fraction(int(distinct.sum()), 2 ** r)
fam = [to_res(tuple(t if i == j else 0 for j in range(n)), S, g, w) for i, p in enumerate(S) for t in range(1, p)]
Kfam = K_other(fam)
t0 = time.time(); best = Fraction(0); arg = None; cnt = 0; nshare = 0; above = 0; bykind = {}
while time.time() - t0 < secs:
    elems = []
    prob = rng.choice([.1, .3, .6])
    for i, p in enumerate(S):
        for t in range(1, p):
            cand = [e for e in elems if e[i] == 0]
            if cand and rng.random() < prob:
                e = rng.choice(cand); e[i] = t; continue
            e = [0] * n; e[i] = t; elems.append(e)
    if all(sum(1 for c in e if c) <= 1 for e in elems): continue
    D = [to_res(tuple(e), S, g, w) for e in elems] + [0] * rng.randrange(0, 2)
    if len(D) > 20: continue
    K = K_other(D); cnt += 1
    shared3 = any(e[0] and sum(1 for c in e if c) >= 2 for e in elems) if S[0] == 3 else False
    key = 'a single shared with the prime 3' if shared3 else 'shared among the primes from 5 on only'
    b = bykind.get(key, (0, Fraction(0), None))
    bykind[key] = (b[0] + 1, max(b[1], K), D if K > b[1] else b[2])
    if K > Kfam: above += 1; print('ABOVE THE FAMILY', g, D, K)
print('Z_%d: the family (%d elements) has K_other = %s = %.6f (by listing signings)' % (g, len(fam), Kfam, float(Kfam)))
print('  seed %d: %d decorations with one element in each nonzero class modulo each prime and at least one shared single; above the family: %d' % (seed, cnt, above))
for k, (c, K, D) in sorted(bykind.items()):
    print('   %s: %d decorations, largest K_other = %s = %.6f at %s' % (k, c, K, float(K), D))
