# A referee's own forming of the numbers in the sentences that role R changed after its second looks:
# (A) first splits and what each row takes beyond the lists of T24's "Given" (Remark T26, the sentence after
#     Statement 2, part 6 on b(24));
# (B) Statement 2 with the numbers of T24's "Given": row's number against the number of (O6), odd m = 3..23
#     (Remark OS<=), the os lists, os(23) in its three forms;
# (C) T24's table: the rows with two numbers in a cell; (R6) and (R6'') at (9,9,6);
# (D) small things: U(m) even, the moduli by their primes beside 3.
import re
from math import comb

E = "/home/agent3/lean/lift-check/even/"
T24 = open(E + "round24e/t24/result.final.md", encoding="utf-8").read()
NEW = open(E + "below/r/result.final.md", encoding="utf-8").read()


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


# ---- the lists of T24's "Given", read from T24's text (its line "(8) b(r), r = 1..23: ...")
m = re.search(r"\(8\) b\(r\), r = 1\.\.23: ([0-9, ]+)\n", T24)
bl = ints(m.group(1)); assert len(bl) == 23
b = {r: bl[r - 1] for r in range(1, 24)}
m = re.search(r"NP\(r\), r = 2, 4, \.\.\., 24: ([0-9, ]+); NU\(r\), r = 1, 3, \.\.\., 23: ([0-9, ]+); os\(r\), r = 3, 5, \.\.\., 21: ([0-9, ]+)\n", T24)
npl, nul, osl = ints(m.group(1)), ints(m.group(2)), ints(m.group(3))
assert len(npl) == 12 and len(nul) == 12 and len(osl) == 10
NP = {2 * i + 2: npl[i] for i in range(12)}
NUo = {2 * i + 1: nul[i] for i in range(12)}
osG = {2 * i + 3: osl[i] for i in range(10)}
print("T24's lists read: b(23) =", b[23], " NP(24) =", NP[24], " NU(23) =", NUo[23], " os(21) =", osG[21])
print("all even:", all(v % 2 == 0 for d in (b, NP, NUo, osG) for v in d.values()))
print("os <= b in T24's lists:", all(osG[r] <= b[r] for r in osG))


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def NU(r):
    return NUo[r] if r % 2 else Z(r) + NP[r]


def P(r):
    return NP[r] if r % 2 == 0 else NUo[r]


def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        c = m - a
        if a >= c:
            out.append((a, c))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1:
                out.append((a, c, d))
    return out


# ---------------- (A) what the rows take
def takes_even(sp):
    m = sum(sp)
    t = {("NP", m)}
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        return t, "(R1)"
    if len(sp) == 2:
        a, c = sp
        if a % 2 == 0:
            return t | {("b", a), ("b", c)}, "(R2)"
        return t | {("b", a), ("os", a), ("b", c), ("os", c)}, "(R3)"
    odd = [x for x in sp if x % 2]
    if not odd:
        x, y, z = sp
        return t | {("NP", x + y), ("NP", x + z), ("NP", y + z), ("b", x), ("b", y), ("b", z)}, "(R4)"
    if 1 in sp:
        l = list(sp); l.remove(1)
        a, c = l
        return t | {("NU", a + 1), ("NU", c + 1)}, "(R5)"
    x = [v for v in sp if v % 2 == 0][0]
    y, z = odd
    return t | {("NU", x + y), ("NU", x + z), ("NP", y + z), ("b", x), ("b", y), ("os", y), ("b", z), ("os", z)}, "(R6)"


def takes_odd(sp):
    m = sum(sp)
    t = {("NU", m)}
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        return t
    if len(sp) == 2:
        a, c = sp
        t |= {("b", a), ("b", c)}
        ev, od = (a, c) if a % 2 == 0 else (c, a)
        if ev in (2, 4):
            t |= {("os", od)}          # Remark O7, for the rule for os only
        return t
    odd = [x for x in sp if x % 2]
    x, y, z = sp
    t |= {("b", x), ("b", y), ("b", z)}
    if len(odd) == 3:
        t |= {("NP", x + y), ("NP", x + z), ("NP", y + z)}
        if 1 in sp:
            l = list(sp); l.remove(1)
            t |= {("NU", l[0] + 1), ("NU", l[1] + 1)}
        return t
    xo = odd[0]
    yy, zz = [v for v in sp if v % 2 == 0]
    t |= {("NU", xo + yy), ("NU", xo + zz), ("NP", yy + zz)}
    if xo == 1:
        t |= {("NU", yy + 1), ("NU", zz + 1)}
    return t


