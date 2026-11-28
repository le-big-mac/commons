# Numbers for the section "Odd moduli": a(u), W_U, the tails, the six small cases, the weighted sum.
from fractions import Fraction as Fr
from math import comb

def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i in range(n+1) if s[i]]

P = [p for p in primes_upto(2000) if p != 2]

def a(u):
    r = 1
    for p in P:
        if p > 2*u+1: break
        r *= 1 + (2*u)//(p-1)
    return r

def mu(t):
    m = 0; x = t; p = 2
    while p*p <= x:
        if x % p == 0:
            v = 0
            while x % p == 0: x //= p; v += 1
            m = max(m, (p-1)*v)
        p += 1
    if x > 1: m = max(m, x-1)
    return m

# 1. brute-force check of the count for u <= 5
for u in range(0, 6):
    bound = 1
    for p in P:
        if p > 2*u+1: break
        bound *= p**((2*u)//(p-1))
    cnt = sum(1 for t in range(1, bound+1, 2) if mu(t) <= 2*u)
    # beyond 'bound' no t can have mu <= 2u (t would have to divide bound)
    print("u", u, "a(u)", a(u), "brute", cnt, "largest t", bound)
    assert cnt == a(u)

A = [a(u) for u in range(0, 81)]
print("a(0..40):", A[:41])

def W(U): return sum(Fr(A[u]-A[u-1], 4**u) for u in range(1, U+1))
def w(u): return Fr(2*u+5, 2*4**u)
def Ww(U): return sum((A[u]-A[u-1])*w(u) for u in range(1, U+1))
def F(u): return (Fr(5*u, 2)+15)*Fr(5, 7)**u
def T(U): return Fr(5, 2)*Fr(5, 7)**U

for U in [0,1,2,3,4,5,6]:
    print("W_%d ="%U, W(U), float(W(U)))
for U in [19, 40, 60, 80]:
    print("W_%d ="%U, W(U), "=", float(W(U)), " num over 4^U:", W(U)*4**U, " tail", float(T(U)), " upper", float(W(U)+T(U)))
print("tail19 exact", T(19), 5**20, 2*7**19)
print("W_19 + tail < 1747/2048 ?", W(19)+T(19) < Fr(1747, 2048), float(W(19)+T(19)), float(Fr(1747,2048)))
print("1+1/16-429/2048 =", 1+Fr(1,16)-Fr(429,2048))

# a(u)^2 <= 8^u
worst = max((Fr(A[u]**2, 8**u), u) for u in range(0, 81))
print("max a(u)^2/8^u for u<=80:", float(worst[0]), "at u =", worst[1])
for u in range(0, 20):
    print(u, A[u], A[u]**2, 8**u, A[u]**2 <= 8**u, float(Fr(A[u]**2, 8**u)))
assert all(A[u]**2 <= 8**u for u in range(0, 81))
# a(u) <= (20/7)^u
assert all(Fr(A[u]) <= Fr(20,7)**u for u in range(0, 81))
# count of primes: pi'(2u+1) <= (2u+4)/3 ; 2 pi' <= 3*ceil(u/2) for u >= 16
allp = primes_upto(5000)
def pio(y): return sum(1 for p in allp if 3 <= p <= y)
for u in range(1, 2000):
    assert 3*pio(2*u+1) <= 2*u+4, u
    if u >= 16: assert 2*pio(2*u+1) <= 3*(u - u//2), u
print("first u from which 2pi'(2u+1) <= 3*ceil(u/2) always:", max(u for u in range(1,2000) if 2*pio(2*u+1) > 3*(u-u//2))+1)
# halving
for u in range(0, 300):
    for k in range(1, 300):
        assert 1 + u//k <= 2*(1 + (u//2)//k)

# small cases
c = lambda m: Fr(comb(m, m//2), 2**m)
for m in [2,4,6,8,10,12]:
    s = c(m) + W((m-2)//2)
    print("m", m, "c_m", c(m), "W", W((m-2)//2), "sum", s, "good >=", 1-s)
print("c_14", c(14), [float(c(2*k)) for k in range(7, 12)])
assert all(c(2*k+2) < c(2*k) for k in range(1, 500))
assert all(comb(2*k, k)**2*(2*k+1) <= 16**k for k in range(0, 500))
# even m >= 14
print("301/2048", Fr(429,2048)-Fr(1,16), float(Fr(301,2048)))
print("1747/2048 - W_19 - tail19", float(Fr(1747,2048)-W(19)-T(19)))
print("1747/2048 - (W_40 + tail40)", float(Fr(1747,2048)-W(40)-T(40)))
print("1 - (W_40+tail40)", float(1-W(40)-T(40)), " 1 - W_19 - tail19", float(1-W(19)-T(19)))
# m=14 without the sharper count
print("c_14 + W_6 =", c(14)+W(6), float(c(14)+W(6)))
for m in range(14, 30, 2):
    print(m, float(c(m)+W((m-2)//2)), float(c(m)+W((m-2)//2)-Fr(1,16)))

# weighted
for U in [1,2,3,5,19,40,60,80]:
    print("Ww_%d ="%U, Ww(U), float(Ww(U)), "F(U)", float(F(U)), "upper", float(Ww(U)+F(U)))
print("F(19) exact", F(19))
print("Ww_19 + F(19) < 5 ?", Ww(19)+F(19) < 5)
# F step identity
for u in range(1, 60):
    assert F(u-1)-F(u) == Fr(2*u+5, 2)*Fr(5,7)**u
