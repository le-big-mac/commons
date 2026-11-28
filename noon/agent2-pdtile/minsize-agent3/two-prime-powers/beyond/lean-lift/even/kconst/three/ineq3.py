"""The finite part of the proof of Theorem 1 (p = 3), in exact fractions.

For even n1, n2 >= 0:
  e(n1, n2)  = sum over w != 0 of P_n1(w) P_n2(w)          (P_n(w) = C(n, (n+w)/2)/2^n)
  c_n        = P_n(0),  h_n = min(1/4, c_n)
  xi(n)      = 0 (n <= 4), 1/32 (n = 6, 8), 309/8192 (n >= 10)      [Theorem B of quarter/one/result.md]
  Phi(n1,n2) = e + a (c1 c2 + xi1 xi2) + (1 + a) (max(h1 xi2 + xi1 c2, c1 xi2 + xi1 h2) + xi1 xi2),   a = 1/6.
Checked: Phi(n1, n2) <= 1/6 for all even 0 <= n1 <= n2 <= N; equality cases are printed.
Also printed: the same maximum WITHOUT the level-matching improvement (h replaced by c), to show where it is needed.
usage: ineq3.py N
"""
import sys
from fractions import Fraction as F
from math import comb


def P(n, w):
    if (n + w) % 2 or abs(w) > n:
        return F(0)
    return F(comb(n, (n + w) // 2), 2 ** n)


def c(n):
    return P(n, 0)


def e(n1, n2):
    return sum(P(n1, w) * P(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)


def xi(n):
    if n <= 4:
        return F(0)
    if n <= 8:
        return F(1, 32)
    return F(309, 8192)


def Phi(n1, n2, a, improved=True):
    c1, c2, x1, x2 = c(n1), c(n2), xi(n1), xi(n2)
    h1 = min(F(1, 4), c1) if improved else c1
    h2 = min(F(1, 4), c2) if improved else c2
    return e(n1, n2) + a * (c1 * c2 + x1 * x2) + (1 + a) * (max(h1 * x2 + x1 * c2, c1 * x2 + x1 * h2) + x1 * x2)


if __name__ == '__main__':
    N = int(sys.argv[1])
    a = F(1, 6)
    rows = []
    bad = []
    for n1 in range(0, N + 1, 2):
        for n2 in range(n1, N + 1, 2):
            v = Phi(n1, n2, a)
            rows.append((v, n1, n2))
            if v > a:
                bad.append((n1, n2, v))
    rows.sort(reverse=True)
    print(f"pairs of even sizes 0 <= n1 <= n2 <= {N}: {len(rows)}")
    print("violations of Phi <= 1/6:", bad)
    print("equality:", [(n1, n2) for v, n1, n2 in rows if v == a])
    print("largest values of Phi (n1, n2, Phi, 1/6 - Phi):")
    for v, n1, n2 in rows[:12]:
        print(f"  ({n1},{n2})  {v} = {float(v):.6f}   room {float(a - v):.6f}")
    rows2 = sorted(((Phi(n1, n2, a, False), n1, n2) for n1 in range(0, N + 1, 2) for n2 in range(n1, N + 1, 2)), reverse=True)
    print("without the level-matching improvement (h = c): pairs above 1/6:",
          [(n1, n2, str(v), round(float(v), 6)) for v, n1, n2 in rows2 if v > a])
    # the other cases of the proof (trivial bounds), printed for the record
    print("OO (I): (7/6)(1/3)^2 =", F(7, 6) * F(1, 9), "< 1/6;  OO (II): c_6 + (1/2)(1/9) =", c(6) + F(1, 18), "< 1/2")
    print("EO (I): (1/2)(1/3) =", F(1, 6), "<= 1/6;  EO (II): (7/6)(1/3) =", F(7, 18), "< 1/2")
    # P(S_n = 0 mod 3) = (1 + 2 (-1/2)^n)/3
    for n in range(0, 41):
        direct = sum(P(n, w) for w in range(-n, n + 1) if w % 3 == 0)
        assert direct == (1 + 2 * F(-1, 2) ** n) / 3
    print("P(S_n = 0 mod 3) = (1 + 2(-1/2)^n)/3 checked for n <= 40")
    # how much of the quoted theorem is needed: the same table with xi(8) = 309/8192 in place of 1/32
    _xi = xi

    def xi(n):                                         # noqa: F811
        return F(0) if n <= 4 else (F(1, 32) if n == 6 else F(309, 8192))
    globals()['xi'] = xi
    rows3 = sorted(((Phi(n1, n2, a), n1, n2) for n1 in range(0, N + 1, 2) for n2 in range(n1, N + 1, 2)), reverse=True)
    print("with xi(6) = 1/32 and xi(n) = 309/8192 for every even n >= 8: violations:", [(n1, n2) for v, n1, n2 in rows3 if v > a],
          " largest below 1/6:", [(n1, n2, str(v), round(float(v), 6)) for v, n1, n2 in rows3 if v < a][:4])
