"""Products (the second text's Proposition P): D = {1,2} on Z_3  x  E on Z_M  x  the singles of the other primes >= 5.
Without coincidences K_other(D) = (3/4) X (S+O) - (1/4) Y (S-O), (S, O) = (K_same, K_other)(E), X, Y the products of
(1 + f_p), (1 - f_p) over the primes >= 5 not dividing M (with coincidences it is at most this).  So the product beats
the family's value WITHOUT coincidences only if  score(E) = (3X - Y) S + (3X + Y) O  exceeds the score of the singles of
the primes of M.  This program lists every multiset E of nonzero residues with at most k elements on Z_M (zeros change
nothing: an element 0 shifts every value by its sign) and reports the largest scores.  Exact fractions; X, Y with the
primes up to 61 (the primes above change the score by less than 10^-17).   usage: factor.py M k"""
import sys, itertools
from fractions import Fraction as Fr
from bf import K, prime_factors
def f(p): return Fr(1, 2**(p - 2))
def main(M, k):
    pm = prime_factors(M)
    primes = [p for p in range(5, 62) if all(p % q for q in range(2, p)) and p not in pm]
    X = Fr(1); Y = Fr(1)
    for p in primes: X *= 1 + f(p); Y *= 1 - f(p)
    a, b = 3 * X - Y, 3 * X + Y
    Sf = (Fr(1), Fr(0)); 
    P = Fr(1); Q = Fr(1)
    for p in pm: P *= 1 + f(p); Q *= 1 - f(p)
    famS, famO = (P + Q) / 2, (P - Q) / 2
    fam_score = a * famS + b * famO
    res = []; n = 0
    for r in range(1, k + 1):
        for E in itertools.combinations_with_replacement(range(1, M), r):
            ks, ko = K(M, list(E)); n += 1
            sc = a * ks + b * ko
            res.append((sc, ks, ko, E))
        res.sort(reverse=True); res = res[:12]
    print(f"Z_{M}: every multiset of 1 to {k} nonzero residues: {n} decorations. kappa = (3X-Y)/(3X+Y) = {float(a/b):.6f}")
    print(f"  singles of the primes of M: (S, O) = ({famS}, {famO}), score/(3X+Y) = {float(fam_score/b):.9f}")
    for sc, ks, ko, E in res:
        print(f"  score/(3X+Y) = {float(sc/b):.9f}  {'ABOVE' if sc > fam_score else ('equal' if sc == fam_score else 'below')}  (S, O) = ({ks}, {ko})  E = {list(E)}")
    print(f"  number above the singles: {sum(1 for x in res if x[0] > fam_score)}")
if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
