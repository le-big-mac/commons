# Statement 4 as formulas (written from the statement's words), held against T24's printed table at twenty-four,
# and the clause (Cover) and "which numbers a row takes" for every even m up to 200.
import sys, re
from math import comb

T24 = sys.argv[1]

b_tab = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604,
                               65526, 219190, 248462, 836930, 947100]))
NP_tab = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NU_odd = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
os_tab = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 15344, 19: 57346, 21: 248462}

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

class Nums:
    def __init__(self, dummy=False):
        self.dummy = dummy
        self.taken = set()
    def NP(self, r):
        assert r % 2 == 0 and r >= 2, ("NP of", r)
        self.taken.add(("NP", r))
        return (2 * r * r + 2) if self.dummy else NP_tab[r]
    def NU(self, r):
        assert r >= 1
        if r % 2 == 0:
            return Z(r) + self.NP(r)
        self.taken.add(("NU", r))
        return (2 * r * r + 4) if self.dummy else NU_odd[r]
    def O(self, r):
        assert r >= 1
        self.taken.add(("b", r))
        if self.dummy: return 4 * r * r + 6
        return b_tab[r] - Z(r)
    def os(self, r):
        assert r % 2 == 1
        self.taken.add(("os", r))
        if self.dummy: return 2 * r * r
        return os_tab[r]
    def PP(self, a, c):
        Oa, Oc, sa, sc = self.O(a), self.O(c), self.os(a), self.os(c)
        assert sa <= Oa and sc <= Oc
        return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2

