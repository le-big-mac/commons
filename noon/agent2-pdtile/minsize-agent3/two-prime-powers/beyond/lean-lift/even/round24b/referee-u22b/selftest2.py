# Referee u22b: a self-test of uc.py that is not vacuous: small multisets made of translated p-gons and odd pieces,
# every divisor, all signings with first sign +, sum not 0, against the definition in floating point.
import random, sys
import uc
rnd = random.Random(7)
tot = 0; cases = 0; tested = 0
for trial in range(150):
    n = rnd.choice([35, 55, 77, 175, 245, 385, 275, 65, 91, 25, 49, 125, 455])
    ps = sorted(uc.factor(n))
    A = []
    while len(A) < 8:
        p = rnd.choice(ps)
        t = rnd.randrange(n)
        e = rnd.choice([d for d in uc.divisors(n) if d % p == 0])
        A += [(t + k * e // p * (n // e)) % n for k in range(p)] if rnd.random() < 0.8 else [rnd.randrange(n)]
    A = A[:13]
    if rnd.random() < 0.5:
        A = A[:12]
    bs = uc.bad_sets(A, n)
    br = uc.brute(A, n)
    for d in br:
        assert set(bs[d].tolist()) == br[d], (A, n, d)
    k = sum(len(v) for v in bs.values())
    tot += k; cases += (k > 0); tested += 1
print("self-test 2: multisets", tested, "; with a bad signing outside sum 0:", cases, "; bad (signing, divisor) pairs, each equal in the two counts:", tot)
