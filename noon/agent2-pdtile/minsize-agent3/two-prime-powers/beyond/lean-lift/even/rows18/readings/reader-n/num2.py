# Reader's second look: the arithmetic of the bound below 1/sqrt(18), in integers.
from fractions import Fraction
from math import isqrt
a = 14401 ** 2 * 18
b = 65536 ** 2
print("14401^2 * 18 =", a, "; 65536^2 =", b, "; less:", a < b)
print("15446^2 * 18 =", 15446 ** 2 * 18, "<", b, ":", 15446 ** 2 * 18 < b, "; 15447^2 * 18 =", 15447 ** 2 * 18, ">", b, ":", 15447 ** 2 * 18 > b)
print("floor(65536 / sqrt(18)) =", isqrt(b // 18), "; check", isqrt(b // 18) ** 2 * 18 <= b < (isqrt(b // 18) + 1) ** 2 * 18)
print("7609/32768 < 1/4:", Fraction(7609, 32768) < Fraction(1, 4), "; 14401/65536 as a decimal:", float(Fraction(14401, 65536)), "; 1/sqrt(18) =", 18 ** -0.5, "; 1/5 =", 0.2)
print("4*572 =", 4 * 572, "; 6006 + 4*572 + 680 =", 6006 + 4 * 572 + 680, "; 136 + 544 =", 136 + 544, "; 136 + 32 + 512 =", 136 + 32 + 512, "; 4*(572+8) =", 4 * (572 + 8))
print("115208/262144 =", Fraction(115208, 262144), "; 378 + 378 =", 378 + 378, "; 3+3+2+2 =", 3 + 3 + 2 + 2)
