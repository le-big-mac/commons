# Statement 11's twelve numbers formed again from the long table of R20h's Statement 5 (list, N24's number, placement, bound for |S|)
# with the bounds for |Z(C)| that Statement 11 names; then the four lists without N24's two propositions; then some sums.
import re, math
E = "/home/agent3/lean/lift-check/even/"
raw = open(E + "round24d/r20h/result.final.md", encoding="utf-8").read()
N24 = open(E + "round-n24/n24/result.final.md", encoding="utf-8").read()
TARGET = 501954
assert math.comb(24, 12) == 2704156 and 2704156 + TARGET == 3206110 and 2 * math.comb(20, 11) == 335920
# the long table
rows = re.findall(r"^\| (\([0-9,]+\)) \| (\d+) \| \((π\d)\) ([^|]+) \| (\d+) \| ([^|]+) \| (\d+) \| (\d+) \| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", raw, flags=re.M)
print("rows of the long table of Statement 5:", len(rows))
by = {}
for l, nprime, pi, plc, s, how, zmay, t32872, t32428, tz, closes, spare in rows:
    by.setdefault(l, []).append((pi, plc.strip(), int(s), int(nprime), int(zmay), int(t32872), int(t32428), spare.strip()))
    assert 335920 + 4 * 32872 + int(s) + int(nprime) == int(t32872) and 335920 + 4 * 32428 + int(s) + int(nprime) == int(t32428), (l, pi)
    assert (TARGET - 335920 - int(s) - int(nprime)) // 4 == int(zmay), (l, pi, zmay)
print("every row: 'total with 32872', 'total with 32428' and '|Z(C)| may be' come out again: yes")
# N24 (b)
nb = dict((l, int(v)) for l, v in re.findall(r"^\| (\([0-9,]+\)) \| [^|]+ \| \*\*(\d+)\*\* \|", N24, flags=re.M))
assert len(nb) == 13, len(nb)
for l in by:
    assert all(r[3] == nb[l] for r in by[l]), l
print("the column |N'(B)| of the long table is N24 (b)'s number of the list in every row: yes (13 lists)")
wo = [int(v) for v in re.search(r"Without the two propositions \(b\) has (\d+), (\d+), (\d+), (\d+) for the four lists", N24).groups()]
four = ["(12,4,4,2,2)", "(14,4,2,2,2)", "(16,2,2,2,2)", "(12,6,2,2,2)"]
# Statement 11's table
i = raw.index("**Statement 11 (the twelve lists"); j = raw.index("**Statement 12 (the whole row). ADDED")
s11 = dict((l, (int(a), pl.strip(), int(b))) for l, a, pl, b in re.findall(r"^\| (\([0-9,]+\)) \| (\d+) \| \((π\d)\) [^|]+ \| (\d+) \|", raw[i:j], flags=re.M))
assert len(s11) == 12, len(s11)
def zb(l, pi):
    if l == "(8,4,4,4,4)" and pi == "π1": return 31778
    if l == "(10,4,4,4,2)" and pi == "π1": return 31792
    return 32346
print("Statement 11, first column, formed again (335920 + 4 z + |S| + N24's number; z = 32346, 31778 or 31792):")
for l in s11:
    tot = {(pi, plc): 335920 + 4 * zb(l, pi) + s + n for pi, plc, s, n, *_ in by[l]}
    mx = max(tot.values()); arg = [k for k in tot if tot[k] == mx]
    print("   %s: mine %d in %s; the text %d in %s, %d below; equal: %s" % (l, mx, arg[0][0], s11[l][0], s11[l][1], s11[l][2], mx == s11[l][0] and arg[0][0] == s11[l][1] and TARGET - mx == s11[l][2]))
print("the four lists without N24's two propositions (every placement of a list has the one number of N24 in its sum: asserted above):")
for l, w in zip(four, wo):
    d = w - nb[l]
    tot = max(335920 + 4 * zb(l, pi) + s + w for pi, plc, s, n, *_ in by[l])
    # Statement 5's own table (as returned): least room over the placements, each with the bound by which it closes
    spare5 = min(int(r[7]) for r in by[l])
    print("   %s: N24 %d, without %d (+%d); Statement 11: %d -> %d, room %d -> %d; Statement 5's long table: least 'to spare' %d -> %d without the propositions" % (
        l, nb[l], w, d, s11[l][0], tot, TARGET - s11[l][0], TARGET - tot, spare5, spare5 - d))
    assert tot == s11[l][0] + d
print("the bound for |S| that (π4) may have with 32346 and still close, by list (R20h has these with 32428):")
for l in s11:
    print("   %s: %d   (5174 used; with R18a's 7450 + 560 = 8010: %s)" % (l, TARGET - 335920 - 4 * 32346 - nb[l], "closed" if TARGET - 335920 - 4 * 32346 - nb[l] >= 8010 else "NOT closed"))
print("Statement 6:", 335920 + 4 * 32872 + 8206 + 17440, " with 8010 for a not heavy A the largest of U22's numbers is still", max(8206, 8010))
print("R20a (i):", 335920 + 4 * 31848 + 7714 + 30928, "(ii) X7 (a):", 335920 + 4 * 31850 + 7714 + 28872 + 2016, " without the trade:", 335920 + 4 * 31850 + 7714 + 30928)
print("R20a (iii):", 335920 + 4 * 32346 + 4366 + 30928, 335920 + 4 * 32626 + 4366 + 30928, 335920 + 4 * 32428 + 4366 + 30928, 335920 + 4 * 32328 + 4366 + 30928, 335920 + 4 * 32872 + 4366 + 30928)
print("R20a (iv), (v):", 335920 + 4 * 32872 + 514 + 30928, 335920 + 4 * 32872 + 1734 + 30928, 335920 + 4 * 32872 + 2248 + 30928)
print("Statement 11 'Not claimed':", [335920 + 4 * z + s + n for z in (32626, 32528) for s, n in ((7264, 29056), (7234, 28936), (5174, 30784))], 335920 + 4 * 32626 + 7242 + 28552)
print("(8,4,4,4,4) and (10,4,4,4,2) in (pi1) without Z20b's Statements 9, 10 (32346):", 335920 + 4 * 32346 + 7682 + 30784, 335920 + 4 * 32346 + 7522 + 29800)
print("equality: 2704156 + 501868 =", 2704156 + 501868, "; 2704156 + 501944 =", 2704156 + 501944, "; 2704156 + 501922 =", 2704156 + 501922, "; 2704156 + 501624 =", 2704156 + 501624)
print("U22's 7128 without its Statement 7 (7688) and with neither (7704), (14,4,2,2,2) in (pi1) at 32346:", 335920 + 4 * 32346 + 7688 + 27616, 335920 + 4 * 32346 + 7704 + 27616, "and without N24's propositions too:", 335920 + 4 * 32346 + 7704 + 27904)
