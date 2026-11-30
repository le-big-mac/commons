# Reader's recomputation of the sums of T18's table (Theorem A18), read from the final text itself,
# and of the columns from the Rules (R1) to (R6) with the numbers of the theorem's "Given".
import re, sys
from math import comb
from fractions import Fraction

path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("| 3-split | equal sums | II other | III | N′ | row | row + 48620 |"))
rows = []
for l in lines[start + 2:]:
    if not l.startswith("|"):
        break
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    rows.append(cells)
print("rows in the table:", len(rows))


def nums(cell):
    """numbers of a cell: [as returned, with the dagger lemma] or [n]"""
    c = cell.replace("*", "").replace("‡", "").replace("†", "")
    return [int(x) for x in re.findall(r"\d+", c)]


# the partitions of 18 into at most three parts
parts = set()
for a in range(18, 0, -1):
    for b in range(a, -1, -1):
        c = 18 - a - b
        if 0 <= c <= b:
            parts.add(tuple(x for x in (a, b, c) if x))
splits = [tuple(int(x) for x in re.findall(r"\d+", r[0])) for r in rows]
print("partitions of 18 into at most three parts:", len(parts), "; the table's 3-splits are exactly these:",
      set(splits) == parts and len(splits) == len(set(splits)))

# ---- the Rules
O = {1: 0}
for r, v in zip(range(2, 18), [0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394]):
    O[r] = v
NPp = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUo = dict(zip(range(1, 18, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448]))
os_ = dict(zip(range(3, 16, 2), [0, 2, 8, 30, 124, 626, 4384]))


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def NU(r):
    return NUo[r] if r % 2 else Z(r) + NPp[r]


def PP(a, b):
    return Fraction(O[a] * O[b]) - Fraction((O[a] - os_[a]) * (O[b] - os_[b]), 2)


def rules(split):
    """(E, II other, III) by the Rules alone"""
    s = split
    if s == (18,) or s == (17, 1):
        return 0, 0, 0
    if len(s) == 2:
        a, b = s
        if a % 2 == 0:
            return 0, 0, (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b)
        return 0, 0, PP(a, b)
    x, y, z = s
    if all(t % 2 == 0 for t in s):
        E = sum(comb(x, (x + k) // 2) * comb(y, (y + k) // 2) * comb(z, (z + k) // 2)
                for k in range(-18, 19, 2) if k != 0 and abs(k) <= min(x, y, z))
        # (R4): t_X = NP(x+y) NP(x+z) / 2 ; u_X = min(t_X, NP(x+y) M(z), NP(x+z) M(y))
        def t(p, q, r):
            return Fraction(NPp[p + q] * NPp[p + r], 2)

        def u(p, q, r):
            return min(t(p, q, r), NPp[p + q] * M(r), NPp[p + r] * M(q))
        tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
        uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
        S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        III = 1
        zz = 1
        for r in s:
            III *= Z(r) + O[r]
            zz *= Z(r)
        return E, S, III - zz
    if 1 in s:
        a, b = [t for t in s if t != 1][:2] if s.count(1) == 1 else (s[0], 1)
        return 0, 2 * Fraction(NU(a + 1), 2) * Fraction(NU(b + 1), 2), 0
    # (R6): X even, Y, Z odd >= 3
    xs = [t for t in s if t % 2 == 0]
    ys = [t for t in s if t % 2 == 1]
    assert len(xs) == 1 and len(ys) == 2
    xx = xs[0]
    best = None
    for (yy, zz) in [(ys[0], ys[1]), (ys[1], ys[0])]:
        v = NU(xx + yy) * min(Fraction(NU(xx + zz), 2), M(zz) + Fraction(NPp[yy + zz], 2), 2 ** zz)
        best = v if best is None else min(best, v)
    III = Z(xx) * PP(ys[0], ys[1]) + O[xx] * O[ys[0]] * O[ys[1]]
    return 0, best, III


bad = 0
closed, opened = [], []
final = {}
for r, s in zip(rows, splits):
    e, ii, iii, npr, row, tot = [nums(c) for c in r[1:]]
    assert len(e) == 1 and len(ii) == 1 and len(npr) == 1
    msgs = []
    # sums: as returned (first numbers) and with the dagger (second numbers)
    for k in range(len(iii)):
        ssum = e[0] + ii[0] + iii[k] + npr[0]
        if s == (6, 6, 6):
            ssum = e[0] + iii[0] + 552
        if ssum != row[k]:
            msgs.append(f"sum {ssum} against row {row[k]}")
        if row[k] + 48620 != tot[k]:
            msgs.append(f"row+48620 {row[k] + 48620} against {tot[k]}")
    assert len(row) == len(iii) == len(tot)
    R = rules(s)
    if (R[0], R[1], R[2]) != (e[0], ii[0], iii[0]):
        msgs.append(f"Rules give {tuple(str(v) for v in R)} against {(e[0], ii[0], iii[0])}")
    final[s] = row[-1]
    (closed if row[-1] <= 8984 else opened).append(s)
    if msgs:
        bad += 1
        print("  ROW", s, "; ".join(msgs))
print("rows whose sums, row + 48620 and columns by the Rules all recompute:", len(rows) - bad, "of", len(rows))
print("rows at most 8984:", len(closed), "; above:", [(s, final[s], final[s] + 48620) for s in opened])
rest = sorted(((final[s] + 48620, s) for s in final if s not in [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)]), reverse=True)
print("the", len(rest), "other rows, largest first:", rest[:5])
print("with the three theorems: (14,2,2)", 48620 + 6006 + 2288 + 680, "(10,4,4)", 48620 + 6960 + 1368 + 634, "(8,6,4)", 48620 + 7056 + 1248 + 662,
      "(6,6,6)", 48620 + 7184 + 1248 + 552)
print("sums:", 7184 + 1248 + 552, 6006 + 2288 + 680, 6960 + 1368 + 634, 7056 + 1248 + 662, "; 57604 - 48620 =", 57604 - 48620,
      "; C(18,9) =", comb(18, 9), "; 2^18 =", 2 ** 18)
print("57604/262144 =", Fraction(57604, 262144), "; 1 - 2*14401/65536 =", 1 - 2 * Fraction(14401, 65536), "; 57898/262144 =", Fraction(57898, 262144),
      "; 115208/262144 =", Fraction(115208, 262144), "; 1 - 115208/262144 =", 1 - Fraction(115208, 262144))
print("percent: 14401/65536 =", float(Fraction(14401, 65536)) * 100, "; 14401/32768 =", float(Fraction(14401, 32768)) * 100,
      "; 18367/32768 =", float(Fraction(18367, 32768)) * 100)
print("2835 =", 81 * 5 * 7, "; 5670 =", 2 * 2835, "; 11340 =", 4 * 2835, "; 4725 =", 27 * 25 * 7, "=", 4725 // 2835, "r", 4725 % 2835)
# the other columns of the section's small table
for m, (a, b) in {16: (7609, 32768), 17: (8697, 65536), 18: (14401, 65536), 19: (32763, 262144)}.items():
    print(f"m = {m}: beta = {a}/{b}; 1 - 2*beta = {1 - 2 * Fraction(a, b)}")
