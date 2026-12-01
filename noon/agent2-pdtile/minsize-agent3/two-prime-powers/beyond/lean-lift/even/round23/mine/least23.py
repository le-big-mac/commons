"""agent3, 30 November 2026.  For a multiset B on a squarefree odd modulus L: the classes of B modulo each prime of L, and
the number of bad signings by the LEAST divisor at which a signing is bad.  Vanishing at the primitive d-th roots of unity
is TESTED modulo two primes P = 1 mod L (the signed sum of g^b, g of order d modulo P, is 0 modulo both), so this is a
test and not a count from the definition; the total is compared with the count given on the command line.
Half of the signings (first sign +), doubled; the sums by two halves of the elements.
usage: least21.py L WANT b1,b2,...,bm"""
import sys
import numpy as np
L = int(sys.argv[1]); WANT = int(sys.argv[2]); B = [int(x) for x in sys.argv[3].split(',')]; m = len(B)
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
fac = [p for p in range(3, 100, 2) if L % p == 0 and is_prime(p)]
x = 1
for p in fac: x *= p
assert x == L, 'the modulus must be squarefree with primes below 100'
PR = []; k = 400
while len(PR) < 2:
    k += 1
    if is_prime(k * L + 1): PR.append(k * L + 1)
def elt(P, d):
    for a in range(2, 1000):
        g = pow(a, (P - 1) // d, P)
        if all(pow(g, d // q, P) != 1 for q in fac if d % q == 0): return g
    raise SystemExit('no element of order %d modulo %d' % (d, P))
DIV = sorted(d for d in range(1, L + 1) if L % d == 0) if L < 10 ** 5 else None
if DIV is None:
    DIV = [1]
    for p in fac: DIV = DIV + [d * p for d in DIV]
    DIV.sort()
for p in fac:
    cl = {}
    for b in B: cl[b % p] = cl.get(b % p, 0) + 1
    print('classes modulo %d: %s' % (p, sorted(cl.values(), reverse=True)))
h1 = (m - 1) // 2; first = B[1:1 + h1]; second = B[1 + h1:]          # B[0] has the sign +
def half_sums(vals, P):
    s = np.zeros(1, dtype=np.int64)
    for v in vals: s = np.concatenate([(s + v) % P, (s - v) % P])
    return s
least = np.zeros((1 << len(first), 1 << len(second)), dtype=np.int32)      # 0: not bad so far
for d in DIV:
    ok = None
    for P in PR:
        g = elt(P, d) if d > 1 else 1
        v = [pow(g, b % d, P) for b in B]
        a = (half_sums(first, P) if False else half_sums([v[i] for i in range(1, 1 + h1)], P) + v[0]) % P
        c = half_sums([v[i] for i in range(1 + h1, m)], P)
        z = ((a[:, None] + c[None, :]) % P) == 0
        ok = z if ok is None else (ok & z)
    new = ok & (least == 0)
    least[new] = d
    n = int(new.sum())
    if n: print('bad first at %d: %d' % (d, 2 * n), flush=True)
tot = 2 * int((least > 0).sum())
print('bad signings in all: %d of %d (%s the count given, %d); primes of the test: %s' % (tot, 2 ** m, 'EQUAL to' if tot == WANT else 'NOT', WANT, PR))
