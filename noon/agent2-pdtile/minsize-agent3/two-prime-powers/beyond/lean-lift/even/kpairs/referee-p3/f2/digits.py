from fractions import Fraction as Fr
from p3check import NO3, R1S, R1A, REST
from mytable import U1S, FLOOR
def d(x, n=15):
    q = 10**n; v = x * q; k = v.numerator // v.denominator
    return f"{k / q:.{n}f}" if False else (str(k).rjust(n + 1, '0')[:-n] + '.' + str(k).rjust(n + 1, '0')[-n:] + ('…' if Fr(k) != v else ''))
for nm, x in (("NO3", NO3), ("R1S", R1S), ("R1A", R1A), ("REST", REST), ("T3S", R1S + REST), ("T3A", R1A + REST), ("NO3+REST", NO3 + REST),
              ("NO3+R1A+REST", NO3 + R1A + REST), ("U_1*", U1S), ("(4/3)(1/8+T3S)", Fr(4, 3) * (Fr(1, 8) + R1S + REST)),
              ("1/8+T3S+0.176773/4", Fr(1, 8) + R1S + REST + FLOOR / 4), ("R1S*4 - NO3", 4 * R1S - NO3),
              ("s=0.014671: (4/3)(1/8+s+T3S)", Fr(4, 3) * (Fr(1, 8) + Fr(14671, 10**6) + R1S + REST)),
              ("s=0.0100", Fr(4, 3) * (Fr(1, 8) + Fr(1, 100) + R1S + REST)), ("s=0.0089", Fr(4, 3) * (Fr(1, 8) + Fr(89, 10**4) + R1S + REST)),
              ("s=0.008334", Fr(4, 3) * (Fr(1, 8) + Fr(8334, 10**6) + R1S + REST)),
              ("s threshold s/4 < T3S", 4 * (R1S + REST))):
    print(f"{nm:32s} {d(x)}")