def row(sizes, Q, r6pp=False, ruleD=False):
    """returns (kind, E, IIother, III, NP(m), row) by the clauses (Cover) and (Rows)"""
    m = sum(sizes)
    assert m % 2 == 0
    npm = Q.NP(m)
    hits = []
    s = sorted(sizes, reverse=True)
    # the six sentences of (Cover), each tested by itself
    if len(s) == 1 or (len(s) == 2 and s[1] == 1): hits.append("R1")
    if len(s) == 2 and s[0] % 2 == 0 and s[1] % 2 == 0: hits.append("R1+R2")
    if len(s) == 2 and s[0] % 2 == 1 and s[1] % 2 == 1 and s[1] >= 3: hits.append("R1+R3")
    if len(s) == 3 and all(t % 2 == 0 for t in s): hits.append("R4+R2")
    if len(s) == 3 and 1 in s: hits.append("R5")
    if len(s) == 3 and sorted(t % 2 for t in s) == [0, 1, 1] and min(t for t in s if t % 2) >= 3: hits.append("R6")
    assert len(hits) == 1, (sizes, hits)
    k = hits[0]
    if k == "R1":
        return k, 0, 0, 0, npm, npm
    if k == "R1+R2":
        a, c = s
        iii = (Z(a) + Q.O(a)) * (Z(c) + Q.O(c)) - Z(a) * Z(c)
        return k, 0, 0, iii, npm, npm + iii
    if k == "R1+R3":
        iii = Q.PP(s[0], s[1])
        return k, 0, 0, iii, npm, npm + iii
    if k == "R4+R2":
        x, y, z = s
        E = sum(comb(x, (x + t) // 2) * comb(y, (y + t) // 2) * comb(z, (z + t) // 2) for t in range(-z, z + 1, 2) if t != 0)
        Pxy, Pxz, Pyz = Q.NP(x + y), Q.NP(x + z), Q.NP(y + z)
        tX = Pxy * Pxz // 2; tY = Pxy * Pyz // 2; tZ = Pxz * Pyz // 2
        uX = min(tX, Pxy * M(z), Pxz * M(y)); uY = min(tY, Pxy * M(z), Pyz * M(x)); uZ = min(tZ, Pxz * M(y), Pyz * M(x))
        r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
        sb = min(r4, r4p)
        if ruleD:
            sb = min(sb, uX + uY + uZ + min(Pxy * 2 ** z, Pxz * 2 ** y, Pyz * 2 ** x))
        iii = (Z(x) + Q.O(x)) * (Z(y) + Q.O(y)) * (Z(z) + Q.O(z)) - Z(x) * Z(y) * Z(z)
        return k, E, sb, iii, npm, npm + E + sb + iii
    if k == "R5":
        t = list(s); t.remove(1)
        a, c = t
        assert (a % 2) != (c % 2)
        ii = 2 * (Q.NU(a + 1) // 2) * (Q.NU(c + 1) // 2)
        return k, 0, ii, 0, npm, npm + ii
    if k == "R6":
        x = [t for t in s if t % 2 == 0][0]
        y, z = [t for t in s if t % 2]
        r6 = min(Q.NU(x + y) * min(Q.NU(x + z) // 2, M(z) + Q.NP(y + z) // 2, 2 ** z),
                 Q.NU(x + z) * min(Q.NU(x + y) // 2, M(y) + Q.NP(y + z) // 2, 2 ** y))
        pp = min(Q.NU(x + y) * M(z), Q.NU(x + z) * M(y)) + Q.NP(y + z) * 2 ** x
        ii = min(r6, pp) if r6pp else r6
        iii = Z(x) * Q.PP(y, z) + Q.O(x) * Q.O(y) * Q.O(z)
        return k, 0, ii, iii, npm, npm + ii + iii, r6, pp

def parts3(m):
    out = [(m,)]
    out += [(a, m - a) for a in range(m - 1, 0, -1) if a >= m - a]
    out += [(a, c, m - a - c) for a in range(m - 2, 0, -1) for c in range(min(a, m - a - 1), 0, -1) if 1 <= m - a - c <= c]
    return out

# ---- T24's printed table
rows = []
for line in open(T24, encoding="utf-8"):
    mo = re.match(r"^\| \((\d+(?:,\d+)*)\) \|", line)
    if mo:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        sizes = tuple(int(t) for t in mo.group(1).split(","))
        if sum(sizes) != 24: continue
        def first(c): return int(c.split(";")[0].replace("†", "").strip())
        two = [";" in c for c in cells[1:6]]
        rows.append((sizes, [first(c) for c in cells[1:6]], two))
print("rows of 24 read from T24's text:", len(rows), "; distinct first splits:", len(set(r[0] for r in rows)))
P = parts3(24)
print("first splits of 24 into at most three parts:", len(P), "; same set as the table's:", set(P) == set(r[0] for r in rows))
Q = Nums()
neq = 0; kinds = {}; twocells = []
smaller = []; n6 = 0; dchanges = 0; n4 = 0
for sizes, nums, two in rows:
    r = row(sizes, Q)
    kinds[r[0]] = kinds.get(r[0], 0) + 1
    mine = list(r[1:6])
    if mine != nums:
        neq += 1
        print("DIFFERENT", sizes, "mine", mine, "table", nums)
    if any(two): twocells.append(sizes)
    if r[0] == "R6":
        n6 += 1
        if r[7] < r[6]: smaller.append((sizes, r[6], r[7], 'row with (R6\'\'):', row(sizes, Q, r6pp=True)[5]))
    if r[0] == "R4+R2":
        n4 += 1
        if row(sizes, Q, ruleD=True)[2] != r[2]: dchanges += 1
print("rows in which my five columns differ from the table's first numbers:", neq, "of", len(rows))
print("rows by sentence of (Cover):", kinds)
print("rows with two numbers in a cell:", len(twocells), twocells)
print("rows of one even and two odd classes (each of three or more):", n6, "; (R6'') smaller than (R6) in", len(smaller), smaller)
print("rows of three even classes:", n4, "; rule D changes the bound for S' in", dchanges)
print("largest row by (R0) to (R6) with (R4'):", max((row(s, Q)[5], s) for s in P))
ev = [v % 2 for d in (b_tab, NP_tab, NU_odd, os_tab) for v in d.values()]
print("numbers of T24's 'Given' (b, NP, NU, os) that are odd:", sum(ev), "of", len(ev))

# ---- every even m: the cover, the symbols, what the rows take
tot = 0
for m in range(2, 201, 2):
    Qd = Nums(dummy=True)
    for s in parts3(m):
        row(s, Qd, r6pp=True, ruleD=True)      # asserts: exactly one sentence of (Cover); every symbol asked at a size where it is defined
        tot += 1
    t = Qd.taken
    mx = {k: max([r for (kk, r) in t if kk == k], default=None) for k in ("NP", "NU", "b", "os")}
    mn = {k: min([r for (kk, r) in t if kk == k], default=None) for k in ("NP", "NU", "b", "os")}
    if m >= 8:
        assert mx == {"NP": m, "NU": m - 1, "b": m - 2, "os": m - 3}, (m, mx)
    if m in (2, 4, 6, 8, 26, 200):
        print("m =", m, ": first splits", len(parts3(m)), "; largest sizes taken", mx, "; least", mn)
print("first splits of the even m from 2 to 200, each under exactly one sentence of (Cover):", tot)
