# tab_ref.py -- the referee's own program for: the first splits from the definition; the table of Theorem A24 parsed
# from T24's final text and formed again from the Rules as T24's Statement 1 words them; the sums of the blocks (1) to (9)
# of the joined text; |E| by the formula; the twelve numbers.  Writes rownum_ref.txt for cnt_ref.py.
import re, random, itertools
from math import comb

EVEN = "/home/agent3/lean/lift-check/even/"
J = EVEN + "round24e/j24/result.as-returned.md"

def flat(path):
    return " ".join(open(path, encoding="utf-8").read().split())

def first_split(B, n):
    v, m = 0, n
    while m % 3 == 0:
        m //= 3; v += 1
    for j in range(1, v + 1):
        cls = {}
        for b in B:
            cls[b % 3**j] = cls.get(b % 3**j, 0) + 1
        if len(cls) > 1:
            return tuple(sorted(cls.values(), reverse=True)), j
    return (len(B),), None

# ---- (1) the first splits of twenty-four elements, from the definition
seen = {}
def note(B, n, why):
    fs, lev = first_split(B, n)
    assert sum(fs) == 24 and 1 <= len(fs) <= 3, (fs, n)
    seen.setdefault(fs, set()).add(why)
    return fs, lev
# every vector of class sizes on Z_3, and the same one level up on Z_9 and Z_27 (all elements in one class below)
nvec = 0
for a in range(25):
    for b in range(25 - a):
        c = 24 - a - b
        nvec += 1
        note([0] * a + [1] * b + [2] * c, 3, "Z_3")
        note([1] * a + [4] * b + [7] * c, 9, "Z_9, level 2")
        note([5] * a + [14] * b + [23] * c, 27, "Z_27, level 3")
        note([5 * 7] * a + [14 * 7] * b + [23 * 7] * c, 27 * 7, "Z_189, level 3")
# no power of 3 dividing n parts B
unparted = set()
for n, B in [(1, [0] * 24), (5, list(range(5)) * 4 + [0] * 4), (35, [random.Random(1).randrange(35) for _ in range(24)]),
             (9, [4] * 24), (45, [4 + 9 * k for k in range(5)] * 4 + [4] * 4), (3, [2] * 24),
             (27 * 25, [7 + 27 * k for k in range(24)])]:
    fs, lev = note(B, n, "no power of 3 dividing n parts B")
    unparted.add((fs, lev))
rnd = random.Random(24)
nrand = 0
for n in [3, 9, 15, 27, 45, 63, 81, 105, 225, 243, 315, 1215, 8505, 467775, 25, 77, 1]:
    for _ in range(3000):
        k = rnd.choice([1, 3, 9, 27, 81])
        base = rnd.randrange(n)
        B = [(base + k * rnd.randrange(n)) % n for _ in range(24)]
        note(B, n, "random")
        nrand += 1
splits = sorted(seen, reverse=True)
parts = [p for k in (1, 2, 3) for p in itertools.combinations_with_replacement(range(24, 0, -1), k) if sum(p) == 24]
print(f"(1) first splits met from the definition: {len(splits)} (class-size vectors on Z_3: {nvec}; random multisets: {nrand})")
print(f"    partitions of 24 into one, two, three parts: {sum(len(p)==1 for p in parts)} + {sum(len(p)==2 for p in parts)} + "
      f"{sum(len(p)==3 for p in parts)} = {len(parts)}; the same set: {set(parts) == set(splits)}")
print(f"    a multiset that no power of 3 dividing n parts (seven cases, with n prime to 3, and one class modulo the full power): {sorted(unparted)}")

# ---- (2) the table of Theorem A24 in T24's final text
t24raw = open(EVEN + "round24e/t24/result.final.md", encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(t24raw) if l.startswith("**9. Theorem A24"))
rows = {}
i = i0 + 1
while not t24raw[i].startswith("|"):
    i += 1
head = t24raw[i]
i += 2
while t24raw[i].startswith("|"):
    cells = [c.strip() for c in t24raw[i].strip().strip("|").split("|")]
    sp = tuple(int(x) for x in cells[0].strip("()").split(","))
    def last(c):
        return int(re.findall(r"\d+", c.split(";")[-1])[0])
    def first(c):
        return int(re.findall(r"\d+", c.split(";")[0])[0])
    assert sp not in rows
    rows[sp] = dict(E=last(cells[1]), II=last(cells[2]), III=last(cells[3]), N=last(cells[4]), row=last(cells[5]), tot=int(cells[6]),
                    II0=first(cells[2]), III0=first(cells[3]), row0=first(cells[5]), mark=cells[7])
    i += 1
