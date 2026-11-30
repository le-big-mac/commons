# Referee, second look, part A: named multisets (Remark X, O21's Proposition X), the reductions for Remark G (b),
# the tables with 544 for 2412 against O21's table, the tables with n(12) = 126 and omega(13) = 252, the thresholds.
import re, time
from math import comb
import numpy as np
import rc_count as C
import rc_tables as T

BASE = "/home/agent3/lean/lift-check/even/round21/"
fac = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1}


def first_list(text):
    m = re.search(r"\[(\d+(?:, \d+){20})\]", text)
    return [int(x) for x in m.group(1).split(", ")]


def count(B, fc):
    cn = C.Counter(B, fc)
    seen = np.zeros(0, dtype=np.int64)
    least = {}
    for d in sorted(C.divisors(fc), key=C.dval):
        x = cn.bad_at(d)
        new = np.setdiff1d(x, seen)
        if len(new):
            least[C.dval(d)] = 2 * len(new)
        seen = np.union1d(seen, x)
    return 2 * len(seen), least


def classes(B, fc):
    out = {}
    for p in sorted(fc):
        g = C.level_groups(B, p, 1)
        out[p] = sorted((len(c) for c in list(g.values())[0].values()), reverse=True)
    return out


t21 = open(BASE + "t21/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
lineX = [l for l in t21 if l.startswith("**Remark X")][0]
mineX = first_list(lineX)
press = open("rc_press-21.out").read()
mine_out = first_list([l for l in press.split("\n") if "best case3" in l][0])
print("Remark X: the multiset in the text equals the one of my output file:", mineX == mine_out)
c, least = count(mineX, fac)
print("  count", c, "; by the least divisor", least)
print("  classes at the first level:", classes(mineX, fac), "; single structure at 5:", C.single_structure(mineX, 5, 1), "; at 7:", C.single_structure(mineX, 7, 1), "; 3-split sizes", [len(x) for x in C.split3(mineX, 1)[1]])
o21 = open(BASE + "o21/result.as-returned.md", encoding="utf-8").read().split("\n")
lineO = [l for l in o21 if l.startswith("**Statement 9. Proposition X")][0]
oX = first_list(lineO)
c2, least2 = count(oX, fac)
print("O21's Proposition X: count", c2, "; by the least divisor", least2)
print("  classes:", classes(oX, fac), "; the same multiset as mine:", sorted(oX) == sorted(mineX))
brief = first_list(open(BASE + "brief-referee-t21c.md", encoding="utf-8").read())
for p in (7, 5, 3):
    f2 = {q: 1 for q in fac if q != p}
    n2 = C.dval(f2)
    cc, _ = count([b % n2 for b in brief], f2)
    print("the brief's multiset reduced modulo 4849845/%d = %d: count %d" % (p, n2, cc))

# thresholds for eighteen elements in the row (18,3)
for target in (248462, 248458, 247170, 246038, 245886):
    print("row (18,3) stays at or below %d for a bound for eighteen elements up to %d" % (target, (target - 62838) // 2))
print("row (18,3) with 57898:", 62838 + 2 * 57898, "; with 89204:", 62838 + 2 * 89204)

# what the crude lemmas give on moduli prime to 7 and prime to 5
N7, N5 = 13006, 48620
rows = {s: sum(T.row(s, 62838)) for s in T.splits(21) if s != (19, 1, 1)}
top = max(rows.values())
print("prime to 7: first case", 62838 - N7 + top, "; second case", 184756 + 38610 + 932 + 254 + 20 + 6 + 2178,
      "; third case", 184756 + 48620 + 932 + 254 + 20 + 6 + (92 + 26 + 2))
print("prime to 5: first case", 62838 - N5 + top, "; second case with 2178:", 184756 + 13006 + 932 + 254 + 20 + 6 + 2178)

# the rows with 544 for 2412, against O21's table
base_rows = {s: T.row(s, 62838) for s in T.splits(21) if s != (19, 1, 1)}
T.NPRIME[18] = 544
T.NB[18] = comb(18, 9) + 544
new_rows = {s: T.row(s, 62838) for s in T.splits(21) if s != (19, 1, 1)}
tab = {}
for l in o21:
    m = re.match(r"\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", l)
    if m:
        tab[tuple(int(x) for x in m.group(1).split(","))] = tuple(int(m.group(i)) for i in (2, 3, 4, 5))
diff = [(s, new_rows[s], tab.get(s)) for s in new_rows if tab.get(s) != (62838, new_rows[s][0], new_rows[s][1], 62838 + sum(new_rows[s]))]
print("O21's table: rows parsed", len(tab), "; rows that differ from my rules with 544:", diff)
print("rows that change between 2412 and 544 (split, total with 2412, total with 544):",
      [(s, 62838 + sum(base_rows[s]), 62838 + sum(new_rows[s])) for s in base_rows if base_rows[s] != new_rows[s]])
print("largest row with 544:", max((62838 + sum(v), s) for s, v in new_rows.items()))
T.NPRIME[18] = 2412
T.NB[18] = comb(18, 9) + 2412

# the level of 7 with n(12) = 126 and omega(13) = 252
before = {(sz, R): v for v, sz, R in T.level7_table(21)}
w_before = [T.W7(R) for R in range(15)]
T.P5B[13] = 252
T.W7.cache_clear()
after = {(sz, R): v for v, sz, R in T.level7_table(21)}
w_after = [T.W7(R) for R in range(15)]
ch = sorted(((before[k], after[k], k) for k in before if before[k] != after[k]), reverse=True)
print("level of 7 with 252 for 330 at thirteen elements: structures whose number changes:", len(ch), "; the largest of them (before, after, structure):", ch[:4])
print("  W(R) changes at R =", [R for R in range(15) if w_before[R] != w_after[R]], "; top three after:", sorted(after.values(), reverse=True)[:3])
