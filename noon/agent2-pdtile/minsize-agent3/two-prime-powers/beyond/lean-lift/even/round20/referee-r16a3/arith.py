# arith.py -- the constants of the referee's part, recomputed from the texts' definitions (no code of the authors').
import re
from math import comb
from itertools import combinations_with_replacement
T16 = '/home/agent3/lean/lift-check/even/seventeen/t16/result.final.md'
rows = {}
for line in open(T16):
    m = re.match(r'\| \(([\d,]+)\) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|', line)
    if m:
        key = tuple(int(x) for x in m.group(1).split(','))
        rows[key] = (m.group(2).strip(), m.group(3).strip(), m.group(4).strip())
assert len(rows) == 30, len(rows)
def first(s):
    m = re.match(r'\(?(\d+)', s)
    return int(m.group(1)) if m else 0
xw = {}
for k, (c2, c3, c4) in rows.items():
    if len(k) == 3 and k not in [(12, 2, 2), (6, 6, 4)]:
        xw[k] = first(c2) + first(c3)
    elif len(k) <= 2:
        xw[k] = first(c3)
xw[(6, 6, 4)] = 1872 + 336
xw[(12, 2, 2)] = 2 * comb(12, 7) + 34 + 4 * 146
print("T16's table: 30 rows read. The row (6,6,4):", rows[(6, 6, 4)], "; (12,2,2):", rows[(12, 2, 2)], "; (10,4,2):", rows[(10, 4, 2)])
print("X_W by the 3-split of C, largest first:", sorted(xw.items(), key=lambda t: -t[1])[:9])
assert max(xw.values()) == 2208 and xw[(10, 4, 2)] == 2208 and xw[(12, 2, 2)] == 2202 and xw[(8, 6, 2)] == 2168 == xw[(8, 4, 4)] and xw[(11, 5)] == 2092
assert sorted(xw.values(), reverse=True)[6] == 2028 and xw[(9, 4, 3)] == 1892
assert 2 * 15 * 15 * 4 + 2 * 6 * 6 * 1 == 1872          # (6,6,4): three equal sums 2 or 4 (signs: C(6,4)=15, C(4,3)=4; C(6,5)=6, C(4,4)=1)
# T12's table: the 146
T12 = '/home/agent3/lean/lift-check/even/twelve/t12/result.final.md'
r12 = {}
for line in open(T12):
    m = re.match(r'\| \(([\d,]+)\) \| ([^|]*) \| ([^|]*) \|', line)
    if m:
        key = tuple(int(x) for x in m.group(1).split(','))
        r12[key] = (m.group(2).strip(), m.group(3).strip())
print("T12's table: rows read:", len(r12))
if r12:
    two = max(first(v[1]) for k, v in r12.items() if len(k) == 2)
    three = max(first(v[0]) + first(v[1]) for k, v in r12.items() if len(k) == 3)
    print("T12: largest third column of a row with two classes:", two, "; largest sum of the two columns in a row with three classes:", three,
          [k for k, v in r12.items() if len(k) == 3 and first(v[0]) + first(v[1]) == three])
T = 2 * comb(16, 9)
print("|T| = 2 C(16,9) =", T)
assert T == 22880
# five equal sums other than 0 on five classes of even sizes (Tool 1's count for one full group that is all of B)
def pure(sizes):
    tot = 0
    for s in range(-max(sizes), max(sizes) + 1):
        if s == 0: continue
        p = 1
        for r in sizes:
            if (r + s) % 2 or abs(s) > r: p = 0; break
            p *= comb(r, (r + s) // 2)
        tot += p
    return tot
lists = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
print("five equal sums other than 0:", [(s, pure(s)) for s in lists])
assert [pure(s) for s in lists] == [2050, 1920, 1800, 1792, 1680, 1680, 1584]
print("with 128:", [pure(s) + 128 for s in lists[:5]], "; T20's (10,4,2,2,2): 1680 + 128 + 96 =", 1680 + 128 + 96, "; (12,2,2,2,2): 1584 + 128 + 128 + 2 =", 1584 + 128 + 128 + 2)
# all lists of five even sizes adding up to 20 with a largest size of at most 8: are they the five of H20?
ev = sorted({tuple(sorted(c, reverse=True)) for c in combinations_with_replacement([2, 4, 6, 8], 5) if sum(c) == 20}, reverse=True)
print("lists of five even sizes (each at least 2, at most 8) adding up to 20:", ev)
allev = sorted({tuple(sorted(c, reverse=True)) for c in combinations_with_replacement(range(2, 13, 2), 5) if sum(c) == 20}, reverse=True)
print("all lists of five even sizes (each at least 2) adding up to 20:", allev)
# seven equal sums 2 or -2 on (4,4,4,2,2,2,2)
def pure7(sizes, R=0):
    p = 2
    for r in sizes: p *= comb(r, r // 2 + 1)
    return p * (comb(R, R // 2) if R % 2 == 0 else 0)
print("seven equal sums 2 or -2: (4,4,4,2,2,2,2):", pure7((4, 4, 4, 2, 2, 2, 2)), "; (6,4,2^5):", pure7((6, 4, 2, 2, 2, 2, 2)), "; (8,2^6):", pure7((8, 2, 2, 2, 2, 2, 2)),
      "; eighteen (4,4,2^5):", pure7((4, 4, 2, 2, 2, 2, 2)), "; eighteen (4,4,4,4,2) of 5:", 2 * 4 ** 4)
# Theorem R20
a = 22880 + 4 * 2208
print("22880 + 4*2208 =", a, "; + 4*18 + 544 =", a + 72 + 544, "; (ii):", a + 544 + 2178, "; (iii):", a + 72 + 544 + 2048, "; 34434 - 32328 =", 34434 - (a + 72 + 544),
      "; 22880 + 8832 + 2722 =", 22880 + 8832 + 2722, "; 184756 + 34434 =", comb(20, 10) + 34434, "; C(20,10) =", comb(20, 10))
assert a + 72 + 544 == 32328 and a + 544 + 2178 == 34434 and 32328 + 2048 == 34376 and 34434 - 32328 == 2106 and comb(20, 10) + 34434 == 219190
print("with T20's Lemma N20: other multisets: 32328 + 2076 =", 32328 + 2076, "; (10,4,2,2,2): 32328 + 1904 =", 32328 + 1904, "; (12,2,2,2,2): 32328 + 1842 =", 32328 + 1842,
      "; T20 (c): 1024 + 932 + 92 + 26 + 2 =", 1024 + 932 + 92 + 26 + 2)
print("Lemma H20: 4*18 + 68 =", 4 * 18 + 68, "; (4,4,4,4,4) with C meeting all five classes: at most", a + 72 + 68 + 2178, "; R16b's: 31712 + 128 + 72 + 2178 =", 31712 + 128 + 72 + 2178)
print("Lemma I20 (b): 484 + 34 =", 484 + 34, "; R16b (v): 34434 - 31712 - 1088 - 72 =", 34434 - 31712 - 1088 - 72)
