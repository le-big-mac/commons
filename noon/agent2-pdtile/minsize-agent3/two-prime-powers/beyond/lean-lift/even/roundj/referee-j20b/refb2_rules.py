# Referee b, second look: T20's Rules (R0) to (R6), written by me from their statement in T20's final text, with the
# numbers parsed from the "Given" of Theorem A20.  Which rows' formulas look up a bound for eighteen elements
# (O(18), NP(18), NU(18)) or NU(15), and in which rows such a number binds (the row's number moves when it is raised).
import re, math, itertools
EV = "/home/agent3/lean/lift-check/even/"
T = open(EV + "round20/t20/result.final.md", encoding="utf-8").read()
F = " ".join(T.split())
def nums(pat):
    m = re.search(pat, F)
    assert m, pat
    return [int(x) for x in m.group(1).split(", ")]
Ol = nums(r"the numbers O\(r\) = ([0-9, ]+) for r = 1, …, 18")
NPl = nums(r"NP\(r\) = ([0-9, ]+) for r = 2, 4, …, 18")
NUl = nums(r"NU\(r\) = ([0-9, ]+) for r = 1, 3, …, 19")
osl = nums(r"os\(r\) = ([0-9, ]+) for r = 3, 5, …, 15")
assert len(Ol) == 18 and len(NPl) == 9 and len(NUl) == 10 and len(osl) == 7
BASE = {"O": {r: Ol[r - 1] for r in range(1, 19)}, "NP": {2 * k: NPl[k - 1] for k in range(1, 10)},
        "NUodd": {2 * k + 1: NUl[k] for k in range(0, 10)}, "os": {2 * k + 1: osl[k - 1] for k in range(1, 8)}}
print("parsed from the 'Given' of Theorem A20: O(18) = %d, NP(18) = %d, NP(16) = %d, NU(15) = %d, NU(19) = %d, os(15) = %d, O(14) = %d" %
      (BASE["O"][18], BASE["NP"][18], BASE["NP"][16], BASE["NUodd"][15], BASE["NUodd"][19], BASE["os"][15], BASE["O"][14]))
