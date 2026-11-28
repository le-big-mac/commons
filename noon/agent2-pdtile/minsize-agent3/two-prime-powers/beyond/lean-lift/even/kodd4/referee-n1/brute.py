"""brute.py -- the class-pass evaluator exactN against N straight from the definition (every signing of the elements)"""
import random, sys
from core import *
rng = random.Random(7); cnt = {}
for primes, reps in (([3, 5], 30), ([3, 5, 7], 150), ([3, 7], 20), ([5, 7], 30), ([3, 5, 11], 12), ([3, 5, 7, 11], 3), ([5, 7, 11], 4)):
    n = len(primes); bad = 0; done = 0
    for _ in range(reps):
        pool = rng.randint(max(primes) - 1, min(18, sum(p - 1 for p in primes)))
        A = [set(rng.sample(range(pool), p - 1)) for p in primes]
        a = bruteN(n, primes, A); b, _adj = exactN(n, primes, classes_of(n, A))
        done += 1
        if a != b: bad += 1; print("DIFFER", primes, A, a, b)
    print("primes", primes, ": systems", done, "; evaluator differs from the definition:", bad)