print(f"(2) the table under Theorem A24 (head: {head.strip()}): {len(rows)} rows; all different; they are the 61 first splits: {set(rows) == set(splits)}")
closed = [s for s in rows if rows[s]["mark"].startswith("closed")]
opn = [s for s in rows if rows[s]["mark"].startswith("**open**")]
assert len(closed) + len(opn) == len(rows)
bad = 0
for s, r in rows.items():
    ok = r["E"] + r["II"] + r["III"] + r["N"] == r["row"] and r["row"] + 2704156 == r["tot"] and r["N"] == 30928
    ok = ok and r["E"] + r["II0"] + r["III0"] + r["N"] == r["row0"]
    m = re.search(r"\((\d+) (to spare|above)\)", r["mark"])
    if s in closed:
        ok = ok and m.group(2) == "to spare" and int(m.group(1)) == 501954 - r["row"] and r["row"] <= 501954
    else:
        ok = ok and m.group(2) == "above" and int(m.group(1)) == r["row"] - 501954 and r["row"] > 501954
    bad += not ok
print(f"    marked closed: {len(closed)}; marked open: {len(opn)}: {sorted(opn, reverse=True)}")
print(f"    rows in which 'row' is not the sum of its four columns, or 'row + 2704156', or the room, or the mark is against the number: {bad}")
big = max(closed, key=lambda s: rows[s]["row"])
second = sorted(closed, key=lambda s: -rows[s]["row"])[:4]
print(f"    the largest number of a closed row: {rows[big]['row']} at {big}; the four largest: {[(s, rows[s]['row']) for s in second]}")
print(f"    the smallest number that the table has for an open row: {min((rows[s]['row'], s) for s in opn)}; 2704156 = C(24,12): {comb(24,12) == 2704156}; 501954 = 3206110 - 2704156: {3206110 - 2704156 == 501954}")

# ---- (3) the table formed again from the Rules of T24's Statement 1 with the numbers of its "Given"
t24 = flat(EVEN + "round24e/t24/result.final.md")
def nums(pat):
    m = re.search(pat, t24)
    return [int(x) for x in m.group(1).split(", ")]
bl = nums(r"\*\*b\(r\)\*\* = ([\d, ]+) for r = 1, …, 23")
NPl = nums(r"\*\*NP\(r\)\*\* = ([\d, ]+) for r = 2, 4, …, 24")
NUl = nums(r"\*\*NU\(r\)\*\* = ([\d, ]+) for r = 1, 3, …, 23")
osl = nums(r"\*\*os\(r\)\*\* = ([\d, ]+) for r = 3, 5, …, 15")
assert len(bl) == 23 and len(NPl) == 12 and len(NUl) == 12 and len(osl) == 7
b = {r + 1: v for r, v in enumerate(bl)}
NP = {2 * k + 2: v for k, v in enumerate(NPl)}
NUo = {2 * k + 1: v for k, v in enumerate(NUl)}
os_ = {2 * k + 3: v for k, v in enumerate(osl)}
m17 = re.search(r"os\(17\) = (\d+) and os\(19\) = (\d+)", t24); os_[17], os_[19] = int(m17.group(1)), int(m17.group(2))
os_[21] = int(re.search(r"os\(21\) = (\d+) \(trivial", t24).group(1)); os_[1] = 0
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
O = lambda r: b[r] - Z(r)
NU = lambda r: NUo[r] if r % 2 else Z(r) + NP[r]
PP = lambda a, c: O(a) * O(c) - (O(a) - os_[a]) * (O(c) - os_[c]) // 2
assert all(((O(a) - os_[a]) * (O(c) - os_[c])) % 2 == 0 for a in range(3, 22, 2) for c in range(3, 22, 2) if a + c == 24)
def rules(sp):
    E = II = III = 0
    if sp in [(24,), (23, 1)]:
        pass
    elif len(sp) == 2:
        a, c = sp
        if a % 2 == 0:
            III = b[a] * b[c] - Z(a) * Z(c)
        else:
            III = PP(a, c)
    elif sp[2] == 1:
        a, c = sp[0], sp[1]
        II = 2 * NU(a + 1) * NU(c + 1) // 4
        assert (NU(a + 1) * NU(c + 1)) % 2 == 0
    elif all(x % 2 == 0 for x in sp):
        x, y, z = sp
        E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-24, 25, 2) if s != 0
                and abs(s) <= min(sp))
        def tu(x, y, z):
            t = NP[x + y] * NP[x + z] / 2
            return t, min(t, NP[x + y] * M(z), NP[x + z] * M(y))
        (tX, uX), (tY, uY), (tZ, uZ) = tu(x, y, z), tu(y, x, z), tu(z, x, y)
        S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
        assert S == int(S); II = int(S)
        III = b[x] * b[y] * b[z] - Z(x) * Z(y) * Z(z)
    else:
        x = next(v for v in sp if v % 2 == 0); y, z = [v for v in sp if v % 2]
        def r6(y, z):
            return NU(x + y) * min(NU(x + z) / 2, M(z) + NP[y + z] / 2, 2**z)
        v = min(r6(y, z), r6(z, y)); assert v == int(v); II = int(v)
        III = Z(x) * PP(y, z) + O(x) * O(y) * O(z)
    return E, II, III