def beyond(t):
    out = set()
    for k, r in t:
        if r == 1:
            continue
        if k == "NU" and r % 2 == 0:
            k = "NP"                    # NU(r) = Z(r) + NP(r) for even r
        if k == "b" and r <= 23: continue
        if k == "NP" and r <= 24: continue
        if k == "NU" and r <= 23: continue
        if k == "os" and r <= 21: continue
        out.add((k, r))
    return out


print("\n(A) first splits and what they take")
print("first splits of 24:", len(splits(24)), " of 26:", len(splits(26)), " of even m 6..38 together:", sum(len(splits(m)) for m in range(6, 39, 2)))
print("first splits of odd m 3..23 together:", sum(len(splits(m)) for m in range(3, 24, 2)))
rows26 = []
for sp in splits(26):
    t, rule = takes_even(sp)
    assert ("NP", 26) in t
    bb = beyond(t) - {("NP", 26)}
    if bb:
        rows26.append((sp, rule, sorted(bb)))
print("twenty-six: rows that take something beyond NP(26) and the lists:", rows26, "; the others:", len(splits(26)) - len(rows26))
ok = True
for m in range(25, 39):
    got = set()
    for sp in splits(m):
        got |= beyond(takes_even(sp)[0] if m % 2 == 0 else takes_odd(sp))
    if m % 2 == 0:   # the pattern of Remark T26 (ii), even m
        pat = {("NP", r) for r in range(26, m + 1, 2)} | {("NU", r) for r in range(25, m, 2)} | {("b", r) for r in range(24, m - 1)} | {("os", r) for r in range(23, m - 2, 2)}
    else:            # odd m
        pat = {("NU", r) for r in range(25, m + 1, 2)} | {("NP", r) for r in range(26, m, 2)} | {("b", r) for r in range(24, m - 1)} | {("os", r) for r in (m - 4, m - 2) if r >= 23}
    same = got == pat
    ok = ok and same
    if not same:
        print("  m =", m, "DIFFERENT: only mine", sorted(got - pat), "only the remark's", sorted(pat - got))
print("Remark T26 (ii): my lists equal its patterns for every m from 25 to 38:", ok)
# the sentence after Statement 2: for m = 25 only NU(25) (and os(23) for Remark O7); from 27 on also b(24..m-2), NP(26..m-1), NU(25..m-2)
g25 = set()
for sp in splits(25):
    g25 |= beyond(takes_odd(sp))
print("odd rows of 25 take beyond the lists:", sorted(g25))
# part 6: from twenty-seven on the odd rows take b(24) by (O2)
print("rows of 27 that take b(24):", [sp for sp in splits(27) if ("b", 24) in takes_odd(sp)])
print("rows of 26 that take b(24):", [sp for sp in splits(26) if ("b", 24) in takes_even(sp)[0]])

# ---------------- (B) Statement 2 with the numbers of T24's "Given"
def Ecount(sp, smin):
    tot = 0
    for s in range(-min(sp), min(sp) + 1):
        if s % 2 == 0 or abs(s) < smin:
            continue
        p = 1
        for c in sp:
            p *= comb(c, (c + s) // 2)
        tot += p
    return tot


def Sbound(x, y, z):
    def tu(a, b_, c):  # the class a against b_, c
        t = P(a + b_) * P(a + c) // 2
        u = min(t, P(a + b_) * M(c), P(a + c) * M(b_))
        return t, u
    tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
    delta = min(P(x + y) * 2 ** z, P(x + z) * 2 ** y, P(y + z) * 2 ** x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, delta), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)


def R5(a, c):
    return 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)


