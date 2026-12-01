"""R1066, after the reports: test of Fact Q6 (the first referee's) and of its consequence, with the counter exactn.py.
(Q6): 3 not | e, e odd; if u_1 + ... + u_i = w_1 + ... + w_j, all roots of order dividing e, i, j <= 3, then i = j and the
two multisets are equal.  Tested in this form: a signing of a multiset of m <= 6 elements of Z_e with at most three signs
+ and at most three signs -, bad at a divisor d of e, has as many + as -, and the residues modulo d of its + elements
and of its - elements are equal as multisets (ASSERTED).  Consequence, ASSERTED for m = 6: a signing of sum 0 that is
bad at d is bad at every divisor of d.   usage: t_q6.py SEED SECONDS"""
import sys, time, random
import numpy as np
from lib66 import *
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
MODS = [5, 7, 11, 13, 25, 35, 49, 55, 65, 77, 91, 125, 175, 245, 275, 385, 455, 595, 1001, 1925]
cnt = {m: 0 for m in range(2, 7)}; allbad = 0; small = 0; cons = 0; s6 = sums(6, range(6)) == 0
def rnd(e, m):
    pool = [rng.randrange(e) for _ in range(rng.randint(1, 3))]; divs = [d for d in divisors(e) if d > 1]
    out = []
    for _ in range(m):
        b = rng.choice(pool); r = rng.random()
        if r < 0.6:
            d = rng.choice(divs); b = (b + d * rng.randrange(e // d)) % e
        elif r < 0.7: b = rng.randrange(e)
        out.append(b)
    return out
while time.time() - t0 < secs:
    e = rng.choice(MODS); m = rng.choice([2, 3, 4, 5, 6, 6, 6, 6]); B = rnd(e, m)
    bs = badsets(B, e); cnt[m] += 1
    for d, a in bs.items():
        for sg in np.flatnonzero(a):
            sg = int(sg); P = sorted(B[i] % d for i in range(m) if not (sg >> i) & 1); M = sorted(B[i] % d for i in range(m) if (sg >> i) & 1)
            allbad += 1
            if len(P) <= 3 and len(M) <= 3:
                small += 1
                assert P == M, (e, B, d, sg)
        if m == 6 and d > 1:
            z = a & s6
            if z.any():
                for d2 in divisors(d):
                    assert not (z & ~bs[d2]).any(), (e, B, d, d2)
                    cons += 1
print('Q6, seed %d: multisets by size %s on the moduli %s (all odd and prime to 3), %.0f s' % (seed, sorted(cnt.items()), MODS, time.time() - t0))
print('   %d pairs (bad signing, divisor); %d of them with at most three signs of each kind: ASSERTED for each: as many + as -, and the same residues modulo the divisor' % (allbad, small))
print('   six elements: %d pairs (divisor d > 1 with a bad signing of sum 0, divisor of d): ASSERTED: every signing of sum 0 bad at d is bad at the divisor' % cons)