diff = []
for s, r in rows.items():
    E, II, III = rules(s)
    if (E, II, III) != (r["E"], r["II0"], r["III0"]):
        diff.append((s, (E, II, III), (r["E"], r["II0"], r["III0"])))
print(f"(3) the Rules (R1) to (R6), (R4') as T24's Statement 1 words them, with b, NP, NU, os parsed from its 'Given': rows whose three columns "
      f"(the first numbers, by the Rules alone) differ from the final text: {len(diff)} of {len(rows)} {diff[:6]}")
closed_by_rules = [s for s in rows if sum(rules(s)) + 30928 <= 501954]
print(f"    closed by the Rules alone with 30928: {len(closed_by_rules)}; the closed rows that are not: {sorted(set(closed) - set(closed_by_rules), reverse=True)}")
# what (18,4,2) needs of b(18):  E + S' + 12*O(18) + 30928 <= 501954
E, II, III = rules((18, 4, 2))
room = 501954 - (E + II + 30928)
print(f"    (18,4,2): {E} + {II} + 12*O(18) + 30928 with O(18) = {O(18)} = b(18) - Z(18) = {b[18]} - {Z(18)}: {E + II + 12*O(18) + 30928}; "
      f"closed while O(18) <= {room // 12}, that is b(18) <= {room // 12 + Z(18)}; with T18's own 9278: {E + II + 12*9278 + 30928}")
print(f"    (20,4) with O(20) = {O(20)}: III = {b[20]*b[4] - Z(20)*Z(4)}; (22,2): III = {b[22]*b[2] - Z(22)*Z(2)}")

# ---- (4) the sums of the blocks (1) to (9) of the joined text, |E|, the twelve numbers
j = open(J, encoding="utf-8").read()
p1 = j[j.index("**(1) The fifty closed rows"): j.index("**(10) The main row")]
nsum = nbad = 0
for m in re.finditer(r"((?:\d+(?:·\d+)*)(?: \+ (?:\d+(?:·\d+)*))+) = \*{0,2}(\d+)", p1):
    val = sum(eval(t.replace("·", "*")) for t in m.group(1).split(" + "))
    nsum += 1
    if val != int(m.group(2)):
        nbad += 1; print("    SUM DIFFERS:", m.group(0), val)
print(f"(4) sums 'a + b + ... = N' in the blocks (1) to (9) of the joined text: {nsum}; wrong: {nbad}")
# every 'N ... K below/fewer than 3206110/501954' and 'N in all'
chk = []
for m in re.finditer(r"= \*{0,2}(\d+)\*{0,2} bad signings outside F_0, that is at most (\d+) bad signings(?: of 16777216)?[,:] (\d+) (?:below|fewer than) (?:the 501954 \(3206110\)|3206110)", p1):
    n, tot, room = map(int, m.groups()); chk.append((n, tot == n + 2704156, room == 501954 - n))
