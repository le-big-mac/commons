# edit2_l1.py : chk_l1.py compares by cross-multiplication of integers (exact), rooms printed from 30-digit quotients.
src = open("chk_l1.py").read()
old_a = src[src.index("sh = {}\nm = comb(5, 2)"):src.index("print(\"(a) W + C(r0)/r")]
new_a = '''sh = {}
Mr = {}
m = comb(5, 2)
for r in range(5, RMAX + 1, 2):
    # M(r) = C(r, (r-1)/2);  M(r+2) = M(r) * 4 (r+2) / (r+3)
    Mr[r] = m
    sh[r] = Fr(U[r] * 10 ** 30 // m, 10 ** 30)        # U/M cut off after 30 places: only for the printed rooms
    m = m * 4 * (r + 2) // (r + 3)
assert m == comb(RMAX + 2, (RMAX + 1) // 2)
print("exact U(r) read for the %d odd r from 5 to %d; M(r) by the recurrence, checked at the end" % (len(U), RMAX))

def le(r, x):       # U(r)/M(r) <= x, exactly
    return U[r] * x.denominator <= x.numerator * Mr[r]

def ge(r, x):
    return U[r] * x.denominator >= x.numerator * Mr[r]

def report(name, f, lo, hi=RMAX, upper=True):
    fails = []
    least = None
    for r in range(lo, hi + 1, 2):
        x = f(r)
        okr = le(r, x) if upper else ge(r, x)
        if not okr:
            fails.append(r)
        d = x - sh[r] if upper else sh[r] - x
        if least is None or d < least[0]:
            least = (d, r)
    print("%s: odd r from %d to %d: %d sizes, fails at %d %s; least room %.3e at r = %d" % (name, lo, hi, len(range(lo, hi + 1, 2)), len(fails), fails[:8], float(least[0]), least[1]))

'''
src = src.replace(old_a, new_a)
src = src.replace("for r in (25, 51, 101, 151, 201, 301, 401, 601, 801):", "for r in (25, 51, 101, 151, 201, 301, 399):")
src = src.replace('''    print("    r = %3d: u_all - U/M = %.3e (>= 0: %s)" % (r, float(ua - sh[r]), ua >= sh[r]))''',
 '''    print("    r = %3d: u_all - U/M = %.3e (>= 0: %s)" % (r, float(ua - Fr(U[r], Mr[r])), ua >= Fr(U[r], Mr[r])))''')
src = src.replace('''    print("    r = %2d: U/M = %.6f; 0.190110 + 1.2143/r = %.6f; holds: %s" % (r, float(sh[r]), float(W10 + Fr(12143, 10 ** 4) / r), sh[r] <= W10 + Fr(12143, 10 ** 4) / r))''',
 '''    print("    r = %2d: U/M = %.6f; 0.190110 + 1.2143/r = %.6f; holds: %s" % (r, float(sh[r]), float(W10 + Fr(12143, 10 ** 4) / r), le(r, W10 + Fr(12143, 10 ** 4) / r)))''')
open("chk_l1.py", "w").write(src)
print("ok", src.count("def le("))
