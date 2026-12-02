# splits61.py -- checks (a) and part of (e).
# (a) the first splits of twenty-four elements, from the definition, against the rows of the
#     table of T24's Theorem A24 (parsed from the final text);
# (e) the table computed again from the Rules as T24's Statement 1 words them, with the
#     numbers of T24's "Given" (parsed from the final text, not typed).
import re
import random
from collections import Counter
from math import comb

EVEN = "/home/agent3/lean/lift-check/even/"
SRC = EVEN + "round24e/t24/result.final.md"
lines = open(SRC, encoding="utf-8").read().split("\n")
flat = re.sub(r"\s+", " ", "\n".join(lines))


# ---------- (a) first splits from the definition ----------
def first_split(B, n):
    """sizes of the classes of B modulo 3^j for the least j with 3^j | n at which B meets
    more than one class; (len(B),) if no power of 3 dividing n parts B."""
    j = 1
    while n % (3 ** j) == 0:
        c = Counter(b % (3 ** j) for b in B)
        if len(c) > 1:
            return tuple(sorted(c.values(), reverse=True))
        j += 1
    return (len(B),)


found = set()
# every way to lay twenty-four elements into the classes of Z_3 (all multisets of Z_3)
for a in range(25):
    for b in range(25 - a):
        c = 24 - a - b
        found.add(first_split([0] * a + [1] * b + [2] * c, 3))
on_z3 = set(found)
# moduli without 3, with 9, 27, 81 and other primes: random multisets, and multisets that part late
rng = random.Random(61)
tried = 0
for n in (1, 5, 35, 9, 27, 81, 45, 135, 189, 243 * 5, 3 ** 5 * 25 * 7 * 11):
    for _ in range(4000):
        k = rng.choice((1, 3, 9, 27, 81, 243))
        base = rng.randrange(n)
        B = [(base + k * rng.randrange(n)) % n for _ in range(24)]
        found.add(first_split(B, n))
        tried += 1
by_parts = sorted(found, key=lambda s: (len(s), [-x for x in s]))
parts = set()
for k in (1, 2, 3):
    def gen(rem, mx, k):
        if k == 0:
            if rem == 0:
                yield ()
            return
        for x in range(min(rem, mx), 0, -1):
            for rest in gen(rem - x, x, k - 1):
                yield (x,) + rest
    parts |= set(gen(24, 24, k))
print(f"(a) first splits met on Z_3 (all 325 size vectors): {len(on_z3)}; with {tried} random multisets on eleven moduli: {len(found)}")
print(f"    partitions of 24 into one, two or three parts: {len(parts)} = "
      f"{sum(len(s) == 1 for s in parts)} + {sum(len(s) == 2 for s in parts)} + {sum(len(s) == 3 for s in parts)}")
assert on_z3 == parts == found

# ---------- the table of Theorem A24, parsed ----------
rows = {}
order = []
for ln in lines:
    m = re.match(r"\| \((\d+(?:,\d+)*)\) \| (.*) \|$", ln)
    if m and ln.count("|") == 9:
        split = tuple(int(x) for x in m.group(1).split(","))
        cells = [c.strip() for c in m.group(2).split(" | ")]
        if len(cells) == 7 and sum(split) == 24 and re.fullmatch(r"\d+", cells[0]):
            assert split not in rows, split
            rows[split] = cells
            order.append(split)
print(f"    rows of the table of Theorem A24 in the final text: {len(rows)}")
assert set(rows) == parts, (set(rows) ^ parts)
print("    the 61 rows of the table are exactly the 61 first splits: yes")


def nums(cell):
    """a cell 'a' or 'a; b +' -> list of ints"""
    return [int(x) for x in re.findall(r"\d+", cell)]


closed = [s for s in order if rows[s][6].startswith("closed")]
opened = [s for s in order if rows[s][6].startswith("**open**")]
print(f"    marked closed: {len(closed)}; marked open: {len(opened)}: {opened}")
assert len(closed) + len(opened) == 61
said_open = re.search(r"The 11 open rows are exactly the eleven that have a role of their own: (.*?)\. So \*\*", flat).group(1)
named = [tuple(int(x) for x in t.split(",")) for t in re.findall(r"\((\d+,\d+,\d+)\)", said_open)]
assert sorted(named) == sorted(opened) and len(named) == 11
print("    the eleven rows named in part 0 of T24 are the eleven rows marked open: yes")

# ---------- the numbers of T24's "Given", parsed ----------
def series(pat):
    m = re.search(pat, flat)
    assert m, pat
    return [int(x) for x in m.group(1).split(", ")]


