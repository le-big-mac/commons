"""agent3, 30 November 2026.  At which divisors of a squarefree modulus is the signing with every sign + bad?  A test modulo
two primes, as in least21.py.  usage: allplus21.py L b1,...,bm"""
import sys
L = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
def is_prime(n):
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return n > 1
fac = [p for p in range(3, 100, 2) if L % p == 0 and is_prime(p)]
PR = []; k = 400
while len(PR) < 2:
    k += 1
    if is_prime(k * L + 1): PR.append(k * L + 1)
DIV = [1]
for p in fac: DIV = DIV + [d * p for d in DIV]
bad = []
for d in sorted(DIV):
    ok = True
    for P in PR:
        g = 1
        if d > 1:
            for a in range(2, 1000):
                g = pow(a, (P - 1) // d, P)
                if all(pow(g, d // q, P) != 1 for q in fac if d % q == 0): break
        if sum(pow(g, b % d, P) for b in B) % P: ok = False
    if ok: bad.append(d)
print('the signing with every sign + is bad at the divisors:', bad, [tuple(p for p in fac if d % p == 0) for d in bad])
