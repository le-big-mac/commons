"""Lemma T on the family of below.py: K_other(all primes) against K_other(primes >= 5) + K_same(primes >= 5)/2
(D° is the family on the primes >= 5 with two more elements 0, D* the same with one more element 0; elements 0 shift
every value and change no count)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from below import k_singles, primes_upto
for pm in (7, 11, 13, 19, 23):
    full = k_singles(primes_upto(pm)); rest = k_singles([p for p in primes_upto(pm) if p >= 5])
    lhs = full[1]; rhs = rest[1] + rest[0] / 2
    print(f"primes 3..{pm}: K_other = {float(lhs):.12f}; K_other(D°) + K_same(D*)/2 = {float(rhs):.12f}; "
          f"inequality holds: {lhs <= rhs}; difference {float(rhs - lhs):.3e}")
