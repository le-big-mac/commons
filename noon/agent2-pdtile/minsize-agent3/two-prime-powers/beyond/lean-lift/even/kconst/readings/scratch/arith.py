from fractions import Fraction as F
from decimal import Decimal, getcontext
import re, sys
getcontext().prec = 40
pi = Decimal("3.14159265358979323846264338327950288419716939937510")
s2pi = (Decimal(2)/pi).sqrt()
spi2 = (pi/Decimal(2)).sqrt()
print("sqrt(pi/2) =", spi2)
print("sqrt(2/pi) =", s2pi)
for k in ["1.248953", "1.17736", "1.2375342", "1.47092", "1.267958", "1.1769746", "1.5916", "1.1736", "1.17697"]:
    print(k, "* sqrt(2/pi) =", Decimal(k)*s2pi)
lb = F(9876481, 8388608)
print("9876481/8388608 =", float(lb), " times sqrt(2/pi):", Decimal(lb.numerator)/Decimal(lb.denominator)*s2pi)
print("9645/8192 =", float(F(9645,8192)), " diff to 3rd text:", lb - F(9645,8192), "= 1/8388608?", lb - F(9645,8192) == F(1,8388608))
p3 = F(17,128)+F(17,512)+F(1,48)
print("17/128+17/512+1/48 =", p3, float(p3))
print("1+1/6+(0.267958-287/1536) =", float(1+F(1,6)+F(267958,1000000)-p3))
print("0.267958 - (sqrt(pi/2)-1) =", Decimal("0.267958")-(spi2-1))
print("margin: sqrt(pi/2)-1.248953 =", spi2-Decimal("1.248953"))
print("86549/131072 =", float(F(86549,131072)), "337/512 =", float(F(337,512)))
print("78764625/67108864 =", float(F(78764625,67108864)), "615799/524288 =", float(F(615799,524288)))
print("Lemma C k=1: 15:", F(1,2)*F(1,8), "21:", F(1,2)*F(1,32), "35:", F(1,8)*F(1,32), "105:", F(1,2)*F(1,8)*F(1,32))
print("false by: sqrt(2/pi)*1.23754 - 0.98741 =", Decimal("1.23754")*s2pi-Decimal("0.98741"))
print("beta small m vs 1/sqrt m:", [(m, b, m**-0.5) for m,b in [(2,0.5),(4,3/8),(6,11/32),(8,39/128)]])
print("4647 =", 3047+369+1228+3, " 3509 =", 1500+2009)
print("5*4^-(p-1) at p=5:", F(5, 4**4))
