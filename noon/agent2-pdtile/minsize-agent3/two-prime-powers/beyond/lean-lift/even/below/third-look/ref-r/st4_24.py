# Statement 4 of role R at twenty-four elements, formed from its words with the lists of T24's "Given",
# against the five columns of T24's printed table (first number of a cell, and the second where there is one).
import re
from math import comb

T24 = open("/home/agent3/lean/lift-check/even/round24e/t24/result.final.md", encoding="utf-8").read()


def ints(s):
    return [int(x) for x in re.findall(r"\d+", s)]


m = re.search(r"\(8\) b\(r\), r = 1\.\.23: ([0-9, ]+)\n", T24)
bl = ints(m.group(1)); b = {r: bl[r - 1] for r in range(1, 24)}
m = re.search(r"NP\(r\), r = 2, 4, \.\.\., 24: ([0-9, ]+); NU\(r\), r = 1, 3, \.\.\., 23: ([0-9, ]+); os\(r\), r = 3, 5, \.\.\., 21: ([0-9, ]+)\n", T24)
NP = dict(zip(range(2, 25, 2), ints(m.group(1))))
NUo = dict(zip(range(1, 24, 2), ints(m.group(2))))
os_ = dict(zip(range(3, 22, 2), ints(m.group(3)))); os_[1] = 0


def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
def NU(r): return NUo[r] if r % 2 else Z(r) + NP[r]
def O(r): return b[r] - Z(r)
def PP(a, c): return (2 * O(a) * O(c) - (O(a) - os_[a]) * (O(c) - os_[c])) // 2


def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        if a >= m - a:
            out.append((a, m - a))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1:
                out.append((a, c, d))
    return out


def row(sp):
    """(equal sums, II other, III, N', row, rule, II by (R6'') or with rule D or None)"""
    m = sum(sp); E = II = III = 0; alt = None
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        rule = "(R1)"
    elif len(sp) == 2:
        a, c = sp
        if a % 2 == 0:
            III = (Z(a) + O(a)) * (Z(c) + O(c)) - Z(a) * Z(c); rule = "(R2)"
        else:
            III = PP(a, c); rule = "(R3)"
    else:
        x, y, z = sp
        odd = [v for v in sp if v % 2]
        if not odd:
            rule = "(R4)"
            for s in range(-min(sp), min(sp) + 1, 2):
                if s != 0:
                    E += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
            def tu(a, b_, c):
                t = NP[a + b_] * NP[a + c] // 2
                return t, min(t, NP[a + b_] * M(c), NP[a + c] * M(b_))
            tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
            II = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
            delta = min(NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x)
            alt = min(II, uX + uY + uZ + delta)
            III = (Z(x) + O(x)) * (Z(y) + O(y)) * (Z(z) + O(z)) - Z(x) * Z(y) * Z(z)
        elif 1 in sp:
            rule = "(R5)"
            l = list(sp); l.remove(1); a, c = l
            II = 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)
        else:
            rule = "(R6)"
            xe = [v for v in sp if v % 2 == 0][0]; yy, zz = odd
            II = min(NU(xe + yy) * min(NU(xe + zz) // 2, M(zz) + NP[yy + zz] // 2, 2 ** zz),
                     NU(xe + zz) * min(NU(xe + yy) // 2, M(yy) + NP[yy + zz] // 2, 2 ** yy))
            alt = min(NU(xe + yy) * M(zz), NU(xe + zz) * M(yy)) + NP[yy + zz] * 2 ** xe
            III = Z(xe) * PP(yy, zz) + O(xe) * O(yy) * O(zz)
    return E, II, III, NP[m], E + II + III + NP[m], rule, alt


table = {}
for l in T24.split("\n"):
    c = [x.strip() for x in l.split("|")]
    if len(c) >= 8 and re.fullmatch(r"\(\d+(,\d+){0,2}\)", c[1]) and sum(ints(c[1])) == 24:
        table[tuple(ints(c[1]))] = c[2:7]
assert len(table) == 61 and set(table) == set(splits(24))
same = 0; byrule = {}; r6pp_smaller = []; dchanges = 0; second_given = []
for sp in splits(24):
    E, II, III, N, R, rule, alt = row(sp)
    firsts = [ints(x.split(";")[0])[0] for x in table[sp]]
    seconds = {i: ints(table[sp][i].split(";")[1])[0] for i in range(5) if ";" in table[sp][i]}
    byrule[rule] = byrule.get(rule, 0) + 1
    if [E, II, III, N, R] == firsts:
        same += 1
    else:
        print("DIFFERENT", sp, [E, II, III, N, R], firsts)
    if rule == "(R6)" and alt < II:
        r6pp_smaller.append((sp, alt, II, R - II + alt))
    if rule == "(R4)" and alt < II:
        dchanges += 1
    if seconds:
        mine_all = {E, II, III, N, R}
        if alt is not None:
            mine_all |= {alt, R - II + alt}
        hit = {("equal sums", "II other", "III", "N'", "row")[i]: v for i, v in seconds.items() if v in mine_all}
        second_given.append((sp, rule, seconds, hit))
print("rows equal to the first numbers of T24's table in all five columns:", same, "of", len(table))
print("rows by rule:", byrule)
print("(R6'') smaller than (R6) in", len(r6pp_smaller), "rows (split, (R6''), (R6), row with (R6'')):")
for t in r6pp_smaller:
    print("   ", t)
print("rule D changes", dchanges, "rows of three even classes")
print("rows with second numbers; which of them a clause of Statement 4 ((R6'') or rule D beside the Rules) gives:")
for t in second_given:
    print("   ", t)