def Z(r): return math.comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return math.comb(r, r // 2)

class Num:
    def __init__(self, over=None, drop_os=()):
        self.over = over or {}
        self.drop_os = set(drop_os)
        self.log = set()
    def O(self, r):
        self.log.add(("O", r)); return self.over.get(("O", r), BASE["O"][r])
    def NP(self, r):
        self.log.add(("NP", r)); return self.over.get(("NP", r), BASE["NP"][r])
    def NU(self, r):
        if r % 2 == 0:
            return Z(r) + self.NP(r)
        self.log.add(("NU", r)); return self.over.get(("NU", r), BASE["NUodd"][r])
    def os(self, r):
        if r in BASE["os"] and r not in self.drop_os:
            self.log.add(("os", r)); return BASE["os"][r]
        return self.O(r)            # no bound for the signings with a sum other than +-3: os = O

def PP(n, a, b):
    return n.O(a) * n.O(b) - (n.O(a) - n.os(a)) * (n.O(b) - n.os(b)) // 2

def row(split, n):
    """columns (equal sums, II other, III, N') by the Rules alone"""
    s = sorted(split, reverse=True)
    Np = 2178
    if len(s) == 1 or s == [19, 1]:
        return (0, 0, 0, Np)                                        # (R1)
    if len(s) == 2:
        a, b = s
        if a % 2 == 0:                                              # (R2)
            III = (Z(a) + n.O(a)) * (Z(b) + n.O(b)) - Z(a) * Z(b)
        else:                                                       # (R3)
            III = PP(n, a, b)
        return (0, 0, III, Np)                                      # II lies in N(B): not added
    odd = [x for x in s if x % 2 == 1]
    ev = [x for x in s if x % 2 == 0]
    if len(odd) == 0:                                               # (R4), (R2)
        x, y, z = s
        E = sum(math.comb(x, (x + t) // 2) * math.comb(y, (y + t) // 2) * math.comb(z, (z + t) // 2)
                for t in range(-20, 21, 2) if t != 0 and abs(t) <= min(x, y, z))
        def tu(x, y, z):
            t = n.NP(x + y) * n.NP(x + z) / 2
            u = min(t, n.NP(x + y) * M(z), n.NP(x + z) * M(y))
            return t, u
        tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
        Sp = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        III = math.prod(Z(r) + n.O(r) for r in s) - math.prod(Z(r) for r in s)
        return (E, Sp, III, Np)
    assert len(odd) == 2 and len(ev) == 1
    if 1 in odd:                                                    # (R5): 3-split (a, b, 1)
        rest = list(s); rest.remove(1)
        a, b = rest
        II = 2 * (n.NU(a + 1) / 2) * (n.NU(b + 1) / 2)
        return (0, II, 0, Np)
    x = ev[0]                                                       # (R6)
    best = None
    for y, z in ((odd[0], odd[1]), (odd[1], odd[0])):
        v = n.NU(x + y) * min(n.NU(x + z) / 2, M(z) + n.NP(y + z) / 2, 2 ** z)
        best = v if best is None else min(best, v)
    III = Z(x) * PP(n, odd[0], odd[1]) + n.O(x) * n.O(odd[0]) * n.O(odd[1])
    return (0, best, III, Np)

# the table of Theorem A20
rows = re.findall(r"^\| \(([\d,]+)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", T, flags=re.M)
assert len(rows) == 44, len(rows)
def first(cell): return int(re.match(r"\s*(\d+)", cell).group(1))
def as_returned(cell):
    parts = [p.strip() for p in cell.split(";")]
    keep = [p for p in parts if "§" not in p]
    return int(re.match(r"(\d+)", keep[-1]).group(1))
table = {}
for r in rows:
    sp = tuple(int(x) for x in r[0].split(","))
    table[sp] = {"rules": tuple(first(c) for c in r[1:5]), "row_rules": first(r[5]), "row_ret": as_returned(r[5]), "III_ret": as_returned(r[3]), "S_ret": as_returned(r[2])}
# the 44 first splits from the definition of a partition of 20 into one, two or three parts
parts44 = sorted({tuple(sorted(p, reverse=True)) for k in (1, 2, 3) for p in itertools.product(range(1, 21), repeat=k) if sum(p) == 20})
assert len(parts44) == 44 and set(parts44) == set(table)
n0 = Num()
diff = 0
vals = {}
logs = {}
for sp in parts44:
    n = Num()
    c = row(sp, n)
    vals[sp] = c; logs[sp] = set(n.log)
    if tuple(int(v) for v in c) != table[sp]["rules"] or sum(c) != table[sp]["row_rules"]:
        diff += 1
        print("DIFFERS", sp, c, table[sp])
print("rows in which my Rules give other columns than the table's first numbers (the Rules alone): %d of 44" % diff)
assert diff == 0
closed_rules = [sp for sp in parts44 if table[sp]["row_rules"] <= 34434]
closed_ret = [sp for sp in parts44 if table[sp]["row_ret"] <= 34434]
print("closed by the Rules alone: %d; closed as returned: %d; open as returned: %s" % (len(closed_rules), len(closed_ret), [sp for sp in parts44 if sp not in closed_ret]))
assert len(closed_ret) == 39

def ret_number(sp, n):
    """the row's number as returned: my Rules' columns, with the lemma's column III where the table has one (dagger)"""
    c = list(row(sp, n))
    if table[sp]["III_ret"] != table[sp]["rules"][2]:
        c[2] = table[sp]["III_ret"]
    return sum(c)
for sp in parts44:
    assert ret_number(sp, Num()) == table[sp]["row_ret"], sp

BIG = 10 ** 15
def test(label, key, raise_to=BIG):
    look = [sp for sp in parts44 if key in logs[sp] or (key[0] == "NU" and key[1] % 2 == 0 and ("NP", key[1]) in logs[sp])]
    moved = [sp for sp in parts44 if ret_number(sp, Num(over={key: raise_to})) != table[sp]["row_ret"]]
    print("%s: looked up in the formulas of %d rows: %s" % (label, len(look), look))
    print("     of them closed as returned: %d: %s" % (len([s for s in look if s in closed_ret]), [s for s in look if s in closed_ret]))
    print("     rows whose number as returned moves when it is raised without bound: %s; closed rows among them: %s" % (moved, [s for s in moved if s in closed_ret]))
    return look, moved
lookNP, movedNP = test("NP(18) (T18's Lemma N18, 544)", ("NP", 18))
assert sorted(s for s in lookNP if s in closed_ret) == sorted([(14, 4, 2), (12, 6, 2), (10, 8, 2), (15, 3, 2), (13, 5, 2), (11, 7, 2), (9, 9, 2), (17, 2, 1)])
assert [s for s in movedNP if s in closed_ret] == []
lookO, movedO = test("O(18) (the joined value, 8984)", ("O", 18))
assert lookO == [(18, 2)] and movedO == [(18, 2)]
# the largest O(18) with (18,2) closed
k = max(v for v in range(8984, 40000) if ret_number((18, 2), Num(over={("O", 18): v})) <= 34434)
print("     (18,2) closed while O(18) <= %d; with 9278: %d" % (k, ret_number((18, 2), Num(over={("O", 18): 9278})))); assert k == 16128
lookNU, movedNU = test("NU(15) (T15's Proposition B', 1202)", ("NU", 15))
lookNU2, movedNU2 = test("NU(15) raised to 1204 (T15's Lemma B15, by T20's third referee's report)", ("NU", 15), 1204)
assert sorted(movedNU) == sorted([(14, 5, 1), (13, 5, 2), (12, 5, 3), (10, 5, 5)])
kk = max(v for v in range(1202, 5000) if all(ret_number(sp, Num(over={("NU", 15): v})) <= 34434 for sp in closed_ret))
print("     the 39 closed rows stay closed while NU(15) <= %d" % kk)
lookos = [sp for sp in parts44 if ("os", 15) in logs[sp]]
print("os(15) (T18's Lemma 15s): looked up in %s; (15,3,2) without it: %s = %d" % (lookos, row((15, 3, 2), Num(drop_os=[15])), sum(row((15, 3, 2), Num(drop_os=[15])))))
assert sum(row((15, 3, 2), Num(drop_os=[15]))) == 25242 == 4448 + 2 * 9308 + 2178
print("     (15,5) by the Rules alone looks up os(15) too: %s; as returned its column III is Lemma L155's %d" % (("os", 15) in logs[(15, 5)], table[(15, 5)]["III_ret"]))
# NU(19) and the row (18,1,1)
kb = max(v for v in range(16668, 40000, 2) if ret_number((18, 1, 1), Num(over={("NU", 19): v})) <= 34434)
print("NU(19) (T19's Lemma B19, 16668): looked up in %s; (18,1,1) closed while it is at most %d" % ([sp for sp in parts44 if ("NU", 19) in logs[sp]], kb))
# referee j20a's own sums
assert 34434 - 26640 - 4968 - 518 == 2308 and 2308 - 2178 == 130
assert 26656 + 4896 + 976 + 2076 == 34604 and 26640 + 4944 + 672 + 2076 == 34332
assert 26334 + 5256 + 2676 == 34266 and 34266 + 184756 == 219022 and 27232 + 4544 + 452 + 2178 == 34406
print("sums: 34434 - 26640 - 4968 - 518 = 2308, room 130; 4448 + 2*9308 + 2178 = 25242; 26656 + 4896 + 976 + 2076 = 34604; 26640 + 4944 + 672 + 2076 = 34332; 26334 + 5256 + 2676 = 34266 (219022 in all); 27232 + 4544 + 452 + 2178 = 34406: ASSERTED")
