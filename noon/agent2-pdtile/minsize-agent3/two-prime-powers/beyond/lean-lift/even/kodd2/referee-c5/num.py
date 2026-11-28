# The numbers of Statement C5, in exact fractions with a proved tail.
# f_p = 2^-(p-2).  X = prod_{p>=5 prime} (1+f_p),  e2 = sum_{5<=p<q} f_p f_q.
# Tail: T_P := sum_{p>P} f_p <= sum_{odd n>=P+2} 2^-(n-2) = (4/3) 2^-P   (P odd).
#   X_P <= X <= X_P * exp(T_P) <= X_P * (1 + 2 T_P)          (e^t <= 1+2t for 0<=t<=1)
#   e2_P <= e2 <= e2_P + A * T_P + T_P^2/2,  A := sum_{5<=p<=P} f_p   (pairs with one or two primes > P)
from fractions import Fraction as F
from math import comb
import sys

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def dec(x, nd=24, up=False):
    # decimal string of a Fraction rounded down (or up), exact integer arithmetic
    s = x * 10 ** nd
    fl = s.numerator // s.denominator
    if up and s.denominator != 1:
        fl += 1
    st = str(abs(fl)).rjust(nd + 1, '0')
    return ('-' if fl < 0 else '') + st[:-nd] + '.' + st[-nd:]

def c(n):
    return F(comb(n, n // 2), 2 ** n)

for P in (31, 61, 73):
    ps = [p for p in primes_upto(P) if p >= 5]
    f = {p: F(1, 2 ** (p - 2)) for p in ps}
    XP = F(1)
    for p in ps:
        XP *= 1 + f[p]
    A = sum(f.values())
    e2P = (A * A - sum(v * v for v in f.values())) / 2
    T = F(4, 3) / 2 ** P
    Xlo, Xhi = XP, XP * (1 + 2 * T)
    e2lo, e2hi = e2P, e2P + A * T + T * T / 2
    print(f"--- primes 5..{P} ({len(ps)} primes), tail T <= (4/3) 2^-{P} = {float(T):.3e}")
    print(" X in [", dec(Xlo), ",", dec(Xhi, up=True), "]")
    print(" X < 1.163035 :", Xhi < F(1163035, 10 ** 6))
    print(" e2 in [", dec(e2lo), ",", dec(e2hi, up=True), "]")
    b = {}
    b['S1n: c4 + 3/2 (X-1)'] = (c(4) + F(3, 2) * (Xlo - 1), c(4) + F(3, 2) * (Xhi - 1), F(619553, 10 ** 6))
    b['OO : c6 + 3/2 (X-1)'] = (c(6) + F(3, 2) * (Xlo - 1), c(6) + F(3, 2) * (Xhi - 1), F(557053, 10 ** 6))
    b['t3=0:     3/2 (X-1)'] = (F(3, 2) * (Xlo - 1), F(3, 2) * (Xhi - 1), F(244553, 10 ** 6))
    b['3 !| L:       X - 1'] = (Xlo - 1, Xhi - 1, F(163035, 10 ** 6))
    for k, (lo, hi, claim) in b.items():
        print(f" {k} in [ {dec(lo, 12)} , {dec(hi, 12, up=True)} ]  claimed < {float(claim)} : {hi < claim}"
              f"  (also >= claim - 1e-6 : {lo >= claim - F(1, 10**6)})")
    # room in (c): U(L') - 3/8 - (3/2)(X_L - 1) = 1/8 - (X_L - 1)/2 - e2/2, decreasing as primes are added
    room_lo = F(1, 8) - (Xhi - 1) / 2 - e2hi / 2
    room_hi = F(1, 8) - (Xlo - 1) / 2 - e2lo / 2
    print(" room (c), all primes >= 5, in [", dec(room_lo, 12), ",", dec(room_hi, 12, up=True), "]  > 0.0413 :", room_lo > F(413, 10 ** 4),
          " > 0.041335 :", room_lo > F(41335, 10 ** 6))
    # U_infinity enclosure and the threshold of C4
    Ulo = F(1, 2) + Xlo - 1 - e2hi / 2
    Uhi = F(1, 2) + Xhi - 1 - e2lo / 2
    print(" U_inf in [", dec(Ulo, 20), ",", dec(Uhi, 20, up=True), "]")
    print(" U_inf - 2^-23 > 0.619553 :", Ulo - F(1, 2 ** 23) > F(619553, 10 ** 6), "   U_inf - 2^-23 >=", dec(Ulo - F(1, 2 ** 23), 12))
    print(" U_inf - f_5/4 (=1/32) > 0.619553 :", Ulo - F(1, 32) > F(619553, 10 ** 6), "   value >=", dec(Ulo - F(1, 32), 12))

print("--- c_n: c2, c4, c6, c8 =", c(2), c(4), c(6), c(8), "; decreasing along even n up to 400:",
      all(c(n + 2) < c(n) for n in range(2, 400, 2)))
print("--- the referee's rounded numbers 0.6196 0.5571 0.2446 0.1631 are upper bounds:",
      "see the intervals above (0.619553<0.6196, 0.557053<0.5571, 0.244553<0.2446, 0.163035<0.1631)")
# U(L') for the moduli named in C5 (c)
def U(ps):
    f = [F(1, 2 ** (p - 2)) for p in ps]
    X = F(1)
    for v in f:
        X *= 1 + v
    e2 = (sum(f) ** 2 - sum(v * v for v in f)) / 2
    return F(1, 2) + X - 1 - e2 / 2, X, e2
for ps in ([], [5], [7], [11], [13], [5, 7], [5, 11], [5, 13], [5, 7, 11], [5, 7, 13], [5, 11, 13], [5, 7, 11, 13]):
    u, X, e2 = U(ps)
    room = u - F(3, 8) - F(3, 2) * (X - 1)
    L = 3
    for p in ps:
        L *= p
    print(f" L=3*{ps} = {L}: U = {u} = {float(u):.10f}; U - (3/8 + 3/2 (X-1)) = {room} = {float(room):.6f}")
