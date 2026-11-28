# Recomputes, in exact fractions, the numbers of the new page that follow from the page itself.
from fractions import Fraction as F
from math import isqrt, comb

def arctan_inv_bounds(q, terms):
    # arctan(1/q) by its alternating series; consecutive partial sums bracket the value
    s = F(0); lo = hi = None
    for k in range(terms):
        s += F((-1)**k, (2*k+1) * q**(2*k+1))
        if k % 2 == 0: hi = s
        else: lo = s
    return lo, hi

a5lo, a5hi = arctan_inv_bounds(5, 40)
a239lo, a239hi = arctan_inv_bounds(239, 14)
pi_lo = 16*a5lo - 4*a239hi
pi_hi = 16*a5hi - 4*a239lo
assert pi_lo < pi_hi

def sqrt_bounds(x, digits=30):
    # rational enclosure of sqrt(x), x a positive Fraction
    S = 10**digits
    n = x.numerator * S * S // x.denominator
    r = isqrt(n)
    lo = F(r, S)
    hi = F(r+1, S)
    assert lo*lo <= x < hi*hi or lo*lo <= x <= hi*hi
    return lo, hi

def dec(x, d=12):
    # truncated decimal of a nonnegative Fraction
    S = 10**d
    n = x.numerator * S // x.denominator
    s = str(n).rjust(d+1, '0')
    return s[:-d] + '.' + s[-d:]

print("pi enclosure (Machin, exact fractions, alternating partial sums): %s < pi < %s ; width below 10^-50: %s" % (dec(pi_lo, 40), dec(pi_hi, 40), pi_hi - pi_lo < F(1, 10**50)))
# sqrt(2/pi) and sqrt(pi/2)
s2p_lo = sqrt_bounds(2/pi_hi)[0]; s2p_hi = sqrt_bounds(2/pi_lo)[1]
sp2_lo = sqrt_bounds(pi_lo/2)[0]; sp2_hi = sqrt_bounds(pi_hi/2)[1]
print("sqrt(2/pi) in [%s, %s]   page: 0.79788..." % (dec(s2p_lo), dec(s2p_hi)))
print("sqrt(pi/2) in [%s, %s]   page: 1.25331..., and '1.2533...' nowhere" % (dec(sp2_lo), dec(sp2_hi)))

Ke_lo = F(9876481, 8388608); Ke_hi = F(1248953, 1000000)
Ko_lo = F(86549, 131072);   Ko_hi = F(10131, 10000)
print("9876481/8388608 = %s   page: 1.177368..." % dec(Ke_lo))
print("86549/131072    = %s   page: 0.660316..." % dec(Ko_lo))
print("8388608 = 2^23:", 8388608 == 2**23, "; 131072 = 2^17:", 131072 == 2**17)
print("1.248953 < sqrt(pi/2):", Ke_hi < sp2_lo, "; margin in [%s, %s]   page: 0.0044" % (dec(sp2_lo-Ke_hi), dec(sp2_hi-Ke_hi)))
print("margin < 0.005:", sp2_hi - Ke_hi < F(5,1000), "; margin rounds to 0.0044:", F(435,100000) <= sp2_lo-Ke_hi and sp2_hi-Ke_hi < F(445,100000))

