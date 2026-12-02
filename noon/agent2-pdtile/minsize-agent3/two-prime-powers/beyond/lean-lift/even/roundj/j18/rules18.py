# Checks (a), (e) and the footing of part 3 (role J18).
# (a) the first splits of eighteen elements, formed from the definition, against the rows of T18's table;
# (e) T18's table formed again from its Rules (R0) to (R6) with the numbers of the "Given" of Theorem A18
#     (cut out of the final text by program), row by row and column by column;
# footing: for every number of that "Given", the rows of the table that it enters and the largest value
#     of it at which every one of the 33 rows that Theorem J18 takes from the table stays at most 8984.
import re, sys, itertools
from math import comb

ROOT = "/home/agent3/lean/lift-check/even/"
T18 = ROOT + "round19/t18/result.final.md"
lines = open(T18, encoding="utf-8").read().split("\n")
flat = " ".join(" ".join(lines).split())

# ---------- the numbers of the "Given" of Theorem A18, cut from the text ----------
g0 = flat.index("**Theorem A18 (the table).** *Given:")
g1 = flat.index("For every multiset B of eighteen elements on an odd modulus the number of bad signings outside F_0(B)", g0)
given = flat[g0:g1]
def ints(s): return [int(t) for t in re.findall(r"\d+", s)]
mo = re.search(r"\(O = ([\d, ]+) for r = 2, …, 17, and O\(1\) = 0\)", given); assert mo
Ovals = ints(mo.group(1)); assert len(Ovals) == 16
O = {1: 0}; O.update({r: v for r, v in zip(range(2, 18), Ovals)})
mo = re.search(r"NP\(r\) = 0 for r = 2, 4, 6, 8 \(.*?\), ([\d, ]+) for r = 10, 12, 14, 16", given); assert mo
NP = {2: 0, 4: 0, 6: 0, 8: 0}; NP.update({r: v for r, v in zip((10, 12, 14, 16), ints(mo.group(1)))})
mo = re.search(r"NU\(r\) = ([\d, ]+) for r = 1, 3, …, 17", given); assert mo
NUodd = {r: v for r, v in zip(range(1, 18, 2), ints(mo.group(1)))}; assert len(NUodd) == 9
mo = re.search(r"os\(r\) = ([\d, ]+) for r = 3, 5, …, 15", given); assert mo
OS = {r: v for r, v in zip(range(3, 16, 2), ints(mo.group(1)))}; assert len(OS) == 7
OS[1] = 0
# the numbers of the lemmas, cut from their statements
def cut_num(pat):
    mo = re.search(pat, flat); assert mo, pat
    return int(mo.group(1))
LEM = {
 "N18 (544)": cut_num(r"For every multiset B of eighteen elements \*\*\|N′\(B\)\| ≤ (\d+)\*\*"),
 "Lemma 666 (1248)": cut_num(r"\*\*Lemma 666 \(three classes of six bad at one divisor\)\.\*\*.*?number at most \*\*(\d+)\*\*"),
 "E666 (7) (552)": cut_num(r"\*\*\|S′\| \+ \|N′\(B\)\| ≤ (\d+) for every multiset B with 3-split \(6,6,6\)\*\*"),
 "T16 P86 (224)": cut_num(r"at most (\d+) pairs \(T16's Lemma P86\)"),
 "L153 (a) (8316)": cut_num(r"\(a\) \|III\(B\) \\ F_0\| ≤ (\d+)\."),
 "P106 (976)": cut_num(r"\*\*Lemma P106 .*?number at most \*\*(\d+)\*\*"),
 "P88 (816)": cut_num(r"\*\*Lemma P88 .*?number at most \*\*(\d+)\*\*"),
}
E_M = cut_num(r"has at most (\d+) \+ 1248 \+ 552 = 8984 bad signings outside F_0")   # 7184 of Theorem M

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

