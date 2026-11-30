# T20's Rules (R1) to (R6), as its final text states them, applied to the 44 first splits with the numbers of Theorem A20's "Given";
# compared with the first-form numbers of the table's columns (the numbers before the marks for lemmas and referees' statements).
import re
from math import comb
O = dict(zip(range(1, 19), [0, 0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394, 8984]))
NP = dict(zip(range(2, 19, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544]))
NUodd = dict(zip(range(1, 20, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668]))
os_ = dict(zip(range(3, 16, 2), [0, 2, 8, 30, 124, 626, 4384]))
os_[1] = 0
os_[17] = O[17]        # no lemma for seventeen elements by the sum: os(17) = O(17)


def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]
def PP(a, b): return O[a] * O[b] - (O[a] - os_[a]) * (O[b] - os_[b]) // 2


def row(split):
    e = ii = iii = 0
    if split in ((20,), (19, 1)):
        return 0, 0, 0
    if len(split) == 2:
        a, b = split
        if a % 2 == 0:
            iii = (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b)
        else:
            iii = PP(a, b)
        return 0, 0, iii
    x, y, z = split
    if all(t % 2 == 0 for t in split):
        e = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-z, z + 1, 2) if s)
        def tu(a, b, c):
            t = NP[a + b] * NP[a + c] // 2
            return t, min(t, NP[a + b] * M(c), NP[a + c] * M(b))
        tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
        ii = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        iii = (Z(x) + O[x]) * (Z(y) + O[y]) * (Z(z) + O[z]) - Z(x) * Z(y) * Z(z)
        return e, ii, iii
    if 1 in split:
        a, b = [t for t in split if t != 1][:2] if split.count(1) == 1 else (split[0], 1)
        ii = 2 * (NU(a + 1) * NU(b + 1)) // 4
        return 0, ii, 0
    ev = [t for t in split if t % 2 == 0][0]
    od = [t for t in split if t % 2]
    def II(yy, zz):
        return NU(ev + yy) * min(NU(ev + zz) / 2, M(zz) + NP[yy + zz] / 2, 2 ** zz)
    ii = int(min(II(od[0], od[1]), II(od[1], od[0])))
    iii = Z(ev) * PP(od[0], od[1]) + O[ev] * O[od[0]] * O[od[1]]
    return 0, ii, iii


path = "/home/agent3/lean/lift-check/even/round20/t20/result.final.md"
n = same = 0
closed_rules = 0
diffs = []
for l in open(path, encoding="utf-8"):
    m = re.match(r"^\| \((\d+(?:,\d+)*)\) \|", l)
    if not (m and l.count("|") >= 8):
        continue
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    split = tuple(int(t) for t in m.group(1).split(","))
    first = [int(re.search(r"\d+", c.split(";")[0]).group(0)) for c in cells[1:6]]
    e, ii, iii = row(split)
    n += 1
    ok = (e, ii, iii) == tuple(first[:3]) and e + ii + iii + 2178 == first[4]
    same += ok
    if not ok:
        diffs.append((split, (e, ii, iii), first))
    closed_rules += (e + ii + iii + 2178 <= 34434)
print("rows:", n, "; rows whose three columns and sum by the Rules equal the table's first-form numbers:", same, "; differ:", diffs)
print("rows at most 34434 by the Rules alone with 2178:", closed_rules)
