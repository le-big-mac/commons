"""Which sets of flat primes give equal sums: the sets F of odd primes with sigma(F) < 2^|F| (some signed sum of a
nonempty subset vanishes), minimal ones (no proper subset has that), among the primes up to 61, with prod f_p and the
number 2^|F| - sigma(F) of lost sums; the loss in K_other from 'F is exactly the set of flat primes' is
P(F) (2^|F| - sigma(F)) / 2, and from all supersets it is at least prod_{p in F} f_p (2^|F| - sigma(F)) / 2."""
import itertools
from fractions import Fraction as Fr
ps = [p for p in range(3, 62) if all(p % q for q in range(2, p))]
def sigma(F):
    B = 1
    for p in F: B |= B << p
    return bin(B).count("1")
dep = []
for k in range(2, 8):
    for F in itertools.combinations(ps, k):
        w = Fr(1)
        for p in F: w *= Fr(1, 2**(p - 2))
        if w < Fr(1, 2**48): continue
        if sigma(F) < 2**k and not any(set(G) <= set(F) for G, _, _ in dep if len(G) < k):
            dep.append((F, w, 2**k - sigma(F)))
dep.sort(key=lambda x: -x[1] * x[2])
print("minimal sets of odd primes <= 61 with a vanishing signed sum and prod f_p >= 2^-48, by prod f_p * (lost sums) / 2:")
for F, w, lost in dep[:14]:
    # the relation itself
    rel = next(s for s in itertools.product((1, -1), repeat=len(F)) if s[0] == 1 and sum(a * b for a, b in zip(s, F)) == 0)
    print(f"  {F}: " + " ".join(("+" if s > 0 else "-") + str(p) for s, p in zip(rel, F)) + f" = 0; prod f_p = 2^-{w.denominator.bit_length()-1}; lost sums {lost}; prod f_p * lost / 2 = {float(w * lost / 2):.3e}")
print("number of such minimal sets:", len(dep), "; sizes:", sorted(set(len(F) for F, _, _ in dep)))
print("no set of 2 or 3 odd primes has a vanishing signed sum of a nonempty subset (parity for 3 or 1 terms; two distinct primes are not equal).")
