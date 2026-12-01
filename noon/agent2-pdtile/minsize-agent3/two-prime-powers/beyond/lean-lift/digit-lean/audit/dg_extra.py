# Audit extras: (1) the owner's four planted cases with my own counter; (2) the third statement with larger m (powers
# of two among them) and larger d; (3) the first statement with the residues of a ZMod-like reduction: e % n for d | n.
import random
from math import gcd
from dg_lib import four_terms, bad_vec, lean_div, divisors

print('(1) planted cases of test_digit.py, counted by my program (T1, T2, T3, T4):')
for e, K, nn, digit in (([9, 0, 0, 2, 10, 10, 8, 0], 1, 3, 0), ([9, 0, 0, 2, 10, 10, 8, 0], 1, 3, 1),
                        ([276, 38, 258, 6, 64, 37, 276, 200], 2, 9, 1), ([276, 38, 258, 6, 64, 37, 276, 200], 2, 9, 0)):
    T1, T3, o = four_terms(e, K, nn, [digit])
    T2, T4 = o[digit]
    hc = len(set(a % 2 ** digit for a in e)) == 1
    print('   ', e, 'K', K, "n'", nn, 'digit', digit, (T1, T2, T3, T4), 'holds' if T1 + T2 <= 2 * T3 + T4 else 'FAILS',
          '; hypothesis hc', 'holds' if hc else 'does not hold')

rng = random.Random(31)
checks = fails = sign = 0
va = vb = 0
by_m = {}
for _ in range(1500):
    m = rng.randrange(0, 8)
    e = [rng.randrange(rng.choice([4, 12, 40])) for _ in range(m)]
    for _ in range(30):
        mm = rng.choice([16, 32, 64, 128, 13, 14, 15, 18, 20, 24, 30, 36, 45, 60, 100])
        d = rng.randrange(1, 201)
        lhs = bad_vec([mm * a for a in e], d)
        rhs = bad_vec(e, lean_div(d, gcd(d, mm)))
        checks += 1
        sign += 1 << m
        by_m[mm] = by_m.get(mm, 0) + 1
        if not (lhs == rhs).all():
            fails += 1
        if not (lhs == bad_vec(e, d)).all():
            va += 1
        if not (lhs == bad_vec(e, lean_div(d, mm))).all():
            vb += 1
print('(2) third statement, m in {16, 32, 64, 128, 13, 14, 15, 18, 20, 24, 30, 36, 45, 60, 100}, d = 1..200, seed 31:')
print('    checks (family, m, d) %d ; signing checks %d ; FAILS %d ; variant "d" fails %d ; variant "d / m" fails %d'
      % (checks, sign, fails, va, vb))
print('    checks by m:', sorted(by_m.items()))

rng = random.Random(32)
checks = fails = sign = 0
for _ in range(3000):
    m = rng.randrange(0, 8)
    n = rng.choice([6, 12, 20, 24, 30, 36, 45, 48, 60, 84, 105, 120])
    e = [rng.randrange(6 * n) for _ in range(m)]
    red = [a % n for a in e]
    for d in divisors(n):
        checks += 1
        sign += 1 << m
        if not (bad_vec(e, d) == bad_vec(red, d)).all():
            fails += 1
print('(3) first statement as it will be used: exponents below 6n against their residues modulo n, every d | n, seed 32:')
print('    checks (family, d) %d ; signing checks %d ; FAILS %d' % (checks, sign, fails))
