from fractions import Fraction as Fr
from math import comb
def primes_upto(n):
    return [p for p in range(2, n+1) if all(p % q for q in range(2, int(p**0.5)+1))]
def a(u):
    r = 1
    for p in primes_upto(2*u+1):
        if p >= 3: r *= 1 + (2*u)//(p-1)
    return r
def b(u):
    r = 1
    for p in primes_upto(2*u+1):
        if p >= 5: r *= 1 + (2*u)//(p-1)
    return r
def mu(t):
    best = 0
    for p in primes_upto(t):
        v = 0
        while t % p == 0: t //= p; v += 1
        if v: best = max(best, (p-1)*v)
    return best
print("a:", [a(u) for u in range(20)])
print("b:", [b(u) for u in range(20)])
# check b(u) against enumeration for small u
for u in range(0, 6):
    cnt = sum(1 for t in range(1, 200000) if t % 2 and t % 3 and mu_ok(t, u)) if False else None
# brute enumeration of t prime to 6 with mu(t) <= 2u (t bounded: all prime factors <= 2u+1, exponents bounded)
def enum(u, primes):
    res = [1]
    for p in primes:
        vmax = (2*u)//(p-1)
        res = [t * p**v for t in res for v in range(vmax+1)]
    return res
for u in range(0, 8):
    ts = enum(u, [p for p in primes_upto(2*u+1) if p >= 5])
    assert len(ts) == b(u) and all(mu(t) <= 2*u for t in ts) and len(set(ts)) == len(ts)
print("enumeration agrees with b(u) for u<8")
print("a(u)^2 <= 8^u for u<20:", all(a(u)**2 <= 8**u for u in range(20)))
print("a(u)^2 <= 8^u for u<400:", all(a(u)**2 <= 8**u for u in range(400)))
def W6(U): return sum(Fr(b(u) - b(u-1), 4**u) for u in range(1, U+1))
w19 = W6(19)
print("W6(19) =", w19, float(w19))
tail19 = Fr(5,2) * Fr(5,7)**19
print("tail19 =", float(tail19), "sum", float(w19 + tail19), w19 + tail19 < Fr(1,8))
w40 = W6(40); tail40 = Fr(5,2)*Fr(5,7)**40
print("W6(40) =", float(w40), "tail40", float(tail40), float(w40+tail40), w40 + tail40 < Fr(118569, 1000000))
print("W6(30)", float(W6(30)), "W6(60)", float(W6(60)))
# layer differences
print("b(u)-b(u-1):", [b(u)-b(u-1) for u in range(1, 20)])
# p_m
def N3(m): return sum(comb(m, j) for j in range(m+1) if (m - 2*j) % 3 == 0)
for m in range(0, 12):
    assert 3*N3(m) == 2**m + 2*(-1)**m
    print(m, N3(m), Fr(N3(m), 2**m), end=" | ")
print()
# prime count bound: 2*pi(u) <= 3*(u - u//2) for u >= 20
def pi_odd(u): return sum(1 for p in primes_upto(2*u+1) if p >= 3)
print("prime count ok for 20<=u<2000:", all(2*pi_odd(u) <= 3*(u - u//2) for u in range(20, 2000)))
print("fails below 20 at:", [u for u in range(0, 20) if 2*pi_odd(u) > 3*(u - u//2)])
print(float(2*w19), float(Fr(5,16) - 2*(w19+tail19)), float(Fr(5,16)-Fr(1,4)))
