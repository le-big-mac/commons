# Second check: decimals to print, the hand check a(u) <= 2^floor(3u/2), comparison with the fractions of the text.
import sys
sys.path.insert(0, '/home/agent3/paper2/port2')
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 40
import nums as N  # reruns the first checks (prints them again)
print("=======")
A = N.A
def dec(fr, k=14):
    return str((Decimal(fr.numerator)/Decimal(fr.denominator)))[:k+2]
for u in range(0, 20):
    assert A[u] <= 2**((3*u)//2), u
    print(u, A[u], 2**((3*u)//2))
print("W_20", N.W(20), dec(N.W(20)), " text: 7253932573/8589934592", N.W(20) == Fr(7253932573, 8589934592))
print("W_30", N.W(30), dec(N.W(30)), " text: 7428069951793/8796093022208", N.W(30) == Fr(7428069951793, 8796093022208))
print("W_19", N.W(19), dec(N.W(19)))
print("T19", N.T(19), dec(N.T(19)))
print("W_19+T19", dec(N.W(19)+N.T(19)), " 1747/2048", dec(Fr(1747,2048)))
print("W_40", N.W(40), dec(N.W(40)), "den=2^67?", N.W(40).denominator == 2**67)
print("T40", dec(N.T(40), 20), " upper", dec(N.W(40)+N.T(40)))
print("V_19", N.Ww(19), dec(N.Ww(19)), " F19", N.F(19), dec(N.F(19)), " sum", dec(N.Ww(19)+N.F(19)))
print("V_40", N.Ww(40), dec(N.Ww(40)), "den=2^68?", N.Ww(40).denominator == 2**68, " F40", dec(N.F(40), 20), " upper", dec(N.Ww(40)+N.F(40)))
print("1-upperW40", dec(1-N.W(40)-N.T(40)), " 1747/2048-upperW40", dec(Fr(1747,2048)-N.W(40)-N.T(40)))
print("5^20", 5**20, "7^19", 7**19, "5^22", 5**22, 2*7**19)
# the six small cases again, and c_14
from math import comb
print(comb(14,7), 2**14, Fr(comb(14,7), 2**14))
# sixteen(M+1) <= (M+5)^2
assert all(16*(M+1) <= (M+5)**2 for M in range(0, 1000))
