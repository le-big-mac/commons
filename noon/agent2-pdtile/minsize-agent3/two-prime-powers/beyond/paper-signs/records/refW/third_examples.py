# Recount the four examples of section 6 (fourth version) by all signings, in exact integer arithmetic:
# a signing is bad on Z_n if for some d | n the cyclotomic polynomial Phi_d divides sum eps_b X^b (tested by exact division).
import itertools
def polydivmod(a, b):          # integer coefficient lists, lowest degree first; b monic
    a = a[:]
    q = [0]*max(1, len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i+j] -= c*bj
    r = a[:len(b)-1]
    return q, r
def cyclotomic(d, cache={}):
    if d in cache: return cache[d]
    p = [-1] + [0]*(d-1) + [1]       # X^d - 1
    for c in range(1, d):
        if d % c == 0:
            p, r = polydivmod(p, cyclotomic(c))
            assert not any(r)
    cache[d] = p
    return p
def count_bad(B, n):
    divs = [d for d in range(1, n+1) if n % d == 0]
    bad = 0
    for eps in itertools.product((1, -1), repeat=len(B)):
        coeff = [0]*n
        for e, b in zip(eps, B):
            coeff[b % n] += e
        isbad = False
        for d in divs:
            phi = cyclotomic(d)
            if len(coeff) >= len(phi):
                _, r = polydivmod(coeff, phi)
            else:
                r = coeff
            if not any(r):
                isbad = True; break
        bad += isbad
    return bad, 2**len(B)
assert cyclotomic(15) == [1, -1, 0, 1, -1, 1, 0, -1, 1]
for B, n in [([0,1,2,3,9], 15), ([0,1,2,3,9], 30), ([0,0,1,1,2,2], 3), ([0,0,1,2,2,4], 6),
             ([0,0,0,1], 2), ([0,1,2], 3), ([0,1,2], 12), ([0,0], 3), ([0,1], 3), ([0,0,0,0], 3)]:
    print(B, 'on Z_%d:' % n, '%d bad of %d' % count_bad(B, n))
# full support with one minus sign: good for every n except 2
for n in range(1, 31):
    for j in range(n):
        B = list(range(n)); eps = [1]*n; eps[j] = -1
        coeff = [0]*n
        for e, b in zip(eps, B): coeff[b] += e
        isbad = any(not any(polydivmod(coeff, cyclotomic(d))[1]) if n >= len(cyclotomic(d)) else not any(coeff) for d in range(1, n+1) if n % d == 0)
        if isbad: print('full support, one minus sign at', j, 'is BAD on Z_%d' % n)
print('full support with one minus sign tried for n = 1..30, every position')
