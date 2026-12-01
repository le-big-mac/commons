# Referee: T18's table made again from its Rules (R1) to (R6) and the numbers of the "Given" of its Theorem A18,
# held against the table read from T18's final text; then the column sums that Lemma Z18 of the text uses.
import re
from math import comb
from itertools import permutations

O = dict(zip(range(2, 18), [0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394])); O[1] = 0
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUodd = dict(zip(range(1, 18, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448]))
os_ = dict(zip(range(3, 16, 2), [0, 2, 8, 30, 124, 626, 4384]))
Z = lambda r: comb(r, r // 2)
M = lambda r: comb(r, r // 2)
def NU(r):
    return NUodd[r] if r % 2 else Z(r) + NP[r]
def PP(a, b):
    return O[a] * O[b] - (O[a] - os_[a]) * (O[b] - os_[b]) // 2

def rules(split):
    """(E, II other, III) by the Rules alone"""
    s = split
    if len(s) == 1 or s == (17, 1):
        return (0, 0, 0)
    if len(s) == 2:
        a, b = s
        if a % 2 == 0:
            return (0, 0, (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b))
        return (0, 0, PP(a, b))
    if s[2] == 1 and s[1] == 1:
        a, b = s[0], 1
        return (0, 2 * (NU(a + 1) // 2) * (NU(b + 1) // 2), 0)
    if s[2] == 1:
        a, b = s[0], s[1]
        return (0, 2 * (NU(a + 1) // 2) * (NU(b + 1) // 2), 0)
    if all(v % 2 == 0 for v in s):
        x, y, z = s
        E = sum(comb(x, (x + t) // 2) * comb(y, (y + t) // 2) * comb(z, (z + t) // 2)
                for t in range(-18, 19, 2) if t != 0 and abs(t) <= min(s))
        def tu(x, y, z):
            t = NP[x + y] * NP[x + z] / 2
            u = min(t, NP[x + y] * M(z), NP[x + z] * M(y))
            return t, u
        tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
        Sp = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        assert Sp == int(Sp)
        III = 1
        zz = 1
        for v in s:
            III *= Z(v) + O[v]
            zz *= Z(v)
        return (E, int(Sp), III - zz)
    # one even class x, two odd classes y, z >= 3
    x = [v for v in s if v % 2 == 0][0]
    y, z = [v for v in s if v % 2 == 1]
    best = None
    for (yy, zz) in ((y, z), (z, y)):
        v = NU(x + yy) * min(NU(x + zz) / 2, M(zz) + NP[yy + zz] / 2, 2 ** zz)
        best = v if best is None else min(best, v)
    assert best == int(best)
    return (0, int(best), Z(x) * PP(y, z) + O[x] * O[y] * O[z])

T18first, T18second = {}, {}
for lineno, line in enumerate(open("/home/agent3/lean/lift-check/even/round19/t18/result.final.md"), 1):
    if not 80 <= lineno <= 116:
        continue
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        key = tuple(int(v) for v in mm.group(1).split(','))
        cells = [c.strip() for c in mm.group(2).split('|')]
        f, s2 = [], []
        for c in cells[:3]:
            nums = [int(v) for v in re.findall(r'\d+', c)]
            f.append(nums[0]); s2.append(nums[-1])
        T18first[key] = tuple(f); T18second[key] = tuple(s2)
assert len(T18first) == 37
# every 3-split of eighteen with at most three classes is a row
allsplits = [(18,)] + [(a, 18 - a) for a in range(17, 8, -1)] + [(a, b, 18 - a - b) for a in range(16, 5, -1) for b in range(a, 0, -1) if 0 < 18 - a - b <= b]
assert sorted(allsplits) == sorted(T18first), (len(allsplits))
diff = []
for k in sorted(T18first):
    r = rules(k)
    if r != T18first[k]:
        diff.append((k, r, T18first[k]))
print("rows whose first numbers differ from the Rules alone:", diff)
# expected: (6,6,6) (96 by Lemma E666 (1), 1248 by Lemma 666) and (8,6,4) (1344 = 6*224 by T16's Lemma P86)
print("the second numbers:", {k: (T18first[k][2], T18second[k][2]) for k in T18first if T18first[k] != T18second[k]})
assert T18second[(10, 6, 2)][2] == 2 * 976 and T18second[(8, 8, 2)][2] == 2 * 816 and T18second[(15, 3)][2] == 8316
SPECIAL = [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)]
for name, T in (("second numbers (what Theorem A18 states)", T18second), ("first numbers (the Rules alone)", T18first)):
    rows = sorted(((sum(v), k) for k, v in T.items() if k not in SPECIAL), reverse=True)
    print(name, ": column sums outside the four special rows, largest first:", rows[:6])
    print("    rows above 8432:", [(k, s) for s, k in rows if s > 8432], " above 8528:", [(k, s) for s, k in rows if s > 8528])
print("special rows, T18's columns:", {k: (T18second[k], sum(T18second[k])) for k in SPECIAL})
# the text's sums
assert 7184 + 1248 + 96 == 8528 and 6006 + 136 + 4 * 580 == 8462 and 6960 + 170 + 1368 == 8498 and 7056 + 178 + 1248 == 8482
assert 2 * comb(18, 10) == 87516 and 2 * comb(14, 8) == 6006 and 38 * 36 == 1368 and 420 + 8 + 152 == 580 and 2 * comb(10, 6) == 420
assert 2 * (comb(6, 4) ** 3 + comb(6, 5) ** 3 + 1) == 7184
assert 87516 + 4 * 8432 + 2048 + 8206 == 131498 and 705432 + 131498 == 836930 and comb(22, 11) == 705432
# Remark M's sums for my part
assert 6006 + 272 + 2320 == 8598 and 6006 + 136 + 2456 == 8598 and 6006 + 272 + 2456 == 8734 and 6960 + 204 + 1440 == 8604 and 7056 + 178 + 1344 == 8578
assert 6006 + 8 + 2456 == 8470 and 6960 + 2 + 1440 == 8402 and 7056 + 1344 == 8400 and 6006 + 16 + 2320 == 8342
# T14's table (fourteen elements): columns II, III as R14a's proof of Lemma W reads them
T14 = {}
for line in open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        key = tuple(int(v) for v in mm.group(1).split(','))
        if sum(key) != 14 or key in T14:
            continue
        cells = [c.strip() for c in mm.group(2).split('|')]
        ii = int(re.findall(r'\d+', cells[0])[0]); iii = int(re.findall(r'\d+', cells[1])[0])
        T14[key] = (ii, iii)
print("T14 rows read:", len(T14))
v14 = sorted(((v[1] if len(k) == 2 else (v[0] + v[1] if len(k) == 3 else 0), k) for k, v in T14.items() if k != (10, 2, 2)), reverse=True)
print("fourteen elements, III (two classes) or II + III (three classes), outside (10,2,2), largest first:", v14[:6])
assert v14[0][0] == 570
print("all sums asserted")
