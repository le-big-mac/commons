"""SQ = 1/2 + prod_{p>=5}(1+f_p) - 1 - (1/2) sum_{5<=p<q} f_p f_q, enclosed (own recomputation; Road C has the same ends).
Primes up to P = 97 exactly; T = sum_{p>P} f_p <= (4/3) 2^-P.  Upper end: X_P (1+2T) (e^T - 1 <= 2T) and e_2 >= e_2(P).
Lower end: X >= X_P and e_2 <= e_2(P) + A5*T + T^2/2 <= e_2(P) + 2*A5*T + T^2 with A5 < 1/6."""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import sys
sys.argv = sys.argv[:1]
from num2 import K
getcontext().prec = 50
def dec(x, n=24): return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -n))
P = 97; ps = [p for p in range(5, P + 1) if all(p % d for d in range(2, int(p**0.5) + 1))]
X = Fr(1); s1 = Fr(0); e2 = Fr(0)
for p in ps:
    fp = Fr(1, 2**(p - 2)); e2 += fp * s1; s1 += fp; X *= 1 + fp
T = Fr(4, 3) / 2**P
lo = Fr(1, 2) + X - 1 - (e2 + 2 * Fr(1, 6) * T + T * T) / 2; hi = Fr(1, 2) + X * (1 + 2 * T) - 1 - e2 / 2
print("SQ between", dec(lo, 26), "and", dec(hi, 26))
k23 = K((3, 5, 7, 11, 13, 17, 19, 23)); print("K_fam(3,...,23) =", k23, "=", dec(k23, 26), "(a lower bound for c*)")
G7 = Fr(350156715564427853, 9671406556917033397649408); G6 = Fr(166934622757, 4611686018427387904)
print("SQ - G(S_7) <", dec(hi - G7, 24), "; SQ - G(S_6) <", dec(hi - G6, 24))
print("(SQ - G(S_7)) - K_fam(3,...,23) <", dec(hi - G7 - k23, 24))
