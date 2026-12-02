# Role J20, checks (a) and (e) for the table, and part 3 (the footing one level down).
#  (a) the first splits of twenty elements formed from the definition, against the rows of T20's table;
#  (e) T20's table: row = sum of its columns, row + 184756, closed/open, and the columns formed again from T20's
#      Rules (R0) to (R6) with the numbers O, NP, NU, os of the "Given" of Theorem A20, each parsed from the final text;
#  part 3: for each of those numbers: the rows that it enters, and how large it may be before a closed row opens.
import re, math, json, random, itertools, sys
import cnt20

EV = "/home/agent3/lean/lift-check/even/"
T20 = EV + "round20/t20/result.final.md"
lines = open(T20, encoding="utf-8").read().split("\n")
C = math.comb
Zc = lambda r: C(r, r // 2) if r % 2 == 0 else 0
Mc = lambda r: C(r, r // 2)
TOP = 34434
SUM0 = C(20, 10)

# ------------------------------------------------------------------ the "Given" of Theorem A20, parsed
[given] = [l for l in lines if l.startswith("**Theorem A20 (the table).**")]


def numlist(pattern):
    m = re.search(pattern, given)
    assert m, pattern
    return [int(x) for x in m.group(1).split(", ")]


Ol = numlist(r"O\(r\) = ([\d, ]+) for r = 1, …, 18")
NPl = numlist(r"NP\(r\) = ([\d, ]+) for r = 2, 4, …, 18")
NUl = numlist(r"NU\(r\) = ([\d, ]+) for r = 1, 3, …, 19")
osl = numlist(r"os\(r\) = ([\d, ]+) for r = 3, 5, …, 15")
assert len(Ol) == 18 and len(NPl) == 9 and len(NUl) == 10 and len(osl) == 7
BASE = {}
for r, v in zip(range(1, 19), Ol):
    BASE[("O", r)] = v
for r, v in zip(range(2, 19, 2), NPl):
    BASE[("NP", r)] = v
for r, v in zip(range(1, 20, 2), NUl):
    BASE[("NU", r)] = v
for r, v in zip(range(3, 16, 2), osl):
    BASE[("os", r)] = v
m = re.search(r"\|N′\(B\)\| ≤ (\d+);", given)
BASE[("N20", 20)] = int(m.group(1))
# the numbers of the row lemmas (the second numbers, marked †), each cut from the lemma's own statement
def lemma_num(head, pattern):
    [l] = [x for x in lines if x.startswith(head)]
    m = re.search(pattern, l)
    assert m, head
    return int(m.group(1))
DAG = {
    (17, 3): lemma_num("**Lemma L173", r"= \*\*(\d+)\*\*, and so at most"),
    (15, 5): lemma_num("**Lemma L155", r"\|III\(B\) \\ F_0\| ≤ \*\*(\d+)\*\*"),
    (10, 8, 2): lemma_num("**Lemma P108", r"3-split \(10,8,2\) has \|III \\ F_0\| ≤ (\d+)"),
    (12, 6, 2): lemma_num("**Lemma P126", r"3-split \(12,6,2\) has \|III \\ F_0\| ≤ (\d+)"),
    (8, 6, 6): lemma_num("**Lemma P866", r"3-split \(8,6,6\) has \|III \\ F_0\| ≤ (\d+)"),
}
[gl] = [l for l in lines if l.startswith("**Given** (by name and place")]
p106 = int(re.search(r"Lemma P106 \((\d+)\)", gl).group(1))
p88 = int(re.search(r"Lemma P88 \((\d+)\)", gl).group(1))
DAG[(10, 6, 4)] = 6 * p106
DAG[(8, 8, 4)] = 6 * p88


# ------------------------------------------------------------------ the Rules, as T20 states them
def rules(split, G):
    """the four columns (E, II other, III, N') by the Rules alone."""
    O = lambda r: G[("O", r)]
    NP = lambda r: G[("NP", r)]
    def NU(r):
        return G[("NU", r)] if r % 2 == 1 else Zc(r) + NP(r)
    def os_(r):
        return G.get(("os", r), O(r))          # no os given: the trivial os(r) = O(r)
    def PP(a, b):
        v = O(a) * O(b) - (O(a) - os_(a)) * (O(b) - os_(b)) / 2
        return v
    Np = G[("N20", 20)]
    s = split
    if len(s) == 1 or s == (19, 1):
        return 0, 0, 0, Np                                               # (R1)
    if len(s) == 2:
        a, b = s
        if a % 2 == 0:                                                   # (R1), (R2)
            III = (Zc(a) + O(a)) * (Zc(b) + O(b)) - Zc(a) * Zc(b)
        else:                                                            # (R1), (R3)
            III = PP(a, b)
        return 0, 0, III, Np
    x, y, z = s
    if all(t % 2 == 0 for t in s):                                       # (R4), (R2)
        E = sum(C(x, (x + t) // 2) * C(y, (y + t) // 2) * C(z, (z + t) // 2)
                for t in range(-20, 21) if t != 0 and (x + t) % 2 == 0 and abs(t) <= min(x, y, z))
        def tu(a, b, c):          # the class a, the two others b, c
            t = NP(a + b) * NP(a + c) / 2
            u = min(t, NP(a + b) * Mc(c), NP(a + c) * Mc(b))
            return t, u
        tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
        S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        III = math.prod(Zc(t) + O(t) for t in s) - math.prod(Zc(t) for t in s)
        return E, S, III, Np
    if 1 in s:                                                           # (R5)
        a, b = [t for t in s if t != 1] if s.count(1) == 1 else (s[0], 1)
        II = 2 * (NU(a + 1) / 2) * (NU(b + 1) / 2)
        return 0, II, 0, Np
    ev = [t for t in s if t % 2 == 0][0]                                 # (R6)
    od = [t for t in s if t % 2 == 1]
    def one(yy, zz):
        return NU(ev + yy) * min(NU(ev + zz) / 2, Mc(zz) + NP(yy + zz) / 2, 2 ** zz)
    II = min(one(od[0], od[1]), one(od[1], od[0]))
    III = Zc(ev) * PP(od[0], od[1]) + O(ev) * O(od[0]) * O(od[1])
    return 0, II, III, Np


# ------------------------------------------------------------------ the table, parsed from the final text
i0 = [i for i, l in enumerate(lines) if l.startswith("| 3-split | equal sums |")]
assert len(i0) == 1
rows = []
i = i0[0] + 2
while lines[i].startswith("|"):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    rows.append(cells)
    i += 1
def nums(cell):
    return [int(x) for x in re.findall(r"\d+", re.sub(r"\(4,4,4,4,4\)", "", cell))]
table = {}
for cells in rows:
    split = tuple(int(x) for x in re.findall(r"\d+", cells[0]))
    assert split not in table
    table[split] = cells
print("(a) T20's table: %d rows, all different" % len(table))

# ------------------------------------------------------------------ (a) the first splits from the definition
found = set()
# every vector of class sizes modulo 3 (level 1), and the same one and two levels up (the levels below in one class)
for lev in (1, 2, 3):
    n = 3 ** lev
    step = 3 ** (lev - 1)
    for c0 in range(21):
        for c1 in range(21 - c0):
            c2 = 20 - c0 - c1
            B = [0] * c0 + [step] * c1 + [2 * step] * c2
            sp, j, _ = cnt20.first_split(B, n)
            assert (j is None) == (max(c0, c1, c2) == 20)
            found.add(sp)
vec = 3 * 231
# multisets that no power of 3 dividing n parts: moduli prime to 3, and one class modulo the full power of 3
unparted = 0
for n, B in [(1, [0] * 20), (5, list(range(5)) * 4), (35, list(range(20))), (7, [3] * 20), (2835, [81 * t for t in range(20)]),
             (45, [9 * t + 4 for t in range(5)] * 4), (1001, list(range(0, 1000, 50)))]:
    sp, j, _ = cnt20.first_split(B, n)
    assert j is None and sp == (20,)
    found.add(sp)
    unparted += 1
rnd = random.Random(2020)
MODS = [3, 9, 15, 21, 27, 45, 63, 81, 105, 135, 189, 243, 315, 405, 945, 2835, 8505, 14175, 35, 55, 1001]
rcount = 0
for n in MODS:
    for _ in range(3000):
        k = rnd.choice([1, 1, 2, 3])
        if k == 1:
            B = [rnd.randrange(n) for _ in range(20)]
        else:   # put the twenty into few classes modulo a power of 3, so that deep and uneven splits occur
            q = 3 ** rnd.choice([1, 2, 3, 4])
            base = [rnd.randrange(n) for _ in range(k)]
            B = [(rnd.choice(base) + q * rnd.randrange(n)) % n for _ in range(20)]
        sp, j, parts = cnt20.first_split(B, n)
        assert sum(sp) == 20 and len(sp) <= 3 and (len(sp) >= 2 or j is None)
        found.add(sp)
        rcount += 1
parts20 = {p for p in itertools.product(range(1, 21), repeat=3) if p[0] >= p[1] >= p[2] and sum(p) == 20} | \
          {(a, 20 - a) for a in range(10, 20)} | {(20,)}
print("    first splits met, from the definition: %d  (over %d vectors of class sizes modulo 3, 9, 27; %d multisets "
      "that no power of 3 dividing n parts; %d random multisets on %d moduli)" % (len(found), vec, unparted, rcount, len(MODS)))
print("    the partitions of 20 into one, two or three parts: %d = 1 + %d + %d" %
      (len(parts20), sum(1 for p in parts20 if len(p) == 2), sum(1 for p in parts20 if len(p) == 3)))
assert found == set(table) == parts20
print("    ASSERTED: the set of first splits met = the set of rows of T20's table = those partitions; a multiset that "
      "no power of 3 dividing n parts has the first split (20), which is a row")

# ------------------------------------------------------------------ (e) the table against itself and against the Rules
def close(v):
    return int(v) if abs(v - round(v)) < 1e-9 else v
bad = 0
closed_ret, open_ret, closed_now, open_now = [], [], [], []
rowfirst, rowret, rownow = {}, {}, {}
for split, cells in table.items():
    E, II, III, Np = [close(v) for v in rules(split, BASE)]
    cE, cII, cIII, cN, cRow, cAll = [nums(c) for c in cells[1:7]]
    # the first numbers: by the Rules alone
    ok = (cE[0] == E and cII[0] == II and cIII[0] == III and cN[0] == Np and cRow[0] == E + II + III + Np)
    # the second numbers (†): III with the lemma named
    if split in DAG:
        ok = ok and "†" in cells[3] and cIII[1] == DAG[split] and cRow[1] == E + II + DAG[split] + Np
        ret = cRow[1]
    else:
        ok = ok and "†" not in cells[3]
        ret = cRow[0]
    now = ret
    if "§" in cells[5]:
        now = [int(x) for x in re.findall(r"(\d+) §", cells[5])][0]
        # formed again from the § numbers of the columns
        sII = [int(x) for x in re.findall(r"(\d+)(?: under \(4,4,4,4,4\))? §", cells[2])]
        sIII = [int(x) for x in re.findall(r"(\d+) §", cells[3])]
        ok = ok and now == E + (sII[0] if sII else cII[0]) + (sIII[0] if sIII else (DAG.get(split, III))) + Np
    # row + 184756
    ok = ok and cAll[0] == ret + SUM0 and (len(cAll) == 1 or cAll[-1] == now + SUM0)
    # the last cell
    last = cells[7]
    if ret <= TOP:
        ok = ok and last.startswith("closed")
        closed_ret.append(split)
    else:
        ok = ok and last.startswith("**open**") and ("(%d above)" % (ret - TOP)) in last
        open_ret.append(split)
    if now <= TOP:
        closed_now.append(split)
        if ret > TOP:
            ok = ok and "§ closed" in last and ("%d to spare" % (TOP - now)) in last
    else:
        open_now.append(split)
        if now != ret:
            ok = ok and ("§ **open** (%d above)" % (now - TOP)) in last
    rowfirst[split], rowret[split], rownow[split] = cRow[0], ret, now
    if not ok:
        bad += 1
        print("    DIFFERENCE in row", split, cells, (E, II, III, Np))
print("(e) T20's table against its own Rules with the numbers of its 'Given' (my program for the Rules): rows that "
      "differ in a column, in 'row', in 'row + %d' or in closed/open: %d of %d" % (SUM0, bad, len(table)))
assert bad == 0
print("    as returned (the numbers before §): closed %d, open %d: %s" %
      (len(closed_ret), len(open_ret), ", ".join("%s: %d" % (str(s).replace(" ", ""), rowret[s]) for s in sorted(open_ret, key=lambda s: -rowret[s]))))
print("    as it now stands (with §): closed %d, open %d: %s" %
      (len(closed_now), len(open_now), ", ".join("%s: %d" % (str(s).replace(" ", ""), rownow[s]) for s in sorted(open_now, key=lambda s: -rownow[s]))))
byrules = [s for s in table if rowfirst[s] <= TOP]
print("    by the Rules alone, with Lemma N20's %d: closed %d; open: %s" %
      (BASE[("N20", 20)], len(byrules), ", ".join("%s: %d" % (str(s).replace(" ", ""), rowfirst[s]) for s in sorted(set(table) - set(byrules), key=lambda s: -rowfirst[s]))))
top39 = sorted(closed_ret, key=lambda s: -rowret[s])
print("    the largest closed rows as returned: " + "; ".join("%s: %d (%d in all, %d to spare)" %
      (str(s).replace(" ", ""), rowret[s], rowret[s] + SUM0, TOP - rowret[s]) for s in top39[:4]))
print("    the largest closed rows as it now stands: " + "; ".join("%s: %d (%d in all)" %
      (str(s).replace(" ", ""), rownow[s], rownow[s] + SUM0) for s in sorted(closed_now, key=lambda s: -rownow[s])[:4]))

# ------------------------------------------------------------------ part 3: each given number, where it enters
def rowval(split, G):
    E, II, III, Np = rules(split, G)
    if split in DAG:
        III = DAG[split]          # the lemma's number, held fixed (what the lemma itself takes: its own "Given")
    return E + II + III + Np
print()
print("part 3: each number of the 'Given' of Theorem A20: the rows whose number by the Rules moves when it moves, "
      "and the largest value at which every one of the %d rows closed as returned stays at most %d "
      "(the rows closed by a lemma (†) with the lemma's number for III held fixed)" % (len(closed_ret), TOP))
names = {"O": "O(%d)", "NP": "NP(%d)", "NU": "NU(%d)", "os": "os(%d)", "N20": "|N'| of twenty (Lemma N20; r = %d)"}
foot = []
for key in sorted(BASE, key=lambda k: (["O", "NP", "NU", "os", "N20"].index(k[0]), k[1])):
    v = BASE[key]
    G = dict(BASE); G[key] = v + 2
    enters_rules = [s for s in table if tuple(rules(s, G)) != tuple(rules(s, BASE))]
    enters = [s for s in closed_ret if rowval(s, G) != rowval(s, BASE)]
    enters_open = [s for s in open_ret if tuple(rules(s, G)) != tuple(rules(s, BASE))]
    # largest value keeping all the closed rows closed
    lo, hi = v, 2 ** 21
    def allclosed(val):
        G2 = dict(BASE); G2[key] = val
        return all(rowval(s, G2) <= TOP for s in closed_ret)
    assert allclosed(lo)
    if allclosed(hi):
        thr, first = None, None
    else:
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if allclosed(mid):
                lo = mid
            else:
                hi = mid
        thr = lo
        G2 = dict(BASE); G2[key] = thr + 1
        first = [s for s in closed_ret if rowval(s, G2) > TOP]
    foot.append({"name": names[key[0]] % key[1], "value": v, "enters_closed": enters, "enters_open": enters_open,
                 "enters_rules_only": [s for s in enters_rules if s not in enters and s not in enters_open],
                 "threshold": thr, "first_to_open": first})
    print("    %-10s = %-6d closed rows it enters: %-2d %s; open rows (as returned): %s; rows where it enters the Rules' "
          "number only (closed by a lemma): %s; stays closed up to: %s%s" %
          (names[key[0]] % key[1], v, len(enters), " ".join(str(s).replace(" ", "") for s in enters) or "none",
           " ".join(str(s).replace(" ", "") for s in enters_open) or "none",
           " ".join(str(s).replace(" ", "") for s in foot[-1]["enters_rules_only"]) or "none",
           "any value up to 2^21" if thr is None else thr,
           "" if thr is None else " (room %d; the first row to open: %s)" % (thr - v, " ".join(str(s).replace(" ", "") for s in first))))
json.dump({"foot": foot, "rowret": {str(k): v for k, v in rowret.items()}, "rownow": {str(k): v for k, v in rownow.items()},
           "closed_ret": [str(s) for s in closed_ret], "open_ret": [str(s) for s in open_ret],
           "base": {"%s(%d)" % k: v for k, v in BASE.items()}, "dag": {str(k): v for k, v in DAG.items()}},
          open("rows44.json", "w"), default=str)

# beta(18): the row (18,2)
G = dict(BASE)
b18 = BASE[("O", 18)]
print()
print("    beta(18): O(18) = %d = 57604 - C(18,9) = 57604 - %d; the row (18,2) is 2*O(18) + %d = %d; with 9278 "
      "(T18's Theorem A18, as T20's Remark 18 has it) it is %d" % (b18, C(18, 9), BASE[("N20", 20)], rowval((18, 2), BASE),
                                                                 2 * 9278 + BASE[("N20", 20)]))
assert b18 == 57604 - C(18, 9)


# ------------------------------------------------------------------ added after the referees' reports
# (referee j20a's change 4) the rows in whose Rules' formula a number STANDS, whether it binds or not:
# the Rules are run with a dictionary that notes every number that is looked up.
class Noting(dict):
    def __init__(self, d):
        super().__init__(d); self.seen = set()
    def __getitem__(self, k):
        self.seen.add(k); return super().__getitem__(k)
    def get(self, k, default=None):
        self.seen.add(k); return super().get(k, default)
print()
print("added after the reports: the rows in whose formulas (Rules (R1) to (R6)) a number is looked up, bound or not")
for key in [("NP", 18), ("O", 18), ("NU", 15), ("os", 15)]:
    stands_closed, stands_open = [], []
    for sp in table:
        G = Noting(BASE)
        rules(sp, G)
        hit = key in G.seen or (key == ("NP", 18) and False)
        if hit:
            (stands_closed if sp in closed_ret else stands_open).append(sp)
    print("    %s(%d): looked up in %d closed rows: %s; in the open rows: %s" %
          (key[0], key[1], len(stands_closed), " ".join(str(x).replace(" ", "") for x in stands_closed) or "none",
           " ".join(str(x).replace(" ", "") for x in stands_open) or "none"))
# NU(18) = Z(18) + NP(18) is looked up through NP(18) for an even size: the row (17,2,1) by (R5)
G = dict(BASE); G[("NP", 18)] = 10 ** 12
same = all(rowval(sp, G) == rowval(sp, BASE) for sp in closed_ret)
moved = [sp for sp in table if tuple(rules(sp, G)) != tuple(rules(sp, BASE))]
print("    with NP(18) = 10^12 in the place of 544: every one of the 39 closed rows keeps its number: %s; rows whose "
      "numbers move: %s" % (same, " ".join(str(x).replace(" ", "") for x in moved)))
assert same
# (referee j20a's own sum) the row (15,3,2) without T18's Lemma 15s: os(15) taken as O(15)
G = dict(BASE); del G[("os", 15)]
E_, II_, III_, N_ = rules((15, 3, 2), G)
print("    the row (15,3,2) without os(15) (taken as O(15) = %d): %d + %d + %d = %d (with Lemma 15s: %d); closed: %s"
      % (BASE[("O", 15)], II_, III_, N_, E_ + II_ + III_ + N_, rowval((15, 3, 2), BASE), E_ + II_ + III_ + N_ <= TOP))
assert E_ + II_ + III_ + N_ <= TOP
# the row (10,8,2) by the Rules alone, and the row (12,6,2)
for sp in [(10, 8, 2), (12, 6, 2), (15, 5)]:
    print("    the row %s by the Rules alone: %d (open); with its lemma: %d" % (str(sp).replace(" ", ""), rowfirst[sp], rowret[sp]))


# ------------------------------------------------------------------ added for the last replacements
# (referee j20b, second report) R1064's numbers for beta(2), ..., beta(9) against Z(r) + O(r) of T20's "Given"
r1064 = " ".join(open(EV + "round20/r1064/result.final.md", encoding="utf-8").read().split())
mm = re.search(r"β\(2\), …, β\(9\) as numbers of bad signings \(([\d, ]+)\)", r1064)
their = [int(x) for x in mm.group(1).split(", ")]
mine = [Zc(r) + BASE[("O", r)] for r in range(2, 10)]
print()
print("added for the last replacements: R1064's numbers of bad signings for two to nine elements %s; Z(r) + O(r) of T20's "
      "'Given' for r = 2, ..., 9: %s; equal: %s" % (their, mine, their == mine))
assert their == mine