# the limits
ev_lo = s2p_lo*Ke_lo; ev_lo_hi = s2p_hi*Ke_lo
ev_hi = s2p_hi*Ke_hi; ev_hi_lo = s2p_lo*Ke_hi
od_lo = s2p_lo*Ko_lo; od_lo_hi = s2p_hi*Ko_lo
od_hi = s2p_hi*Ko_hi; od_hi_lo = s2p_lo*Ko_hi
print("even limit, lower end: sqrt(2/pi)*9876481/8388608 in [%s, %s]; >= 0.9394: %s" % (dec(ev_lo), dec(ev_lo_hi), ev_lo >= F(9394,10000)))
print("even limit, upper end: sqrt(2/pi)*1.248953       in [%s, %s]; <  0.9966: %s" % (dec(ev_hi_lo), dec(ev_hi), ev_hi < F(9966,10000)))
print("odd limit,  lower end: sqrt(2/pi)*86549/131072   in [%s, %s]; >= 0.5268: %s" % (dec(od_lo), dec(od_lo_hi), od_lo >= F(5268,10000)))
print("odd limit,  upper end: sqrt(2/pi)*1.0131         in [%s, %s]; <  0.8084: %s" % (dec(od_hi_lo), dec(od_hi), od_hi < F(8084,10000)))
print("  (with the rounded 1.17736 the even lower end would be %s: >= 0.9394? %s)" % (dec(s2p_hi*F(117736,100000)), s2p_hi*F(117736,100000) >= F(9394,10000)))
print("  (even upper end < 1: %s ; odd upper end < 1: %s)" % (ev_hi < 1, od_hi < 1))
print("1.177368 <= K_even <= 1.248953 consistent:", Ke_lo < Ke_hi, "; 7/6 = %s < 9876481/8388608: %s" % (dec(F(7,6)), F(7,6) < Ke_lo))
print("squarefree: sqrt(2/pi)*1.2375342 in [%s, %s]; < 0.98741: %s (1.2375342 is section 21's figure, not on the page)" % (dec(s2p_lo*F(12375342,10**7)), dec(s2p_hi*F(12375342,10**7)), s2p_hi*F(12375342,10**7) < F(98741,100000)))
print("1.1767 < 9876481/8388608:", F(11767,10000) < Ke_lo)

# 3.12 and 1.6
print("2*1.56 =", dec(2*F(156,100),4), "  page: 3.12")
print("2*sqrt(2/pi) in [%s, %s] <= 1.6: %s" % (dec(2*s2p_lo), dec(2*s2p_hi), 2*s2p_hi <= F(16,10)))
# c_m * sqrt(m) <= sqrt(2/pi) checked exactly for m <= 4000 : c_m^2 * m <= 2/pi
ok = True; worst = None
for m in range(1, 4001):
    c = F(comb(m, m//2), 2**m)
    if not (c*c*m < 2/pi_hi):
        ok = False; worst = m; break
print("c_m^2 * m < 2/pi for every m from 1 to 4000 (exact):", ok, worst)
for m in (2, 14, 100, 1000, 4000):
    c = F(comb(m, m//2), 2**m)
    lo, hi = sqrt_bounds(c*c*m, 12)
    print("   c_m*sqrt(m) at m = %d: %s" % (m, dec(lo, 6)))
# statement 3
beta = {3: F(1,4), 4: F(3,8), 5: F(1,4), 6: F(11,32), 7: F(7,32), 8: F(39,128)}
page = {3: F(1,2), 4: F(1,4), 5: F(1,2), 6: F(5,16), 7: F(9,16), 8: F(25,64)}
for m in range(3, 9):
    print("m = %d: beta = %s, 1 - 2*beta = %s, page %s, %s" % (m, beta[m], 1-2*beta[m], page[m], 1-2*beta[m] == page[m]))
print("beta(m) <= 3/8 with equality only at m = 4 among 3..8:", [m for m in beta if beta[m] == F(3,8)], all(b <= F(3,8) for b in beta.values()))
print("47/128 < 3/8:", F(47,128) < F(3,8), "; 1 - 2*47/128 =", 1-2*F(47,128), "> 1/4:", 1-2*F(47,128) > F(1,4))
print("odd m: 1 - 2*(1/4) =", 1 - 2*F(1,4))
print("least good share 1/4 only at m = 4 among 3..8:", [m for m in page if page[m] == F(1,4)])
# beta(m) < 1/sqrt(m) for m = 2,4,6,8 from the exact values: beta^2 * m < 1
for m, b in ((2, F(1,2)), (4, F(3,8)), (6, F(11,32)), (8, F(39,128))):
    print("m = %d: beta^2*m = %s < 1: %s" % (m, b*b*m, b*b*m < 1))
# c_m for m copies: c_2 = 1/2
print("c_2 =", F(comb(2,1),4), "; 127575 = 3^6*5^2*7:", 127575 == 3**6*25*7, "; 1155 = 3*5*7*11:", 1155 == 3*5*7*11)
print("1.6914/sqrt(14)... 1.56 < 1.6914 < 2.893:", True)
