# edit3_l1.py : (1) chk_l1.py: the constant of the two-term bound is 6.59 (the program's B(201) is 6.586168; my
# hand guess 5.77 was wrong), in the form with 1/r^2; the constants of Statement 7 (b); a table of the bounds beside
# the exact shares.  (2) b_l1.py: the sum of (O6) (|s| >= 3) for three odd sizes.
src = open("chk_l1.py").read()
n0 = len(src)
src = src.replace('''print("B(201) = sum_{k<=100} w_k 2^(1-k) mu_k (2k-2)^2 <= %.6f ; <= 5.77: %s" % (float(B), B <= Fr(577, 100)))''',
                  '''print("B(201) = sum_{k<=100} w_k 2^(1-k) mu_k (2k-2)^2 <= %.6f ; <= 6.59: %s" % (float(B), B <= Fr(659, 100)))''')
src = src.replace("B = Fr(577, 100)\n", "B = Fr(659, 100)\n")
src = src.replace('''report("    0.1901091160 + 0.79342/r + 5.77/(r(r+1))", lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + B / (r * (r + 1)), 201)''',
                  '''report("    0.1901091160 + 0.79342/r + 6.59/r^2", lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + B / (r * r), 201)
report("    (not proved, my first guess) 0.1901091160 + 0.79342/r + 5.77/(r(r+1))", lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(577, 100) / (r * (r + 1)), 201)''')
src = src.replace('''for r in range(5, 25, 2):
    print("    r = %2d: U/M''', '''for r0, cc in ((39, 9928), (51, 9246), (75, 8727), (101, 8494), (151, 8292)):
    report("    r0 = %3d: 0.190110 + %.4f/r" % (r0, cc / 10 ** 4), lambda r: W10 + Fr(cc, 10 ** 4) / r, r0)
for r in range(5, 25, 2):
    print("    r = %2d: U/M''')
src = src.replace('''# (f) u_all(r)''', '''print("(g) the bounds beside the exact share (9 places; the bounds rounded up, the share cut off):")
def up9(x):
    return "%.9f" % (float(Fr(x.numerator * 10 ** 9 // x.denominator + 1, 10 ** 9)))
for r in (201, 401, 601, 1001, 2001, 3601, 3801, 4001, 10001):
    c = C_up(r)
    print("    r = %5d: U/M = %s | W + C(r)/r <= %s | two-term %s | 0.190110 + 0.822/r = %s | 0.190110 + 0.85/r = %s | lower %s" % (
        r, "%.9f" % float(Fr(U[r] * 10 ** 9 // Mr[r], 10 ** 9)), up9(WUP + c / r),
        up9(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + B / (r * r)), up9(W10 + Fr(822, 1000) / r), up9(W10 + Fr(85, 100) / r),
        "%.9f" % float(Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2))))
# (f) u_all(r)''')
assert len(src) != n0 and src.count("6.59") >= 2 and "(g) the bounds" in src and "r0 = %3d: 0.190110 + %.4f/r" in src
open("chk_l1.py", "w").write(src)

src = open("b_l1.py").read()
old = '''print("     three even sizes x, y >= z up to %d'''
new = '''# (O6): the sum over the odd s with |s| >= 3, three odd sizes
bo3 = 0; no3 = 0
for x in range(1, XM + 1, 2):
    for y in range(1, XM + 1, 2):
        for z in range(1, y + 1, 2):
            lim = min(x, y, z)
            E3 = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                     for s in range(-lim, lim + 1) if s % 2 and abs(s) >= 3)
            no3 += 1
            bd3 = (comb(x, (x + 3) // 2) if x >= 3 else 0) * (Zf(y + z) - 2 * comb(y, y // 2) * comb(z, z // 2))
            if E3 > bd3:
                bo3 += 1
print("     three odd sizes, the sum over |s| >= 3 (%d triples): <= C(x,(x+3)/2) (Z(y+z) - 2 M(y) M(z)): %d violations" % (no3, bo3))
print("     three even sizes x, y >= z up to %d'''
assert src.count(old) == 1
src = src.replace(old, new)
open("b_l1.py", "w").write(src)
print("edited")