def row_and_os(sp, osrule=None):
    """(row's number, number of (O6)); with osrule (a dict) also Remark O7 in the rows (a, 2), (a, 4)"""
    m = sum(sp)
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        return NUo[m], NUo[m]
    if len(sp) == 2:
        a, c = sp
        row = NUo[m] + b[a] * b[c]
        o = row
        ev, od = (a, c) if a % 2 == 0 else (c, a)
        if osrule is not None and ev in (2, 4):
            o = min(o, NUo[m] + b[ev] * osrule[od])
        return row, o
    x, y, z = sp
    odd = [v for v in sp if v % 2]
    III = b[x] * b[y] * b[z]
    if len(odd) == 3:
        S = Sbound(x, y, z)
        row = NUo[m] + Ecount(sp, 1) + S + III
        o = NUo[m] + Ecount(sp, 3) + S + III
        if 1 in sp:
            l = list(sp); l.remove(1); a, c = l
            R = R5(a, c)
            Ee = 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2)
            assert Ee == Ecount(sp, 1) and Ecount(sp, 3) == 0 and III == 0
            assert R >= Ee
            row = min(row, NUo[m] + R)
            o = NUo[m] + min(S, R - Ee)
        return row, o
    xo = odd[0]
    yy, zz = [v for v in sp if v % 2 == 0]
    r6pp = min(NU(xo + yy) * M(zz), NU(xo + zz) * M(yy)) + NP[yy + zz] * 2 ** xo
    r6 = min(NU(xo + yy) * min(NU(xo + zz) // 2, M(zz) + NP[yy + zz] // 2, 2 ** zz),
             NU(xo + zz) * min(NU(xo + yy) // 2, M(yy) + NP[yy + zz] // 2, 2 ** yy))
    row = NUo[m] + min(r6, r6pp) + III
    if xo == 1:
        row = min(row, NUo[m] + R5(yy, zz))
    return row, row


print("\n(B) Statement 2 with the numbers of T24's lists, odd m = 3, ..., 23")
nrows = 0; worse = 0
big, osA, osB, osC = {}, {}, {}, {}
for m in range(3, 24, 2):
    rr = [(sp,) + row_and_os(sp) for sp in splits(m)]
    nrows += len(rr)
    worse += sum(1 for sp, r, o in rr if o > r)
    big[m] = max(rr, key=lambda t: t[1])
    osA[m] = max(o for sp, r, o in rr)                      # (O6) alone
    osB[m] = max(row_and_os(sp, osB)[1] for sp in splits(m))  # with Remark O7, the rule's own os below
    tl = dict(osG); tl.update({23: None})
    osC[m] = max(row_and_os(sp, osG)[1] for sp in splits(m)) if m <= 23 and all((sp[0] if sp[0] % 2 else sp[-1]) in osG or len(sp) != 2 or min(sp) not in (2, 4) or True for sp in splits(m)) and m - 2 in osG or m == 3 else None
print("rows:", nrows, "; rows with the (O6) number above the row's number:", worse)
print("largest row, m = 5..23:", [big[m][1] for m in range(5, 24, 2)], "at", sorted({(big[m][0][1:] if len(big[m][0]) > 1 else ()) for m in range(5, 24, 2)}))
print("largest row >= exact b(m):", all(big[m][1] >= b[m] for m in range(3, 24, 2)), "; equal at", [m for m in range(3, 24, 2) if big[m][1] == b[m]])
print("os by (O6) alone, m = 3..23:        ", [osA[m] for m in range(3, 24, 2)])
print("os with Remark O7, formed recursively:", [osB[m] for m in range(3, 24, 2)])
print("with O7: largest (O6) <= largest row:", all(osB[m] <= big[m][1] for m in osB), "; <= exact b(m):", all(osB[m] <= b[m] for m in osB))
print("(O6) alone <= exact b(m):", all(osA[m] <= b[m] for m in osA), [m for m in osA if osA[m] > b[m]])
# os(23) with Remark O7 when the os below are T24's list (os(21) = 248462, os(19) = 57346)
o23_T24 = max(row_and_os(sp, osG)[1] for sp in splits(23))
o23_rule = max(row_and_os(sp, osB)[1] for sp in splits(23))
o23_O6at21 = max(row_and_os(sp, {**osG, 21: osA[21]})[1] for sp in splits(23))
o23_small = max(row_and_os(sp, {r: min(osG[r], osA[r]) for r in osG})[1] for sp in splits(23))
print("os(23): (O6) alone", osA[23], "; O7 with the rule's own os below", o23_rule, "; O7 with T24's list below", o23_T24,
      "; O7 with T24's list but (O6) at 21:", o23_O6at21, "; O7 with the smaller of T24's list and (O6) at each size:", o23_small)
rows23 = sorted(((row_and_os(sp, osB)[1], sp) for sp in splits(23)), reverse=True)[:3]
print("the three largest (O6) numbers at 23 with O7 (rule's own os below):", rows23)
print("row (21,2) with O7: NU(23) + b(2)*os(21):", NUo[23], "+ 2 *", osG[21], "=", NUo[23] + 2 * osG[21], "(T24's os(21));", NUo[23] + 2 * osA[21], "((O6) at 21);", NUo[23] + 2 * osB[21], "(O7 recursively); the limit for 701110: os(21) <=", (701110 - NUo[23]) // 2)

# ---------------- (C) T24's table
print("\n(C) T24's table")
rows = []
for l in T24.split("\n"):
    c = [x.strip() for x in l.split("|")]
    if len(c) >= 8 and re.fullmatch(r"\(\d+(,\d+){0,2}\)", c[1]):
        rows.append((tuple(ints(c[1])), c[2:7], l))
rows24 = [r for r in rows if sum(r[0]) == 24]
print("rows whose first cell is a first split of 24:", len(rows24), "; different splits:", len({r[0] for r in rows24}), "; equal to my list of splits:", {r[0] for r in rows24} == set(splits(24)))
names = ["equal sums", "II other", "III", "N'", "row"]
two = [(r[0], [names[i] for i in range(5) if ";" in r[1][i]], "†" in r[2]) for r in rows24 if any(";" in x for x in r[1])]
print("rows with two numbers in a cell:", len(two))
for t in two:
    print("   ", t)
print("rows with a dagger anywhere:", sum(1 for r in rows24 if "†" in r[2]))
# (R6) and (R6'') at (9,9,6) by Statement 4 with T24's lists
x, y, z = 6, 9, 9
r6 = min(NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z), NU(x + z) * min(NU(x + y) // 2, M(y) + NP[y + z] // 2, 2 ** y))
r6pp = min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP[y + z] * 2 ** x
cell = [r for r in rows24 if r[0] == (9, 9, 6)][0][1]
print("(9,9,6): (R6) gives", r6, "; (R6'') gives", r6pp, "; T24's cells:", cell, "; row with (R6''): first row number -", r6, "+", r6pp, "=", ints(cell[4])[0] - r6 + r6pp)

# ---------------- (D) small things
print("\n(D)")
mU = re.search(r"U\(m\) for m = 5, 7, …, 39 \(`psi3_r.py`, exact fractions\): ([0-9, ]+) \(from", NEW)
U = ints(mU.group(1))
print("U(m), m = 5..39:", len(U), "numbers; all even:", all(u % 2 == 0 for u in U))


def primes_beside_3(n):
    ps = set(); d = 2
    while n > 1:
        if n % d == 0:
            ps.add(d); n //= d
        else:
            d += 1
    return sorted(ps - {3})


mods = [9, 15, 21, 27, 45, 63, 75, 105, 135, 147, 225, 315]
print("moduli by primes beside 3:", {n: primes_beside_3(n) for n in mods})
print("at most one:", [n for n in mods if len(primes_beside_3(n)) <= 1], "; two:", [n for n in mods if len(primes_beside_3(n)) == 2])
print("(12,12,12): 120812382 / C(36,18) =", round(120812382 / comb(36, 18), 4), "; 443824414 / C(36,18) =", round(443824414 / comb(36, 18), 4))
