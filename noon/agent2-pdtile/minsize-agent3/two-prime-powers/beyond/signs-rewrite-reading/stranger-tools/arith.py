# Arithmetic that the page alone allows (no enumeration of signings here).
from fractions import Fraction as F
from math import sqrt, pi, comb, gcd, lgamma, log, exp
print("2*1.56 =", 2*F(156,100), "=", float(2*F(156,100)))
s2p = sqrt(2/pi); sp2 = sqrt(pi/2)
print("sqrt(2/pi) = %.10f   sqrt(pi/2) = %.10f" % (s2p, sp2))
a = F(9876481, 8388608); b = F(86549, 131072)
print("9876481/8388608 = %.9f  (2^23 = %d)" % (float(a), 2**23))
print("86549/131072    = %.9f  (2^17 = %d)" % (float(b), 2**17))
print("even limit: lower %.6f  upper %.6f" % (float(a)*s2p, 1.248953*s2p))
print("odd  limit: lower %.6f  upper %.6f" % (float(b)*s2p, 1.0131*s2p))
print("margin sqrt(pi/2) - 1.248953 = %.6f" % (sp2 - 1.248953))
print("7/6 = %.6f ; 7/6*sqrt(2/pi) = %.6f ; 1.1767*sqrt(2/pi) = %.6f" % (7/6, 7/6*s2p, 1.1767*s2p))
print("127575 =", 3**6*5**2*7, " 1155 =", 3*5*7*11)
beta = {2:F(1,2), 3:F(1,4), 4:F(3,8), 5:F(1,4), 6:F(11,32), 7:F(7,32), 8:F(39,128)}
least = {3:F(1,2), 4:F(1,4), 5:F(1,2), 6:F(5,16), 7:F(9,16), 8:F(25,64)}
for m in sorted(beta):
    c = F(comb(m, m//2), 2**m)
    print("m=%d beta=%s=%.5f  1/sqrt(m)=%.5f  beta<1/sqrt(m): %s  beta^2*m=%s<1: %s  c_m=%s  beta/c_m=%.4f  beta*sqrt(m)=%.4f  1-2beta=%s%s" % (
        m, beta[m], float(beta[m]), 1/sqrt(m), float(beta[m]) < 1/sqrt(m), beta[m]**2*m, beta[m]**2*m < 1, c, float(beta[m]/c), float(beta[m])*sqrt(m),
        1-2*beta[m], ("  page's least share %s  equal: %s" % (least[m], least[m] == 1-2*beta[m])) if m in least else ""))
print("47/128 = %.6f ; 1-2*47/128 = %s ; 1/sqrt(10) = %.6f ; 1.56/sqrt(10) = %.6f" % (47/128, 1-2*F(47,128), 1/sqrt(10), 1.56/sqrt(10)))
print("even m >= 10 for which 47/128 < 1.56/sqrt(m):", [m for m in range(10, 60, 2) if 47/128 < 1.56/sqrt(m)])
print("47/128*sqrt(18) = %.5f" % (47/128*sqrt(18)))
print("odd m >= 3 for which 1/4 < 1/sqrt(m):", [m for m in range(3, 40, 2) if 0.25 < 1/sqrt(m)])
print("smallest m with 3.12/sqrt(m) < 1:", min(m for m in range(1, 100) if 3.12/sqrt(m) < 1),
      "; < 3/4:", min(m for m in range(1, 100) if 3.12/sqrt(m) < 0.75),
      "; odd m with < 1/2:", min(m for m in range(1, 100, 2) if 3.12/sqrt(m) < 0.5))
# c_m*sqrt(m) < sqrt(2/pi) < 0.8 for all m up to 10^6 (log-gamma), exact fractions up to 400
worst = 0.0
for m in range(1, 401):
    v = float(F(comb(m, m//2), 2**m))*sqrt(m)
    worst = max(worst, v)
print("max of c_m*sqrt(m), m<=400 (exact binomials): %.8f" % worst)
worst2 = 0.0
for m in range(401, 10**6+1, 1):
    h = m//2
    v = exp(lgamma(m+1) - lgamma(h+1) - lgamma(m-h+1) - m*log(2) + 0.5*log(m))
    worst2 = max(worst2, v)
print("max of c_m*sqrt(m), 400<m<=10^6 (lgamma): %.8f" % worst2)
print("2c_m <= 3/4 fails for m>=3 at:", [m for m in range(3, 400) if 2*F(comb(m, m//2), 2**m) > F(3,4)])
# equivalence in the status of statement 1
badn = 0; cnt = 0
for n in range(1, 2049):
    k2 = n & -n
    for c in range(n):
        order = n // gcd(n, c)
        cnt += 1
        if (order % 2 == 0) != (c % k2 != 0):
            badn += 1
print("equivalence 'order of c in Z_n even' <=> '2^k does not divide c': pairs (n,c) tested: %d, disagreements: %d" % (cnt, badn))
print("searches listed before 'a sixth search': 1 + 2 + 1 + 1 + 1 =", 1+2+1+1+1)