b_list = series(r"\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23")
NP_list = series(r"\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24")
NU_list = series(r"\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23")
os_list = series(r"\*\*os\(r\)\*\* = ([0-9, ]+) for r = 3, 5, …, 15")
assert len(b_list) == 23 and len(NP_list) == 12 and len(NU_list) == 12 and len(os_list) == 7
b = {r: b_list[r - 1] for r in range(1, 24)}
NP = {r: NP_list[r // 2 - 1] for r in range(2, 25, 2)}
NUodd = {r: NU_list[(r - 1) // 2] for r in range(1, 24, 2)}
os_ = {r: os_list[(r - 3) // 2] for r in range(3, 16, 2)}
m = re.search(r"os\(17\) = (\d+) and os\(19\) = (\d+)", flat)
os_[17], os_[19] = int(m.group(1)), int(m.group(2))
os_[21] = int(re.search(r"os\(21\) = (\d+) \(trivial", flat).group(1))
os_[1] = 0
TARGET = int(re.search(r"at most \*\*(\d+)\*\* = 3206110 − 2704156 bad signings outside F_0", flat).group(1))
assert TARGET == 3206110 - 2704156 == 3206110 - comb(24, 12)


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def O(r):
    return b[r] - Z(r)


def NU(r):
    return NUodd[r] if r % 2 else Z(r) + NP[r]


def PP(a, c):
    v = O(a) * O(c) - (O(a) - os_[a]) * (O(c) - os_[c]) / 2
    assert v == int(v)
    return int(v)


def half(x):
    assert x % 2 == 0, x
    return x // 2


def rules(split):
    """(E, II other, III) by the Rules (R1) to (R6) with (R4')"""
    s = split
    if len(s) == 1 or s == (23, 1):
        return 0, 0, 0                                         # (R1)
    if len(s) == 2:
        a, c = s
        if a % 2 == 0:
            return 0, 0, b[a] * b[c] - Z(a) * Z(c)             # (R2); II lies in N'(B) outside F_0
        return 0, 0, PP(a, c)                                  # (R3)
    x, y, z = s
    if 1 in s:                                                 # (R5): 3-split (a, c, 1)
        a, c = [t for t in s if t != 1][:2] if s.count(1) == 1 else (s[0], 1)
        return 0, 2 * NU(a + 1) * NU(c + 1) // 4, 0
    if all(t % 2 == 0 for t in s):                             # (R4), (R4'), (R2)
        E = sum(comb(x, (x + q) // 2) * comb(y, (y + q) // 2) * comb(z, (z + q) // 2)
                for q in range(-24, 25, 2) if q != 0 and abs(q) <= min(s))
        def t_of(c, a1, a2):
            return NP[c + a1] * NP[c + a2] / 2
        def u_of(c, a1, a2):
            return min(t_of(c, a1, a2), NP[c + a1] * M(a2), NP[c + a2] * M(a1))
        tX, tY, tZ = t_of(x, y, z), t_of(y, x, z), t_of(z, x, y)
        uX, uY, uZ = u_of(x, y, z), u_of(y, x, z), u_of(z, x, y)
        r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
        S = min(r4, r4p)
        assert S == int(S)
        III = b[x] * b[y] * b[z] - Z(x) * Z(y) * Z(z)
        return E, int(S), III
    ev = [t for t in s if t % 2 == 0]
    od = [t for t in s if t % 2 == 1]
    assert len(ev) == 1 and len(od) == 2 and min(od) >= 3      # (R6)
    xx = ev[0]
    cands = []
    for yy, zz in (od, od[::-1]):
        cands.append(NU(xx + yy) * min(NU(xx + zz) / 2, M(zz) + NP[yy + zz] / 2, 2 ** zz))
    II = min(cands)
    assert II == int(II)
    III = Z(xx) * PP(od[0], od[1]) + O(xx) * O(od[0]) * O(od[1])
    return 0, int(II), III


bad_rows = 0
largest_closed = (0, None)
lemma_rows = {}
for s in order:
    E, II, III = rules(s)
    cells = rows[s]
    tE, tII, tIII, tN, tRow, tAll = (nums(c) for c in cells[:6])
    ok = (tE[0] == E and tII[0] == II and tIII[0] == III and tN == [NP[24]]
          and tRow[0] == E + II + III + NP[24])
    final_row = tRow[-1]
    if len(tRow) == 2:      # a second number with a lemma named in the last column
        ok = ok and final_row == tE[-1] + tII[-1] + tIII[-1] + NP[24]
        lemma_rows[s] = (tRow, cells[6])
    ok = ok and tAll == [final_row + comb(24, 12)]
    is_closed = cells[6].startswith("closed")
    ok = ok and (is_closed == (final_row <= TARGET))
    room = re.search(r"\((\d+) (to spare|above)\)", cells[6])
    ok = ok and int(room.group(1)) == abs(TARGET - final_row)
    if is_closed and final_row > largest_closed[0]:
        largest_closed = (final_row, s)
    if not ok:
        bad_rows += 1
        print("    DIFFERS:", s, (E, II, III), cells)
print(f"(e) the table by the Rules (R1) to (R6), (R4') with the numbers of T24's 'Given': rows that differ from the final text: {bad_rows} of {len(order)}")
print(f"    (compared: the columns 'equal sums', 'II other', 'III' (first numbers), N', the row sum, row + {comb(24, 12)}, closed/open against {TARGET}, the room)")
print(f"    rows with a second number (a lemma in the place of a rule): {len(lemma_rows)}")
for s, (tRow, last) in lemma_rows.items():
    print(f"      {s}: {tRow[0]} by the Rules; {tRow[1]} with the lemma; {last}")
print(f"    the largest closed row: {largest_closed[1]} with {largest_closed[0]}, {TARGET - largest_closed[0]} below {TARGET}")
print(f"    closed rows: {len(closed)}; every one at most {TARGET}: {all(nums(rows[s][4])[-1] <= TARGET for s in closed)}")
print(f"    open rows with their numbers in T24's table (the last of each cell): " + "; ".join(f"{s}: {nums(rows[s][4])[-1]}" for s in opened))
