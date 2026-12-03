"""Referee, second look: Statement 4 as formulas (own program) with the numbers of T24's "Given",
against T24's printed table; the clause (os); the clause (Halves) for the given numbers; the rows where
rule D matters (161 / 203 rows); the row (12,12,12); the ratios U/NU; the os comparison."""
import re, sys
from math import comb
from fractions import Fraction as Fr

T24 = "/home/agent3/lean/lift-check/even/round24e/t24/result.final.md"
b = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]))
NP = dict(zip(range(2, 26, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NUo = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
osT = dict(zip(range(3, 22, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346, 248462])); osT[1] = 0
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
def NU(r): return NUo[r] if r % 2 else Z(r) + NP[r]
def O(r): return b[r] - Z(r)
def PP(a, c):
    v = Fr(O(a) * O(c)) - Fr((O(a) - osT[a]) * (O(c) - osT[c]), 2)
    return v.numerator // v.denominator
def Ecount_even(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1) if s % 2 == 0 and s != 0)
def sprime(x, y, z, P=None, floor=True):
    P = P or (lambda r: NP[r])
    s = (x, y, z); t = []; u = []
    for c in range(3):
        a, d = [s[k] for k in range(3) if k != c]
        tc = P(s[c] + a) * P(s[c] + d) // 2 if floor else Fr(P(s[c] + a) * P(s[c] + d), 2)
        t.append(tc); u.append(min(tc, P(s[c] + a) * M(d), P(s[c] + d) * M(a)))
    delta = min(P(x + y) * 2 ** z, P(x + z) * 2 ** y, P(y + z) * 2 ** x)
    r4 = min(sum(t), sum(u) + min(t)); r4p = min(t[c] + sum(u) - u[c] for c in range(3))
    old = min(r4, r4p); new = min(old, sum(u) + delta)
    return new, old, delta, min(t), t
def r5(a, c): return 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)
def r6(x, y, z):
    f = lambda y, z: NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z)
    return min(f(y, z), f(z, y))
def r6pp(x, y, z): return min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP[y + z] * 2 ** x

