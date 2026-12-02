# Referee j18a: (1) first splits of eighteen elements from the definition; (2) T18's table parsed from its
# final text; (3) the table formed again from the Rules (R0)-(R6) as they stand in T18 (my own reading);
# (4) the column "needs it within" formed again.  Integers and Fractions only.
import re, sys, random
from fractions import Fraction as Fr
from math import comb, floor

ROOT = "/home/agent3/lean/lift-check/even/"
raw = open(ROOT + "round19/t18/result.final.md", encoding="utf-8").read()
lines = raw.split("\n")
flat = " ".join(raw.split())

# ---------------- (1) first splits from the definition ----------------
def first_split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True))
        j += 1
    return (len(B),)

# all partitions of 18 into at most three parts (a class modulo 3^(j-1) holds three classes modulo 3^j)
parts = sorted({tuple(sorted((a, b, 18 - a - b), reverse=True)) for a in range(0, 19) for b in range(0, 19 - a)})
parts = sorted({tuple(x for x in p if x > 0) for p in parts}, reverse=True)
print("partitions of 18 into one, two or three parts:", len(parts),
      "(one part: %d, two: %d, three: %d)" % tuple(sum(1 for p in parts if len(p) == k) for k in (1, 2, 3)))
# by random multisets on several moduli: which first splits occur, each found by the definition
random.seed(18)
seen = {}
mods = [1, 5, 35, 3, 9, 27, 81, 15, 45, 63, 105, 135, 315, 2835]
for n in mods:
    for trial in range(20000):
        k = random.choice([1, 2, 3, 3, 3])
        if n % 3 == 0:
            lvl = random.randint(1, max(1, sum(1 for j in range(1, 6) if n % 3 ** j == 0)))
            base = random.randrange(3 ** (lvl - 1))
            res = random.sample(range(3), k)
            B = []
            cuts = sorted(random.sample(range(1, 18), k - 1)) if k > 1 else []
            sizes = [b - a for a, b in zip([0] + cuts, cuts + [18])]
            for r, s in zip(res, sizes):
                for _ in range(s):
                    x = base + 3 ** (lvl - 1) * r + 3 ** lvl * random.randrange(max(1, n // 3 ** lvl + 1))
                    B.append(x % n)
        else:
            B = [random.randrange(n) for _ in range(18)]
        fs = first_split(B, n)
        seen.setdefault(fs, set()).add(n)
# fully random too (no structure put in)
for n in [3, 9, 27, 81, 45]:
    for trial in range(20000):
        B = [random.randrange(n) for _ in range(18)]
        seen.setdefault(first_split(B, n), set()).add(n)
print("first splits met among the random multisets (by the definition):", len(seen), "; all are partitions into at most three parts:",
      all(fs in parts for fs in seen), "; every such partition met:", set(seen) == set(parts))
assert set(seen) == set(parts)
print("moduli prime to 3 give only (18,):", all(first_split([random.randrange(n) for _ in range(18)], n) == (18,) for n in (1, 5, 7, 35, 175) for _ in range(500)))
print("a multiset in ONE class modulo every power of 3 dividing n (n = 2835, all elements 7 mod 81):", first_split([7 + 81 * t for t in range(18)], 2835))
print("eighteen equal elements on Z_81:", first_split([5] * 18, 81))

# ---------------- (2) the table of T18's final text ----------------
i0 = [i for i, l in enumerate(lines) if l.startswith("| 3-split |")]
print("table heads beginning '| 3-split |' in T18's final text:", len(i0), "at lines", [i + 1 for i in i0])
head = lines[i0[0]]
print("head:", head)
trows = {}
i = i0[0] + 2
order = []
while i < len(lines) and lines[i].startswith("|"):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    p = tuple(int(t) for t in re.findall(r"\d+", cells[0]))
    def clean(c):
        return c.replace("*", "").replace("†", "").replace("‡", "").strip()
    vals = [[int(x) for x in clean(c).split(";")] for c in cells[1:]]
    marks = "".join(m for m in "†‡" if m in lines[i])
    assert p not in trows
    trows[p] = dict(vals=vals, marks=marks)
    order.append(p)
    i += 1
print("rows parsed:", len(trows), "; the same set as the partitions:", set(trows) == set(parts))
print("rows of the table that are not first splits:", sorted(set(trows) - set(parts)), "; first splits without a row:", sorted(set(parts) - set(trows)))
CL = 57604 - comb(18, 9)
print("C(18,9) =", comb(18, 9), "; 57604 - C(18,9) =", CL)
# inner sums of the table as printed: E + II + III + N' = row; row + 48620 = last (for each ;-form)
bad_sum = []
for p in order:
    v = trows[p]["vals"]
    nform = max(len(x) for x in v)
    for f in range(nform):
        g = [x[min(f, len(x) - 1)] if len(x) > 1 else x[0] for x in v]
        # two-number cells: first = as returned, second = final
        if p == (6, 6, 6):
            ok = (g[0] + g[2] + 552 == g[4])
        else:
            ok = (g[0] + g[1] + g[2] + g[3] == g[4])
        ok = ok and (g[4] + 48620 == g[5])
        if not ok: bad_sum.append((p, f, g))
print("rows whose printed columns do not add up to the printed row (or row + 48620):", bad_sum)
final = {p: [x[-1] for x in trows[p]["vals"]] for p in order}
first = {p: [x[0] for x in trows[p]["vals"]] for p in order}
closed = [p for p in order if final[p][4] <= CL]
openr = [p for p in order if final[p][4] > CL]
print("closed by the table's final numbers (row <= 8984):", len(closed), "; open:", [(p, final[p][4]) for p in openr])
own = [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)]
rest = [p for p in order if p not in own]
print("rows other than (6,6,6),(14,2,2),(10,4,4),(8,6,4):", len(rest), "; all closed in the table:", all(p in closed for p in rest))
srt = sorted(rest, key=lambda p: -final[p][4])
print("largest of the 33, by the printed table:", [(p, final[p][4], final[p][5]) for p in srt[:6]])
print("rows with two numbers (marked †):", [p for p in order if "†" in trows[p]["marks"]], "; marked ‡:", [p for p in order if "‡" in trows[p]["marks"]])
print("rows closed by the FIRST numbers (as returned):", sum(1 for p in order if first[p][4] <= CL), "; open then:", [(p, first[p][4]) for p in order if first[p][4] > CL])

# ---------------- (3) the numbers of the "Given", cut from the text ----------------
g0 = flat.index("**Theorem A18 (the table).** *Given:")
g1 = flat.index("For every multiset B of eighteen elements on an odd modulus", g0)
given = flat[g0:g1]
def ints(s): return [int(t) for t in re.findall(r"\d+", s)]
m = re.search(r"\(O = ([\d, ]+) for r = 2, …, 17, and O\(1\) = 0\)", given); Ol = ints(m.group(1)); assert len(Ol) == 16
m = re.search(r"\), ([\d, ]+) for r = 10, 12, 14, 16", given); NPl = ints(m.group(1)); assert len(NPl) == 4
m = re.search(r"NU\(r\) = ([\d, ]+) for r = 1, 3, …, 17", given); NUl = ints(m.group(1)); assert len(NUl) == 9
m = re.search(r"os\(r\) = ([\d, ]+) for r = 3, 5, …, 15", given); OSl = ints(m.group(1)); assert len(OSl) == 7
P0 = {}
for r, v in zip(range(2, 18), Ol): P0[("O", r)] = v
P0[("O", 1)] = 0
for r in (2, 4, 6, 8): P0[("NP", r)] = 0
for r, v in zip((10, 12, 14, 16), NPl): P0[("NP", r)] = v
for r, v in zip(range(1, 18, 2), NUl): P0[("NU", r)] = v
for r, v in zip(range(3, 16, 2), OSl): P0[("os", r)] = v
P0[("os", 1)] = 0
P0[("N18", 0)] = 544; P0[("L153a", 0)] = 8316; P0[("P106", 0)] = 976; P0[("P88", 0)] = 816
P0[("L666", 0)] = 1248; P0[("E666-7", 0)] = 552; P0[("P86", 0)] = 224
for s in ["|N′(B)| ≤ 544**", "(a) |III(B) \\ F_0| ≤ 8316.", "number at most **976**", "number at most **816**", "number at most **1248**"]:
    assert s in flat, s
print("O:", Ol); print("NP(10,12,14,16):", NPl); print("NU odd:", NUl); print("os odd:", OSl)

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def Mx(r): return comb(r, r // 2)

def table(P, lemmas=True):
    O = lambda r: Fr(P[("O", r)])
    NP = lambda r: Fr(P[("NP", r)])
    def NU(r): return Fr(P[("NU", r)]) if r % 2 else Z(r) + NP(r)
    os_ = lambda r: Fr(P[("os", r)])
    def PP(a, b): return O(a) * O(b) - (O(a) - os_(a)) * (O(b) - os_(b)) / 2
    out = {}
    for p in parts:
        E = II = III = Fr(0)
        if p == (18,) or p == (17, 1):
            pass
        elif len(p) == 2:
            a, b = p
            if a % 2 == 0 and b % 2 == 0:
                III = (Z(a) + O(a)) * (Z(b) + O(b)) - Z(a) * Z(b)
            else:
                assert a % 2 == 1 and b % 2 == 1
                III = PP(a, b)
        elif p[2] == 1:
            a, b = p[0], p[1]
            II = 2 * (NU(a + 1) / 2) * (NU(b + 1) / 2)
        elif all(t % 2 == 0 for t in p):
            x, y, z = p
            E = Fr(sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                       for s in range(-18, 19) if s != 0 and (x + s) % 2 == 0 and abs(s) <= min(p)))
            def tu(X, Y, Zz):
                t = NP(X + Y) * NP(X + Zz) / 2
                return t, min(t, NP(X + Y) * Mx(Zz), NP(X + Zz) * Mx(Y))
            (tX, uX), (tY, uY), (tZ, uZ) = tu(x, y, z), tu(y, x, z), tu(z, x, y)
            II = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
            III = (Z(x) + O(x)) * (Z(y) + O(y)) * (Z(z) + O(z)) - Z(x) * Z(y) * Z(z)
        else:
            ev = [t for t in p if t % 2 == 0]; od = [t for t in p if t % 2 == 1]
            assert len(ev) == 1 and len(od) == 2 and min(od) >= 3
            x = ev[0]
            c = []
            for y, z in ((od[0], od[1]), (od[1], od[0])):
                c.append(NU(x + y) * min(NU(x + z) / 2, Mx(z) + NP(y + z) / 2, Fr(2 ** z)))
            II = min(c)
            III = Z(x) * PP(od[0], od[1]) + O(x) * O(od[0]) * O(od[1])
        N = Fr(P[("N18", 0)])
        if lemmas:
            if p == (6, 6, 6):
                III = Fr(P[("L666", 0)]); out[p] = (E, II, III, N, E + III + P[("E666-7", 0)]); continue
            if p == (8, 6, 4): III = Fr(6 * P[("P86", 0)])
            if p == (15, 3): III = Fr(P[("L153a", 0)])
            if p == (10, 6, 2): III = Fr(2 * P[("P106", 0)])
            if p == (8, 8, 2): III = Fr(2 * P[("P88", 0)])
        out[p] = (E, II, III, N, E + II + III + N)
    return out

mine = table(P0, True); mine0 = table(P0, False)
nd = 0
for p in order:
    a = [int(x) for x in mine[p]]; assert all(x.denominator == 1 for x in mine[p])
    b = final[p]
    okf = (a == b[:5]) and a[4] + 48620 == b[5]
    a0 = [int(x) for x in mine0[p]]
    ok0 = True
    if "†" in trows[p]["marks"]:
        ok0 = (a0 == first[p][:5]) and a0[4] + 48620 == first[p][5]
    if not (okf and ok0):
        nd += 1; print("DIFFERENT row", p, "mine", a, "text", b, "| Rules alone: mine", a0, "text", first[p])
print("table formed again from the Rules and the 'Given': rows that differ from T18's printed rows (all six columns; both numbers in the † rows):", nd)
# what the Rules alone give in the rows where the table does not print them
for p in [(6, 6, 6), (8, 6, 4)]:
    print("  Rules alone in", p, ":", [int(x) for x in mine0[p]], "; printed:", final[p])

# ---------------- (4) "needs it within" ----------------
def allclosed(P):
    t = table(P, True)
    return [p for p in rest if floor(t[p][4]) > CL]
def entered(key):
    # rows of the 33 whose number moves when the number is raised (several raises)
    ent = set()
    for f in (2, 4, 20, 200, 2000, 20000):
        P = dict(P0); P[key] = P0[key] + f
        t = table(P, True)
        for p in rest:
            if t[p][4] != mine[p][4]: ent.add(p)
    return ent
print()
print("NEEDS: for each number, value | rows of the 33 it enters | largest value with all 33 closed (step 2 for O, NP, NU, os; step 1 for the lemmas' numbers) | opens first | within")
res = {}
keys = [("O", r) for r in range(2, 18)] + [("NP", r) for r in (10, 12, 14, 16)] + [("NU", r) for r in range(3, 18, 2)] + \
       [("os", r) for r in range(3, 16, 2)] + [("N18", 0), ("L666", 0), ("E666-7", 0), ("P86", 0), ("L153a", 0), ("P106", 0), ("P88", 0)]
for key in keys:
    step = 2 if key[0] in ("O", "NP", "NU", "os") else 1
    ent = entered(key)
    v = P0[key]; lim = None; opened = None
    # walk upward by steps (exponential then bisect), rows are monotone in each number
    P = dict(P0); P[key] = v + 10 ** 7
    if not allclosed(P):
        lim = None
    else:
        lo, hi = 0, 1
        while True:
            P[key] = v + hi * step
            if allclosed(P): break
            lo = hi; hi *= 2
        while hi - lo > 1:
            mid = (lo + hi) // 2
            P[key] = v + mid * step
            if allclosed(P): hi = mid
            else: lo = mid
        lim = v + lo * step
        P[key] = v + hi * step; opened = allclosed(P)
    res[key] = (v, ent, lim, opened)
    print("%s(%s) | %d | %s | %s | %s | %s" % (key[0], key[1], v, ",".join(str(p).replace(" ", "") for p in sorted(ent, reverse=True)) or "none",
          lim if lim is not None else "never opens", ",".join(str(p).replace(" ", "") for p in (opened or [])) or "none", (lim - v) if lim is not None else "-"))

# ---------------- hold against the author's table of part 3 ----------------
J = open(ROOT + "roundj/j18/result.as-returned.md", encoding="utf-8").read().split("\n")
k0 = next(i for i, l in enumerate(J) if l.startswith("| number | value | enters (of the 33 rows) |"))
i = k0 + 2; nd = 0; nrow = 0
name2key = {}
for r in range(2, 18): name2key["O(%d)" % r] = ("O", r)
for r in (10, 12, 14, 16): name2key["NP(%d)" % r] = ("NP", r)
for r in range(3, 18, 2): name2key["NU(%d)" % r] = ("NU", r)
for r in range(3, 16, 2): name2key["os(%d)" % r] = ("os", r)
name2key.update({"N18 (544)": ("N18", 0), "Lemma 666 (1248)": ("L666", 0), "E666 (7) (552)": ("E666-7", 0), "T16 P86 (224)": ("P86", 0),
                 "L153 (a) (8316)": ("L153a", 0), "P106 (976)": ("P106", 0), "P88 (816)": ("P88", 0)})
while J[i].startswith("|"):
    c = [x.strip() for x in J[i].strip().strip("|").split("|")]
    nm = c[0].split(" = ")[0]
    key = name2key[nm]; nrow += 1
    v, ent, lim, opened = res[key]
    a_ent = set(tuple(int(t) for t in re.findall(r"\d+", s)) for s in re.findall(r"\(([\d,]+)\)", c[2]))
    a_lim = int(c[3]) if re.fullmatch(r"\d+", c[3]) else None
    a_open = set(tuple(int(t) for t in re.findall(r"\d+", s)) for s in re.findall(r"\(([\d,]+)\)", c[4]))
    a_within = int(c[5]) if re.fullmatch(r"\d+", c[5]) else None
    d = []
    if int(c[1]) != v: d.append("value %s / %d" % (c[1], v))
    if a_ent != ent: d.append("enters: text only %s; mine only %s" % (sorted(a_ent - ent), sorted(ent - a_ent)))
    if a_lim != lim: d.append("limit %s / %s" % (a_lim, lim))
    if a_open != set(opened or []): d.append("opens first: text only %s; mine only %s" % (sorted(a_open - set(opened or [])), sorted(set(opened or []) - a_open)))
    if a_within != ((lim - v) if lim is not None else None): d.append("within %s / %s" % (a_within, (lim - v) if lim is not None else None))
    if d:
        nd += 1; print("DIFFERENCE from the author's table of part 3, line", nm, ":", "; ".join(d))
    i += 1
print("author's table of part 3: lines", nrow, "; lines that differ from mine:", nd)
print("RESULT ref_table done")
