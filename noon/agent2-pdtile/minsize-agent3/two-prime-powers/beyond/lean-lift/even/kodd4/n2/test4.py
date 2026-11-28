# The pointwise inequality in the proof of Theorem 5 (stars):  for a prime q, a set L1 of flat leaves (all with the sign s of q)
# and a set R1 of flat free primes (uniform signs):
#     D := E_e #( (s q + W_e(R1)) \ W_o(L1 with sign s, R1) )  <=  k(L1+R1+q) - k(L1+R1),   k(F) = #subsetsums(F)/2 (0 for F empty).
# usage: test4.py pmax maxsize
import sys
from itertools import combinations, product
from fractions import Fraction
pmax, maxsize = int(sys.argv[1]), int(sys.argv[2])
P = [p for p in range(3, pmax + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
def nsums(F):
    s = {0}
    for p in F: s |= {x + p for x in s}
    return len(s)
def k(F): return Fraction(nsums(F), 2) if F else Fraction(0)
def signed(F, signs):
    """(odd, even) sets of signed sums over all subsets"""
    odd, even = set(), {0}
    for p, e in zip(F, signs):
        odd, even = odd | {x + e * p for x in even}, even | {x + e * p for x in odd}
    return odd, even
cases = fails = eq = 0
bykind = {"R1 empty": [0, 0], "R1 nonempty": [0, 0]}
for size in range(1, maxsize + 1):
    for F in combinations(P, size):
        for qi in range(size):
            q = F[qi]; rest = F[:qi] + F[qi + 1:]
            for mask in range(1 << len(rest)):
                L1 = [rest[i] for i in range(len(rest)) if mask >> i & 1]
                R1 = [rest[i] for i in range(len(rest)) if not mask >> i & 1]
                tot = 0
                for e in product((1, -1), repeat=len(R1)):
                    Wo, _ = signed(L1 + R1, (1,) * len(L1) + e)
                    _, We = signed(R1, e)
                    tot += len({q + x for x in We} - Wo)
                D = Fraction(tot, 2 ** len(R1))
                rhs = k(list(F)) - k(L1 + R1)
                cases += 1
                kind = "R1 nonempty" if R1 else "R1 empty"
                bykind[kind][0] += 1
                if D > rhs:
                    fails += 1
                    if fails <= 5: print("FAIL", q, L1, R1, D, rhs)
                elif D == rhs:
                    eq += 1; bykind[kind][1] += 1
print(f"primes <= {pmax}, at most {maxsize} primes in all: cases {cases}, failures {fails}, equalities {eq}; by kind (cases, equalities): {bykind}")
