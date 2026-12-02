# Checks (a) and (e) for the table text T22, and the footing one level down (part 3):
#  - the first splits of twenty-two elements, formed from the definition, against the rows of T22's table (parsed);
#  - T22's Rules (R1) to (R6) with (R4') evaluated again with the numbers of the "Given" of Theorem A22 (parsed),
#    every column of every row compared;
#  - where b(18) and b(20) enter, and what the rows read with T18's 9278 and T20's 35538 in their places.
import re, sys, random
from math import comb
import cnt22

EVEN = "/home/agent3/lean/lift-check/even/"
T22 = EVEN + "round22/t22/result.final.md"
lines = open(T22, encoding="utf-8").read().split("\n")
text = "\n".join(lines)

# ---------- parse the table of Theorem A22
start = next(i for i, l in enumerate(lines) if l.startswith("**12. Theorem A22 (the table).**"))
rows = {}
order = []
for l in lines[start:]:
    if l.startswith("| ("):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        split = tuple(int(x) for x in c[0].strip("()").split(","))
        def nums(s):
            return [int(x) for x in re.findall(r"\d+", s.replace("†", ""))]
        rows[split] = dict(E=nums(c[1]), II=nums(c[2]), III=nums(c[3]), NP=nums(c[4]), row=nums(c[5]), tot=nums(c[6]), last=c[7])
        order.append(split)
    elif rows and l.startswith("So **every multiset"):
        break
print("T22's table: %d rows parsed" % len(rows))
assert len(rows) == 52 and len(set(order)) == 52

# ---------- (a) the first splits from the definition
# A multiset that lies in one class modulo 3^(j-1) meets at most three classes modulo 3^j: so the first split is
# (22) (no power of 3 dividing n parts it; so on every modulus prime to 3) or a list of two or three sizes adding to 22.
parts = {(22,)}
for a in range(22, 0, -1):
    for b in range(a, 0, -1):
        if a + b == 22:
            parts.add((a, b))
        for c in range(b, 0, -1):
            if a + b + c == 22:
                parts.add((a, b, c))