def table(O, NP, NUodd, OS, LEM, lemmas=True):
    def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]
    def PP(a, b): 
        v = (O[a] - OS[a]) * (O[b] - OS[b]); assert v % 2 == 0
        return O[a] * O[b] - v // 2
    rows = {}
    parts = [(18,)] + [(a, 18 - a) for a in range(17, 8, -1)] + \
            [(a, b, 18 - a - b) for a in range(16, 5, -1) for b in range(a, 0, -1) if 0 < 18 - a - b <= b]
    for p in parts:
        E = S = III = 0
        if len(p) == 1 or p == (17, 1):
            pass                                              # (R1): II = III = empty
        elif len(p) == 2:
            a, b = p                                          # (R1): II inside N(B), not added
            if a % 2 == 0:
                III = (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b)       # (R2)
            else:
                III = PP(a, b)                                          # (R3)
        else:
            x, y, z = p
            if 1 in p:                                        # (R5)
                a, b = [t for t in p if t != 1][:2] if p.count(1) == 1 else (p[0], 1)
                if p.count(1) == 2: a, b = p[0], 1
                v = NU(a + 1) * NU(b + 1); assert v % 2 == 0
                S = v // 2; III = 0                            # 2 (NU(a+1)/2) (NU(b+1)/2)
            elif all(t % 2 == 0 for t in p):                  # (R4), (R2)
                E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                        for s in range(-min(p), min(p) + 1, 2) if s != 0)
                def tu(X, Y, Zz):
                    t = NP[X + Y] * NP[X + Zz]; assert t % 2 == 0
                    t //= 2
                    return t, min(t, NP[X + Y] * M(Zz), NP[X + Zz] * M(Y))
                tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
                S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
                III = 1
                for t in p: III *= Z(t) + O[t]
                III -= Z(x) * Z(y) * Z(z)
            else:                                             # (R6): one even class, two odd ones >= 3
                ev = [t for t in p if t % 2 == 0]; od = [t for t in p if t % 2 == 1]
                assert len(ev) == 1 and len(od) == 2
                X = ev[0]
                def half(v): 
                    return v / 2
                cands = []
                for Y, Zz in (od, od[::-1]):
                    cands.append(NU(X + Y) * min(half(NU(X + Zz)), M(Zz) + half(NP[Y + Zz]), 2 ** Zz))
                S = min(cands); assert S == int(S); S = int(S)
                III = Z(X) * PP(od[0], od[1]) + O[X] * O[od[0]] * O[od[1]]
        Np = LEM["N18 (544)"]
        note = ""
        if lemmas:
            if p == (6, 6, 6):
                III = LEM["Lemma 666 (1248)"]; rows[p] = (E, S, III, Np, E + III + LEM["E666 (7) (552)"]); continue
            if p == (8, 6, 4): III = 6 * LEM["T16 P86 (224)"]
            if p == (15, 3): III = LEM["L153 (a) (8316)"]
            if p == (10, 6, 2): III = 2 * LEM["P106 (976)"]
            if p == (8, 8, 2): III = 2 * LEM["P88 (816)"]
        rows[p] = (E, S, III, Np, E + S + III + Np)
    return rows

# ---------- (a): the first splits from the definition ----------
# A multiset of eighteen elements of Z_n: the classes modulo 3^j inside one class modulo 3^(j-1) are at most
# three, so at the first level at which it parts it has two or three classes; if no power of 3 dividing n
# parts it, the list is (18).  The lists are the ways to write 18 as a sum of one, two or three positive parts.
splits = sorted({tuple(sorted(c, reverse=True)) for k in (1, 2, 3)
                 for c in itertools.product(range(1, 19), repeat=k) if sum(c) == 18}, reverse=True)
# each is the first split of some multiset (built, and its first split found from the definition):
def first_split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in B: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True))
        j += 1
    return (len(B),)
for sp in splits:
    for n, lift in ((45, 1), (135, 3), (35, None)):      # split level 1, split level 2, a modulus prime to 3
        if lift is None:
            if sp != (18,): continue
            B = list(range(18))
        else:
            B = []
            for cls, size in enumerate(sp): B += [(lift * cls + 3 * lift * t) % n for t in range(size)]
            if sp == (18,): B = [9 * t % n for t in range(18)] if n == 45 else [27 * t % n for t in range(18)]
        assert first_split(B, n) == sp, (sp, n, first_split(B, n))
print("(a) first splits of eighteen elements formed from the definition:", len(splits))

# ---------- the rows of T18's table, cut from the final text ----------
i0 = next(i for i, l in enumerate(lines) if l.startswith("| 3-split | equal sums | II other | III | N′ | row | row + 48620 |"))
trows = {}
i = i0 + 2
while lines[i].startswith("| ("):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    p = tuple(int(t) for t in re.findall(r"\d+", cells[0]))
    def last(c): 
        c = c.replace("*", "").replace("†", "").replace("‡", "")
        return int(c.split(";")[-1])
    def first(c):
        c = c.replace("*", "").replace("†", "").replace("‡", "")
        return int(c.split(";")[0])
    trows[p] = dict(final=[last(c) for c in cells[1:]], returned=[first(c) for c in cells[1:]])
    i += 1
print("    rows of T18's table (cut from the final text):", len(trows))
assert set(trows) == set(splits), (set(trows) ^ set(splits))
print("    the two lists are the same list:", set(trows) == set(splits), "; the row of a multiset that no power of 3 dividing n parts is (18,), a row:", (18,) in trows)

# ---------- (e): the table formed again ----------
mine = table(O, NP, NUodd, OS, LEM, lemmas=True)
mine0 = table(O, NP, NUodd, OS, LEM, lemmas=False)
diff = 0
for p in splits:
    t = trows[p]["final"]; m = mine[p]
    ok = (list(m) == t[:5]) and (m[4] + 48620 == t[5])
    t0 = trows[p]["returned"]; m0 = mine0[p]
    ok0 = True
    if p in ((15, 3), (10, 6, 2), (8, 8, 2)):
        ok0 = (list(m0) == t0[:5]) and (m0[4] + 48620 == t0[5])
    if not (ok and ok0):
        diff += 1; print("    DIFFERENCE in row", p, "mine", m, "text", t, "| as returned: mine", m0, "text", t0)
