# Second look, Remark B' (statement 24), the ties and Remark OS: my own evaluation of the 52 rows from the text of the
# Rules (statement 1), not from the author's or the first referee's programs.  The printed table is read from the revised
# text by its own lines and every column is asserted equal; then each "Given" number is raised alone in steps of two.
import re, sys
from math import comb

TEXT = "/home/agent3/lean/lift-check/even/round22/t22/result.as-at-second-look.md"
Oe = [0, 0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394, 8984, 65526, 34434]      # O(1..20)
NPl = [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178]                                                                # NP(2,4,..,20)
NUl = [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838]                                                   # NU(1,3,..,21)
osl = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}
LEM = {(19, 3): 114692, (17, 5): 100960, (15, 7): 97296, (14, 6, 2): 2 * 14616, (12, 8, 2): 2 * 13276, (10, 10, 2): 2 * 14184,
       (12, 6, 4): 6 * 3704, (10, 8, 4): 6 * 3504, (8, 8, 6): 26344, (10, 6, 6): 30496}


def rows(par, lemmas=True):
    O = lambda r: par["O"][r]
    NP = lambda r: par["NP"][r]
    os_ = lambda r: par["os"][r]
    N22 = par["N22"]
    Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
    M = lambda r: comb(r, r // 2)
    NU = lambda r: (Z(r) + NP(r)) if r % 2 == 0 else par["NU"][r]
    PP = lambda a, c: O(a) * O(c) - (O(a) - os_(a)) * (O(c) - os_(c)) // 2
    out = {}
    parts = [(22,)] + [(a, 22 - a) for a in range(21, 10, -1)] + [(a, c, 22 - a - c) for a in range(20, 7, -1) for c in range(a, 0, -1) if 0 < 22 - a - c <= c]
    for s in parts:
        E = II = III = 0
        if len(s) == 2 and s[1] >= 2:
            a, c = s
            if a % 2 == 0: III = (Z(a) + O(a)) * (Z(c) + O(c)) - Z(a) * Z(c)
            else: III = PP(a, c)
        elif len(s) == 3:
            x, y, z = s
            if z == 1:
                II = 2 * (NU(x + 1) // 2) * (NU(y + 1) // 2)
            elif all(t % 2 == 0 for t in s):
                for sm in range(-z, z + 1, 2):
                    if sm: E += comb(x, (x + sm) // 2) * comb(y, (y + sm) // 2) * comb(z, (z + sm) // 2)
                def t_(a, b, c): return NP(a + b) * NP(a + c) // 2
                def u_(a, b, c): return min(t_(a, b, c), NP(a + b) * M(c), NP(a + c) * M(b))
                tX, tY, tZ = t_(x, y, z), t_(y, x, z), t_(z, x, y)
                uX, uY, uZ = u_(x, y, z), u_(y, x, z), u_(z, x, y)
                r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
                r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
                II = min(r4, r4p)
                p1 = p2 = 1
                for t in s: p1 *= Z(t) + O(t); p2 *= Z(t)
                III = p1 - p2
            else:
                ev = [t for t in s if t % 2 == 0][0]; od = [t for t in s if t % 2 == 1]
                def one(y_, z_): return NU(ev + y_) * min(NU(ev + z_) // 2, M(z_) + NP(y_ + z_) // 2, 2 ** z_)
                II = min(one(od[0], od[1]), one(od[1], od[0]))
                III = Z(ev) * PP(od[0], od[1]) + O(ev) * O(od[0]) * O(od[1])
        rules_III = III
        if lemmas and s in LEM: III = LEM[s]
        out[s] = (E, II, III, N22, E + II + III + N22, rules_III)
    return out


def base():
    return dict(O={r + 1: v for r, v in enumerate(Oe)}, NP={2 * (i + 1): v for i, v in enumerate(NPl)},
                NU={2 * i + 1: v for i, v in enumerate(NUl)}, os=dict(osl), N22=8206)


R = rows(base())
# the printed table
printed = {}
for line in open(TEXT):
    m = re.match(r"^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| ([0-9;† ]+) \| (\d+) \| ([0-9;† ]+) \| (\d+) \| (.*) \|$", line.strip())
    if m:
        s = tuple(int(x) for x in m.group(1).split(","))
        last = lambda t: int(t.replace("†", "").split(";")[-1])
        first = lambda t: int(t.replace("†", "").split(";")[0])
        printed[s] = (int(m.group(2)), int(m.group(3)), last(m.group(4)), int(m.group(5)), last(m.group(6)), first(m.group(4)), int(m.group(7)), "open" in m.group(8))
diff = [(s, R.get(s), printed[s]) for s in printed if R.get(s) is None or R[s][:5] != printed[s][:5] or R[s][5] != printed[s][5] or printed[s][6] != R[s][4] + 705432 or printed[s][7] != (R[s][4] > 131498)]
print("rows in the printed table:", len(printed), "; rows of my evaluation:", len(R), "; rows that differ in a column (E, II other, III, N', row, III by the Rules alone, row + 705432, open/closed):", len(diff), diff[:3])
closed = sorted(((v[4], s) for s, v in R.items() if v[4] <= 131498), reverse=True)
opened = sorted(((v[4], s) for s, v in R.items() if v[4] > 131498), reverse=True)
print("closed rows:", len(closed), "; open rows:", len(opened), opened)
print("the largest closed rows:", closed[:5], "; so a multiset with a closed first split has at most", closed[0][0] + 705432, "bad signings; the record is 836930")
R0 = rows(base(), lemmas=False)
print("by the Rules alone: closed", sum(1 for v in R0.values() if v[4] <= 131498), "open", sum(1 for v in R0.values() if v[4] > 131498))
CL = [s for _, s in closed]


def first_open(par):
    r = rows(par)
    return sorted((r[s][4], s) for s in CL if r[s][4] > 131498)


def threshold(kind, key, limit=200000):
    # the largest value (in steps of two from the given one) with all 46 rows closed; the rows are monotone in each number
    v0 = base()[kind][key] if kind != "N22" else 8206
    def opens(v):
        par = base()
        if kind == "N22": par["N22"] = v
        else: par[kind][key] = v
        return first_open(par)
    hi = v0 + 2
    while not opens(hi):
        hi = v0 + 2 * (hi - v0)
        if hi - v0 > 4000000: return None, None
    lo = v0          # closed at lo, open at hi; both of the parity of v0
    while hi - lo > 2:
        mid = lo + 2 * ((hi - lo) // 4)
        if opens(mid): hi = mid
        else: lo = mid
    return lo, opens(hi)[0]



print("each number raised alone, steps of two, the lemma numbers of the column III held: the last value with all 46 rows closed, and the row that opens next:")
for kind, key in [("O", r) for r in (16, 18, 20, 14, 12, 10, 8, 6, 4, 2, 15, 13, 11, 9, 7, 5, 3, 17, 19)] + [("NP", r) for r in (20, 18, 16, 14, 12, 10)] + [("NU", r) for r in (21, 19, 17, 15, 13, 11, 9, 7)] + [("N22", None)]:
    lim = 300000 if kind != "os" else None
    t, op = threshold(kind, key, 300000)
    print("   %s(%s): given %s; all closed up to %s; then opens %s" % (kind, key, base()[kind][key] if kind != "N22" else 8206, t, op))
# os: raise to the trivial value O(r)
for r in (3, 5, 7, 9, 11, 13, 15):
    par = base(); par["os"][r] = par["O"][r]
    print("   os(%d) trivial (= O(%d) = %d): rows that open:" % (r, r, par["O"][r]), first_open(par))
par = base()
for r in (3, 5, 9, 11, 13, 15): par["os"][r] = par["O"][r]
rr = rows(par); thin = sorted((131498 - rr[s][4], s) for s in CL)[:3]
print("   os(r) = O(r) for r = 3, 5, 9, 11, 13, 15 together (os(7) = 8 kept): rows that open:", first_open(par), "; thinnest closed rows (room, row):", thin)
par["os"][7] = par["O"][7]
print("   and os(7) trivial too: rows that open:", first_open(par))
par = base(); v = 8
while True:
    v += 2; par["os"][7] = v
    if first_open(par): break
print("   os(7) raised alone in steps of two: all closed up to", v - 2, "; then opens", first_open(par))
# Remark OS
par = base(); par["os"][17] = 15344; par["os"][19] = 57346
r0 = rows(par, lemmas=False); r1 = rows(par)
print("Remark OS: with os(17) = 15344, os(19) = 57346: column III of (17,3,2):", r1[(17, 3, 2)][2], "(printed 69576); by (R3) alone (19,3):", r0[(19, 3)][2], "row", r0[(19, 3)][4], "; (17,5):", r0[(17, 5)][2], "row", r0[(17, 5)][4],
      "; rows whose number changes with the lemmas held:", [s for s in R if r1[s][4] != R[s][4]])