for m in re.finditer(r"= (\d+) bad signings outside F_0\*{0,2} \((\d+) in all\)\*{0,2}: (\d+) fewer than 501954", p1):
    n, tot, room = map(int, m.groups()); chk.append((n, tot == n + 2704156, room == 501954 - n))
print(f"    statements 'N outside F_0, that is N + 2704156 in all, 501954 - N below': {len(chk)}; all right: {all(a and b_ for _, a, b_ in chk)}: {[c[0] for c in chk]}")
others = dict(re.findall(r"(\d+) to spare\); \((17,7)\)", p1))
# the standing numbers of block (1)
print(f"    block (1): 501954 - 495676 = {501954-495676}; 501954 - 496756 = {501954-496756}; 12*8468 = {12*8468}; 12*8558 = {12*8558}; "
      f"350064 + 13068 + 102696 + 30928 = {350064+13068+102696+30928}; 350064 + 13068 + 101616 + 30928 = {350064+13068+101616+30928}")
# (17,7) with b(7) = 29 and with the trivial os(17)
def row177(b7, os17, os7=None):
    O17, O7 = b[17], b7
    o7 = os_[7] if os7 is None else os7
    return O17 * O7 - (O17 - os17) * (O7 - o7) / 2 + 30928
print(f"    (17,7): table {row177(28, os_[17])}; with b(7) = 29: {row177(29, os_[17])}; with the trivial os(17) = b(17): {row177(28, b[17])}; "
      f"the largest os(17) that keeps it closed: {max(o for o in range(15000, 17395) if row177(28, o) <= 501954)}; os(7) = {os_[7]}: with 12: {row177(28, os_[17], 12)}, with 13: {row177(28, os_[17], 13)}")
# |E| for the ten rows and the twelve numbers
tabE = j[j.index("The twelve numbers against 501954:"): j.index("**(f) A count of my own**")]
twelve = re.findall(r"^\| (.*?) \| (.*?) \| (\d+) \| (\d+) \| (\d+) \|$", tabE, flags=re.M)
assert len(twelve) == 12, len(twelve)
out = []
nb = 0
for name, src, n, room, tot in twelve:
    n, room, tot = int(n), int(room), int(tot)
    ok = room == 501954 - n and tot == n + 2704156 and n <= 501954
    if name.startswith("the fifty"):
        ok = ok and n == rows[big]["row"] and "(18, 4, 2)" in name
        sp = (18, 4, 2)
    else:
        sp = tuple(int(x) for x in re.findall(r"\d+", name))
    out.append((sp, n))
    nb += not ok
print(f"    the twelve numbers of the last table of (e): rows {len(twelve)}; 'below 501954' or 'in all' or 'at most 501954' wrong: {nb}; "
      f"the largest of the eleven other than the main row: {max((n, s) for s, n in out if s not in [(20,2,2)])}")
# each of the numbers must stand as the bold result in the quoted block of its row
blocks = {}
for m in re.finditer(r"\*\*\((\d+)\) (.*?)(?=\n\*\*\(\d+\) |\Z)", p1, flags=re.S):
    blocks[int(m.group(1))] = m.group(0)
want = {(16,4,4): 2, (14,6,4): 3, (12,8,4): 4, (10,10,4): 5, (12,6,6): 6, (10,8,6): 7, (8,8,8): 8, (16,6,2): 9, (14,8,2): 9, (12,10,2): 9, (18,4,2): 1}
nE = 0
for sp, n in out:
    if sp == (20, 2, 2):
        continue
    blk = blocks[want[sp]]
    quoted = "\n".join(l for l in blk.split("\n") if l.startswith(">"))
    assert re.search(r"(?<!\d)%d(?!\d)" % n, quoted), (sp, n)
    if sp != (18, 4, 2):
        x, y, z = sp
        E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-24, 25, 2) if s != 0 and abs(s) <= z)
        assert re.search(r"(?<!\d)%d \+" % E, quoted) or re.search(r"\|E\| = %d" % E, quoted), (sp, E)
        assert E == rows[sp]["E"]
        nE += 1
print(f"    each of the eleven numbers of my part stands in the quoted lines of its block; |E| by the formula stands in the quoted block and in T24's table for {nE} rows")
with open("rownum_ref.txt", "w") as f:
    for sp, n in out:
        f.write(",".join(map(str, sp)) + f" {n}\n")