print("(e) T18's table formed again from the Rules and the numbers of the 'Given' (five columns and the last, 37 rows; for (15,3), (10,6,2), (8,8,2) both numbers): rows that differ:", diff)
assert diff == 0
assert comb(18, 9) == 48620 and 57604 - 48620 == 8984
CLOSE = 8984
own = [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)]
rest = [p for p in splits if p not in own]
order = sorted(rest, key=lambda p: -mine[p][4])
print("    the 33 rows that have no statement of their own, largest first (row; row + 48620):")
print("    " + "; ".join("%s %d %d" % (str(p).replace(" ", ""), mine[p][4], mine[p][4] + 48620) for p in order[:8]), "; …")
assert all(mine[p][4] <= CLOSE for p in rest)
print("    all 33 are at most 8984; the largest is", order[0], mine[order[0]][4], "that is", mine[order[0]][4] + 48620,
      "; the next", order[1], mine[order[1]][4], "that is", mine[order[1]][4] + 48620)
print("    open in the table:", [(p, mine[p][4]) for p in splits if mine[p][4] > CLOSE])
print("    closed rows in the table:", sum(1 for p in splits if mine[p][4] <= CLOSE), "of", len(splits))

# ---------- the footing: every number of the 'Given', where it enters, and its room ----------
def with_change(kind, key, val):
    O2, NP2, NU2, OS2, L2 = dict(O), dict(NP), dict(NUodd), dict(OS), dict(LEM)
    {"O": O2, "NP": NP2, "NU": NU2, "os": OS2, "L": L2}[kind][key] = val
    return O2, NP2, NU2, OS2, L2
def rows_at(kind, key, val):
    try:
        return table(*with_change(kind, key, val))
    except AssertionError:
        return None
params = [("O", r, O[r]) for r in range(2, 18)] + [("NP", r, NP[r]) for r in (10, 12, 14, 16)] + \
         [("NU", r, NUodd[r]) for r in range(3, 18, 2)] + [("os", r, OS[r]) for r in range(3, 16, 2)] + \
         [("L", k, LEM[k]) for k in LEM]
src = {("O", r): "β(%d)" % r for r in range(2, 18)}
print()
print("FOOTING: for each number of the 'Given' of Theorem A18: the rows among the 33 that it enters (the row's number moves when the number is raised), and the largest value at which all 33 stay at most 8984, with the row that opens first")
print("| number | value | enters (of the 33 rows) | all 33 stay closed up to | opens first | needs it within |")
print("|---|---|---|---|---|---|")
foot = {}
for kind, key, val in params:
    step = 2 if kind in ("O", "NP", "NU", "os") else 1
    # rows entered: compare at a raised value (several raises, to pass clamps of min)
    entered = set()
    for f in (step, 2 * step, 10 * step, max(step, (val // 2) * 2), max(step, val * 4 // 2 * 2)):
        r2 = rows_at(kind, key, val + f)
        if r2 is None: continue
        for p in rest:
            if r2[p][4] != mine[p][4]: entered.add(p)
    # largest value keeping all 33 closed (the rows are monotone in the number; searched upward)
    v = val; opened = None; limit = None
    hi = val + 4000000
    lo_ok = val
    # bisect on multiples of step
    def closed_at(v):
        r2 = rows_at(kind, key, v)
        if r2 is None: return None
        bad = [p for p in rest if r2[p][4] > CLOSE]
        return bad
    a, b = val, hi
    cb = closed_at(b)
    if cb is not None and not cb:
        limit = None
    else:
        # find the least raised value (in steps) at which some row opens
        k_lo, k_hi = 0, (hi - val) // step
        while k_hi - k_lo > 1:
            mid = (k_lo + k_hi) // 2
            c = closed_at(val + mid * step)
            if c is None:           # parity assertion: try the neighbour
                c = closed_at(val + (mid + 1) * step)
            if c: k_hi = mid
            else: k_lo = mid
        limit = val + k_lo * step
        opened = closed_at(val + k_hi * step)
    name = ("%s(%s)" % (kind, key)) if kind != "L" else key
    if kind == "O": name += " = 2^%d·β(%d) − Z(%d)" % (key, key, key)
    foot[(kind, key)] = (val, sorted(entered, reverse=True), limit, opened)
    ent = ", ".join(str(p).replace(" ", "") for p in sorted(entered, key=lambda p: -mine[p][4])) or "none"
    print("| %s | %d | %s | %s | %s | %s |" % (name, val, ent, limit if limit is not None else ("—" if not entered else "every value tried (the min of (R4) holds the row)"),
          ", ".join(str(p).replace(" ", "") for p in opened) if opened else "none",
          ("%d" % (limit - val)) if limit is not None else "—"))
print("RESULT rules18: 37 first splits = 37 rows; the table formed again without a difference; footing table printed")
