# For odd n: the shares of Theorem A for odd n (section 4, as stated there) against Theorem A (c) of section 5.
from fractions import Fraction as F
from math import comb
def b_(u):
    r = 1
    for p in range(5, 2 * u + 2):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            r *= 1 + (2 * u) // (p - 1)
    return r
def a_(u):
    r = 1
    for p in range(3, 2 * u + 2):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            r *= 1 + (2 * u) // (p - 1)
    return r
Wp_lo = sum(F(b_(u) - b_(u - 1), 4 ** u) for u in range(1, 41)); Wp_hi = Wp_lo + F(5, 2) * F(5, 7) ** 40
W_lo = sum(F(a_(u) - a_(u - 1), 4 ** u) for u in range(1, 41)); W_hi = W_lo + F(5, 2) * F(5, 7) ** 40
def pm(m): return F(1, 3) + F(2, 3) * F(-1, 2) ** m
def sec5(m):   # lower and upper value of the bound of (c)
    if m == 3: return F(1, 2), F(1, 2)
    if m == 4: return F(1, 4), F(1, 4)
    return pm(m - 1) - 2 * Wp_hi, pm(m - 1) - 2 * Wp_lo
small = {2: F(1, 2), 4: F(3, 8), 6: F(3, 16), 8: F(9, 128), 10: F(11, 256), 12: F(23, 1024)}
def sec4(m):
    if m % 2: return 1 - W_hi, 1 - W_lo
    if m <= 12: return small[m], small[m]
    c = F(comb(m, m // 2), 2 ** m)
    return F(17, 16) - c - W_hi, F(17, 16) - c - W_lo
better5 = []; better4 = []; unclear = []
for m in range(3, 201):
    l5, h5 = sec5(m); l4, h4 = sec4(m)
    if l5 > h4: better5.append(m)
    elif l4 > h5: better4.append(m)
    else: unclear.append(m)
print("W in [%.6f, %.6f], W' in [%.9f, %.9f]" % (float(W_lo), float(W_hi), float(Wp_lo), float(Wp_hi)))
print("m in 3..200 where the bound of section 5 (c) is the larger:", better5)
print("m where the bound of section 4 is the larger: odd", [m for m in better4 if m % 2][:6], "... ; even", [m for m in better4 if m % 2 == 0][:12], "...")
print("undecided:", unclear)
for m in [3, 4, 5, 6, 7, 8, 10, 12, 14, 20, 30, 42, 44, 60]:
    print(m, "sec4 %.4f  sec5 %.4f" % (float(sec4(m)[0]), float(sec5(m)[0])))