print("(a) lists of one, two or three sizes adding to 22: %d; equal to the set of rows of the table: %s" % (len(parts), parts == set(rows)))
assert parts == set(rows)
# every such list occurs, and nothing else occurs: built and random multisets, the first split by cnt22.first_split
random.seed(22)
seen = set()
for p in sorted(parts):
    for n, lev in [(3, 1), (27, 3), (2835, 2), (93555, 5)]:
        if p == (22,):
            B = [7 * 3 ** 5 % n] * 22 if n % 3 ** 5 == 0 else [5] * 22
            if n == 3:
                B = [1] * 22
        else:
            step = 3 ** (lev - 1)
            if n % (3 * step):
                continue
            B = []
            for t, size in enumerate(p):
                B += [(1 + t * step + 3 * step * random.randrange(n // (3 * step))) % n for _ in range(size)]
        fs, j = cnt22.first_split(B, n)
        assert fs == p, (p, n, fs)
        seen.add(fs)
assert seen == parts
cnt = 0
for n in [1, 5, 35, 385, 3, 9, 15, 45, 81, 105, 243, 315, 1215, 8505, 93555]:
    for _ in range(4000):
        k = random.choice([1, 2, 3, 5, 9, 22])
        vals = [random.randrange(n) for _ in range(k)]
        B = [random.choice(vals) for _ in range(22)]
        fs, j = cnt22.first_split(B, n)
        assert fs in rows, (n, B, fs)
        if n % 3:
            assert fs == (22,)
        cnt += 1
print("    each of the 52 lists built as a first split (levels 1, 2, 3, 5 of 3); %d random multisets of twenty-two elements on 15 moduli:"
      " every first split is a row; on a modulus prime to 3 it is (22)" % cnt)

# ---------- parse the numbers of the "Given" of Theorem A22
head = lines[start]
def cut_list(after, upto):
    k = head.index(after) + len(after)
    e = head.index(upto, k)
    return [int(x) for x in re.findall(r"\d+", head[k:e])]
Ol = cut_list("the numbers O(r) = ", " for r = 1, …, 20")
NPl = cut_list("NP(r) = ", " for r = 2, 4, …, 20")
NUl = cut_list("NU(r) = ", " for r = 1, 3, …, 21")
assert len(Ol) == 20 and len(NPl) == 10 and len(NUl) == 11
O = {r: Ol[r - 1] for r in range(1, 21)}
NP = {r: NPl[r // 2 - 1] for r in range(2, 21, 2)}
NUodd = {r: NUl[(r - 1) // 2] for r in range(1, 22, 2)}
# os(r) from the "Given" above
k = text.index("The numbers os(r) = ")
osl = [int(x) for x in re.findall(r"\d+", text[k + 20:text.index(" for r = 3, 5, …, 15", k)])]
os_ = {r: osl[(r - 3) // 2] for r in range(3, 16, 2)}
mm = re.search(r"the trivial os\(17\) = (\d+), os\(19\) = (\d+)", text)
os_[17], os_[19] = int(mm.group(1)), int(mm.group(2))
os_[1] = 0
# b(r) of the setting
k = text.index("(b = 0, 2, 2, 6")
bl = [int(x) for x in re.findall(r"\d+", text[k + 5:text.index(" for r = 1, …, 20", k)])]
assert len(bl) == 20
b = {r: bl[r - 1] for r in range(1, 21)}
for r in range(1, 21):
    assert O[r] == (b[r] - comb(r, r // 2) if r % 2 == 0 else b[r]), r
print("(e) O(r) = b(r) - C(r, r/2) for even r and b(r) for odd r, r = 1..20: holds for the two lists of the text; b(18) = %d, b(20) = %d, O(18) = %d, O(20) = %d"
      % (b[18], b[20], O[18], O[20]))
N22 = 8206


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def table(O, NP, NUodd, os_):
    def NU(r):
        return NUodd[r] if r % 2 else Z(r) + NP[r]

    def PP(a, c):
        x = (O[a] - os_[a]) * (O[c] - os_[c])
        assert x % 2 == 0
        return O[a] * O[c] - x // 2

    out = {}
    for sp in rows:
        E = II = III = 0
        if len(sp) == 1 or sp == (21, 1):
            pass
        elif len(sp) == 2:
            a, c = sp
            if a % 2 == 0:
                III = (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c)
            else:
                III = PP(a, c)
        else:
            odd = [x for x in sp if x % 2]
            if not odd:
                x, y, z = sp
                E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                        for s in range(-22, 23, 2) if s != 0 and abs(s) <= z)
                def t(a, p, q):
                    v = NP[a + p] * NP[a + q]
                    assert v % 2 == 0
                    return v // 2
                def u(a, p, q):
                    return min(t(a, p, q), NP[a + p] * M(q), NP[a + q] * M(p))
                tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
                uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
                r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
                r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
                II = min(r4, r4p)
                III = (Z(x) + O[x]) * (Z(y) + O[y]) * (Z(z) + O[z]) - Z(x) * Z(y) * Z(z)
                out[sp] = (E, II, III, r4)
                continue
            elif 1 in sp:
                a, c = [x for x in sp if x != 1] if sp.count(1) == 1 else (sp[0], 1)
                v = NU(a + 1) * NU(c + 1)
                assert v % 2 == 0
                II = v // 2
            else:
                x = [v for v in sp if v % 2 == 0][0]
                y, z = odd
                def ii(y, z):
                    cands = [2 ** z]
                    if NU(x + z) % 2 == 0:
                        cands.append(NU(x + z) // 2)
                    if NP[y + z] % 2 == 0:
                        cands.append(M(z) + NP[y + z] // 2)
                    return NU(x + y) * min(cands)
                II = min(ii(y, z), ii(z, y))
                III = Z(x) * PP(y, z) + O[x] * O[y] * O[z]
        out[sp] = (E, II, III, None)
    return out


mine = table(O, NP, NUodd, os_)
bad = 0
closed = []
openr = []
for sp in order:
    r = rows[sp]
    E, II, III, r4 = mine[sp]
    ok = (r["E"] == [E] and r["II"] == [II] and r["III"][0] == III and r["NP"] == [N22])
    for a, tt in zip(r["row"], r["III"]):
        ok = ok and (a == E + II + tt + N22)
    ok = ok and r["tot"] == [r["row"][-1] + 705432]
    is_closed = r["row"][-1] <= 131498
    ok = ok and (("closed" in r["last"]) == is_closed) and (("open" in r["last"]) == (not is_closed))
    sp_or_above = [int(x) for x in re.findall(r"\((\d+) (?:to spare|above)\)", r["last"])]
    ok = ok and sp_or_above == [abs(131498 - r["row"][-1])]
    if not ok:
        bad += 1
        print("   DIFFERENCE in row", sp, r, (E, II, III))
    (closed if is_closed else openr).append((r["row"][-1], sp))
print("    my program for the Rules, with the numbers of the 'Given' of Theorem A22: columns E, 'II other', III (first number), N', the row sums,"
      " row + 705432, closed/open and the margin compared in all 52 rows: %d differences" % bad)
assert bad == 0
print("    closed rows: %d; open rows: %d: %s" % (len(closed), len(openr), sorted(openr, reverse=True)))
assert len(closed) == 46 and len(openr) == 6
print("    the five largest closed rows:", sorted(closed, reverse=True)[:5])
assert max(closed) == (131166, (16, 4, 2))
dag = [(sp, rows[sp]["III"], rows[sp]["row"], rows[sp]["last"]) for sp in order if len(rows[sp]["row"]) == 2]
print("    rows with a second number (a lemma in the place of a Rule), %d:" % len(dag))
for d in dag:
    print("      ", d)
byrules = sum(1 for sp in order if rows[sp]["row"][0] <= 131498)
print("    closed by the Rules alone (first numbers): %d; open by the Rules alone: %d" % (byrules, 52 - byrules))
assert byrules == 40
print("    705432 + 131166 =", 705432 + 131166, "; 705432 + 131498 =", 705432 + 131498, "; C(22,11) =", comb(22, 11))
assert comb(22, 11) == 705432 and 705432 + 131498 == 836930 and 705432 + 131166 == 836598

# ---------- the footing one level down: where the numbers for FEWER elements enter (Rule columns only)
def changed(Od=None, NPd=None, NUd=None, osd=None):
    t2 = table(Od or O, NPd or NP, NUd or NUodd, osd or os_)
    return [sp for sp in order if t2[sp][:3] != mine[sp][:3]], t2

print("(footing) which rows' Rule columns change when ONE number of the 'Given' is raised by 2 (lemma numbers held):")
for r in range(1, 21):
    O2 = dict(O); O2[r] += 2
    ch, _ = changed(Od=O2)
    print("    O(%d) = %d: %s" % (r, O[r], ch))
for r in range(2, 21, 2):
    N2 = dict(NP); N2[r] += 2
    ch, _ = changed(NPd=N2)
    print("    NP(%d) = %d: %s" % (r, NP[r], ch))
for r in range(1, 22, 2):
    N2 = dict(NUodd); N2[r] += 2
    ch, _ = changed(NUd=N2)
    print("    NU(%d) = %d: %s" % (r, NUodd[r], ch))

# b(18) and b(20) replaced by the numbers of single texts that T22's Remark B names
mB = re.search(r"\*\*14\. Remark B .*?\*Given: (.*?)\*", text)
print("    'Given' of T22's Remark B:", mB.group(1))
g18, g20 = 9278, 35538
assert "(9278)" in mB.group(1) and "(35538)" in mB.group(1)
O3 = dict(O); O3[18] = g18; O3[20] = g20
ch, t3 = changed(Od=O3)
print("    with O(18) = %d and O(20) = %d in the places of %d and %d the rows that change:" % (g18, g20, O[18], O[20]))
for sp in ch:
    E, II, III, _ = t3[sp]
    old = rows[sp]["row"][-1]
    new = E + II + III + N22 if len(rows[sp]["row"]) == 1 else None
    print("       %s: %s -> %s (%s)" % (sp, old, new, "closed" if new is not None and new <= 131498 else "open"))
assert ch == [(20, 2), (18, 4), (18, 2, 2)]
assert t3[(20, 2)][2] + N22 == 79282 and t3[(18, 4)][2] + N22 == 63874 and sum(t3[(18, 2, 2)][:3]) + N22 == 137190
# thresholds
print("    (18,4) = 6*O(18) + 8206 is closed while O(18) <= %d, that is b(18) <= %d; (20,2) = 2*O(20) + 8206 while O(20) <= %d, that is b(20) <= %d"
      % ((131498 - N22) // 6, (131498 - N22) // 6 + comb(18, 9), (131498 - N22) // 2, (131498 - N22) // 2 + comb(20, 10)))
assert 6 * O[18] + N22 == rows[(18, 4)]["row"][0] and 2 * O[20] + N22 == rows[(20, 2)]["row"][0]

# ---------- which "Given" lines of T22's numbered statements name b(18), b(20) or ranges that reach them
print("(footing) the 'Given' lines of T22's numbered statements searched for the stems β(18), b(18), O(18), 8984, 57604, β(20), b(20), O(20), 34434, 219190,")
print("          and for ranges 'b(x), …, b(y)' / 'β(x), …, β(y)' with their upper ends:")
stems = ["β(18)", "b(18)", "O(18)", "8984", "57604", "β(20)", "b(20)", "O(20)", "34434", "219190"]
for l in lines:
    m0 = re.match(r"\*\*(\d+′?)\. ([^*]*?)\*\*", l)
    if not m0:
        continue
    g = re.search(r"\*Given: (.*?)\*(?!\*)", l)
    gl = g.group(1) if g else ""
    hits = [s for s in stems if s in gl]
    rng = re.findall(r"[bβ]\(\d+\), …, [bβ]\(\d+\)", gl)
    print("    %s. %s: stems %s; ranges %s" % (m0.group(1), m0.group(2)[:38], hits, rng))
print("rules22.py: done, every assertion held")

# ---------- the room of each number of the "Given" (each raised alone, in steps of two, the lemma numbers of column III held)
def rows_closed(Od, NPd, NUd, osd, n22):
    t2 = table(Od, NPd, NUd, osd)
    res = {}
    for sp in order:
        E, II, III, _ = t2[sp]
        if len(rows[sp]["row"]) == 2:
            III = rows[sp]["III"][1]
        res[sp] = E + II + III + n22
    return res

base = rows_closed(O, NP, NUodd, os_, N22)
closed_set = [sp for sp in order if base[sp] <= 131498]
assert len(closed_set) == 46 and all(base[sp] == rows[sp]["row"][-1] for sp in order)

def room(kind, r, limit=140000):
    """the largest value of the number at which every one of the 46 closed rows is still closed, and the row that opens next"""
    lo, hi = 0, limit
    def opens(delta):
        Od, NPd, NUd, osd, n22 = dict(O), dict(NP), dict(NUodd), dict(os_), N22
        if kind == "O": Od[r] += delta
        elif kind == "NP": NPd[r] += delta
        elif kind == "NU": NUd[r] += delta
        elif kind == "os": osd[r] += delta
        else: n22 += delta
        try:
            t = rows_closed(Od, NPd, NUd, osd, n22)
        except AssertionError:
            return None
        return [sp for sp in closed_set if t[sp] > 131498]
    d = 2
    while d <= limit:
        o = opens(d)
        if o:
            return d - 2, o
        d += 2 if d < 4000 else 200
    return None, None

print("(footing) the room of each number of the 'Given' of Theorem A22: raised alone, in steps of two (of 200 beyond a rise of 4000), the lemma numbers held;")
print("          'value V, then ROW' = every closed row stays closed up to V (or up to the last step tried), and ROW opens next")
val = {"O": O, "NP": NP, "NU": NUodd, "os": os_}
tight = []
for kind, keys in [("O", range(2, 21)), ("NP", range(2, 21, 2)), ("NU", range(3, 22, 2)), ("os", sorted(k for k in os_ if k >= 3)), ("N22", [22])]:
    for r in keys:
        v0 = N22 if kind == "N22" else val[kind][r]
        d, o = room(kind, r)
        name = "N22's 8206" if kind == "N22" else "%s(%d) = %d" % (kind, r, v0)
        if d is None:
            print("    %-18s no closed row opens within a rise of 140000" % name)
        else:
            print("    %-18s up to %d (a rise of %d%s), then %s" % (name, v0 + d, d, "" if d < 4000 else ", by steps of 200", o))
            tight.append((d, name, o))
print("    the five with the least room:", sorted(tight)[:5])
# the numbers of T22's Remark B' that this reproduces
for kind, r, v in [("O", 16, 2374), ("NP", 18, 598), ("N22", 22, 8538), ("NP", 16, 198), ("NP", 12, 12), ("O", 18, 20548), ("O", 20, 61646), ("NP", 14, 56), ("NP", 10, 10)]:
    v0 = N22 if kind == "N22" else val[kind][r]
    d, o = room(kind, r)
    got = v0 + d
    tol = 0 if d < 4000 else 200
    assert abs(got - v) <= tol, (kind, r, got, v)
print("    T22's Remark B' has O(16) 2374, NP(18) 598, 8206 up to 8538, NP(16) 198, NP(12) 12, O(18) 20548, O(20) 61646, NP(14) 56, NP(10) 10: reproduced (the two large ones within a step of 200)")
print("rules22.py: the room list done")
