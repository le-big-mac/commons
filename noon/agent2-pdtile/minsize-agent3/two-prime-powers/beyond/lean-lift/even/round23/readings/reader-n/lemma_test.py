# Test of the reader's lemma on small cases: for B on Z_(2^k L), L odd, with a parity pattern chi that is not constant,
#   |Bad(B on Z_(2^k L))| <= 2|A| - X(chi),  X(chi) = |A meet chi.A| - |union_e (A_e meet chi.A_e)|,
# A_e = the signings of B mod L bad at e | L, A their union; and for k = 1 equality with |W| left out: 2|A| - |A meet chi.A|.
import random, sys
import rncount as rc
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
tests = 0; tight = 0; nontrivial = 0; viol = 0
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 600):
    L = rng.choice([3, 5, 9, 15, 21, 27, 45, 105])
    k = rng.choice([1, 2, 3, 4])
    n = (1 << k) * L
    m = rng.randint(4, 12)
    # structured: few classes modulo the primes, so that there are bad signings
    base = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4]))]
    ds = rc.divisors(n)
    B = [(rng.choice(base) + rng.choice([0, 0, n // rng.choice(ds)])) % n for _ in range(m)]
    chi = sum(1 << j for j, b in enumerate(B) if b & 1)
    if chi in (0, (1 << m) - 1):
        continue
    Bo = [b % L for b in B]
    Ae = {}
    for e in rc.divisors(L):
        s = rc.bad_at(Bo, e)
        if len(s):
            Ae[e] = set(int(x) for x in s)
    A = set().union(*Ae.values()) if Ae else set()
    ovl = sum(1 for e in A if (e ^ chi) in A)
    W = set()
    for e, s in Ae.items():
        W |= {x for x in s if (x ^ chi) in s}
    X = ovl - len(W)
    total = rc.count(B, n)[0]
    tests += 1
    if A:
        nontrivial += 1
    if total > 2 * len(A) - X:
        viol += 1
        print("VIOLATION", n, B, total, len(A), X)
    if k == 1 and total != 2 * len(A) - ovl:
        viol += 1
        print("VIOLATION of the formula for twice an odd modulus", n, B, total, len(A), ovl)
    if total == 2 * len(A) - X and X > 0:
        tight += 1
print(f"multisets tested {tests}, with bad signings modulo the odd part {nontrivial}, violations {viol}, bound attained with X > 0: {tight}")