def rows_even(m):
    """every first split of the even m with (equal sums, II other, III, rule name, R6'' number or None)"""
    out = {(m,): (0, 0, 0, "R1", None), (m - 1, 1): (0, 0, 0, "R1", None)}
    for c in range(2, m // 2 + 1):
        a = m - c
        if a % 2 == 0:
            out[(a, c)] = (0, 0, (Z(a) + O(a)) * (Z(c) + O(c)) - Z(a) * Z(c), "R2", None)
        else:
            out[(a, c)] = (0, 0, PP(a, c), "R3", None)
    for x in range(m - 2, 0, -1):
        for y in range(min(x, m - x - 1), 0, -1):
            z = m - x - y
            if z > y or z < 1: continue
            s = (x, y, z)
            if z == 1:
                out[s] = (0, r5(x, y), 0, "R5", None); continue
            odd = [k for k in s if k % 2]
            if not odd:
                new, old, delta, mint, t = sprime(x, y, z)
                iii = 1
                for k in s: iii *= Z(k) + O(k)
                iii -= Z(x) * Z(y) * Z(z)
                out[s] = (Ecount_even(x, y, z), old, iii, "R4", new)
            else:
                assert len(odd) == 2
                xe = [k for k in s if k % 2 == 0][0]
                out[s] = (0, r6(xe, *odd), Z(xe) * PP(*odd) + O(xe) * O(odd[0]) * O(odd[1]), "R6", r6pp(xe, *odd))
    return out

# 1. T24's printed table
txt = open(T24, encoding="utf-8").read().split("\n")
tab = {}
for line in txt:
    mm = re.match(r"^\| \(([0-9,]+)\) \|(.*)\|\s*$", line)
    if not mm: continue
    split = tuple(int(k) for k in mm.group(1).split(","))
    if sum(split) != 24: continue
    cells = [c.strip() for c in mm.group(2).split("|")]
    first = lambda c: int(re.match(r"^(\d+)", c).group(1))
    tab[split] = tuple(first(c) for c in cells[:5])
mine = rows_even(24)
print("T24's table: %d rows read; my first splits of 24: %d; the same splits: %s" % (len(tab), len(mine), set(tab) == set(mine)))
diff = 0; byrule = {}
for s in sorted(mine, reverse=True):
    e, ii, iii, rule, alt = mine[s]
    row = e + ii + iii + NP[24]
    byrule[rule] = byrule.get(rule, 0) + 1
    if s not in tab or tab[s] != (e, ii, iii, NP[24], row):
        diff += 1; print("  DIFFERENT at %s: mine %s, T24 %s" % (s, (e, ii, iii, NP[24], row), tab.get(s)))
print("rows with a column different from T24's printed table: %d of %d" % (diff, len(mine)))
print("rows by rule:", sorted(byrule.items()))
assert diff == 0 and len(tab) == 61 and set(tab) == set(mine)
r6rows = [(s, v) for s, v in mine.items() if v[3] == "R6"]
sm = [(s, v[4], v[1], v[0] + v[4] + v[2] + NP[24]) for s, v in r6rows if v[4] < v[1]]
print("(R6'') smaller than (R6) in %d of %d rows: %s" % (len(sm), len(r6rows), sorted(sm, reverse=True)))
dch = [(s, v) for s, v in mine.items() if v[3] == "R4" and v[4] < v[1]]
print("rule D changes a row of 24: %d of %d rows of three even classes" % (len(dch), sum(1 for v in mine.values() if v[3] == "R4")))
flat = re.sub(r"\s+", " ", "\n".join(txt))
for num in (395096, 371812, 386108, 399952, 380660, 186268, 376388):
    print("  the number %d stands in T24's text: %d places" % (num, flat.count(str(num))))
# 2. (Halves): the given numbers even; halves whole at 24
ev = all(v % 2 == 0 for d in (b, NP, NUo, osT) for v in d.values())
print("all of b(1..23), NP(2..24), NU(1..23), os(3..21) of T24's 'Given' even: %s" % ev)
assert ev
# 3. (os): os <= O for T24's numbers; for the rule's numbers (from rows_ra.py)
print("T24's os(r) <= b(r), r = 3..21: %s" % all(osT[r] <= b[r] for r in range(3, 22, 2)))
src = open("rows_ra.py", encoding="utf-8").read()
ns = {}
exec(src[:src.index("claimed_rows = ")], ns)
os7 = {1: 0}; okos = True; mixed = True
for m in range(3, 24, 2):
    R = ns["rows"](m); R7 = ns["rows"](m, os7)
    os7[m] = max(r[2] for r in R7)
    okos &= all(r[2] <= r[1] for r in R) and all(r[2] <= r[1] for r in R7)
    okos &= max(r[2] for r in R) <= max(r[1] for r in R)
    mixed &= max(r[2] for r in R) <= b[m] and os7[m] <= b[m]
print("rule's os number <= row's number in every first split, m = 3..23 (with and without O7): %s; rule's os(m) <= exact b(m): %s" % (okos, mixed))
assert okos and mixed
print("os by the rule with O7: %s" % [os7[m] for m in range(3, 24, 2)])
# 4. where rule D matters: rows of one parity with every pair <= 24
def scan(lo_even, lo_odd, cap_total=None):
    n = 0; seven = []; three = []; tot = []
    for lo in (lo_odd, lo_even):
        for x in range(lo, 24, 2):
            for y in range(lo, x + 1, 2):
                for z in range(lo, y + 1, 2):
                    if x + y > 24: continue
                    if cap_total and x + y + z > cap_total: continue
                    new, old, delta, mint, t = sprime(x, y, z)
                    n += 1; tot.append(x + y + z)
                    if delta < mint: seven.append((x, y, z))
                    if new < old: three.append(((x, y, z), new, old))
    return n, seven, three, min(tot), max(tot)
n, seven, three, lo, hi = scan(2, 3)
print("rows, each class >= 2 (odd classes >= 3), every pair <= 24: %d, of %d to %d elements; delta below all three t in %d: %s; bound smaller in %d: %s" % (n, lo, hi, len(seven), sorted(seven, key=sum), len(three), three))
n1, seven1, three1, lo1, hi1 = scan(2, 1)
print("with classes of one element allowed: %d rows; delta below all t in %d; bound smaller in %d" % (n1, len(seven1), len(three1)))
n24, s24, t24, _, _ = scan(2, 3, 24); n24b, s24b, t24b, _, _ = scan(2, 1, 24)
print("at most 24 elements in all: %d rows (each class >= 2), smaller in %d; %d rows with ones, smaller in %d" % (n24, len(t24), n24b, len(t24b)))
# in the four others of the seven: a bound of (R4') not above the one with delta
for s in seven:
    new, old, delta, mint, t = sprime(*s)
    print("   %s: without D %d, with D %d" % (s, old, new))
# 5. the row (12,12,12) of thirty-six
x = y = z = 12
E = Ecount_even(12, 12, 12); R2 = (Z(12) + O(12)) ** 3 - Z(12) ** 3
new, old, delta, mint, t = sprime(12, 12, 12)
lim = 2 ** 36 // 6
print("(12,12,12): |E| = %d, (R2) = %d, C(36,18) = %d, floor(2^36/6) = %d; left for N': without D %d (%.4f of C), with D %d (%.4f of C)" % (
    E, R2, comb(36, 18), lim, lim - comb(36, 18) - E - R2 - old, (lim - comb(36, 18) - E - R2 - old) / comb(36, 18), lim - comb(36, 18) - E - R2 - new, (lim - comb(36, 18) - E - R2 - new) / comb(36, 18)))
assert lim - comb(36, 18) - E - R2 - old == 120812382 and lim - comb(36, 18) - E - R2 - new == 443824414
assert E == 1258035376 and R2 == 463837528 and lim == 11453246122
# 6. U / NU
U = dict(zip(range(5, 24, 2), [2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946]))
print("U(m)/NU(m), m = 5..23: %s" % ["%.3f" % (U[m] / NUo[m]) for m in range(5, 24, 2)])
