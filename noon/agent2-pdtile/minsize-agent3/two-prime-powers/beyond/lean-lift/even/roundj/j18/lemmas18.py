# What the rows (10,6,2), (15,3), (8,8,2) need THROUGH the three lemmas of T18's third referee (role J18,
# after the reports: referee j18a's change 1, its sums (a) to (d), formed again here from the sentences of the
# proofs, each cut from its source by quotes.py and parsed; nothing typed but the trial values 24, 42, 10).
import json, re
q = json.load(open("quotes.json"))
CL = 8984
def ints(s): return [int(t) for t in re.findall(r"\d+", s)]
# ---- the row (10,6,2), Lemma P106: its largest case, from T18's proof
b = q["T18-P106-largest"]["block"]
mo = re.search(r"\(6,2,2\): 2·(\d+)·(\d+)·(\d+) \+ (\d+)·(\d+) = (\d+) \+ (\d+) = (\d+);", b); assert mo
b6, b2a, b2b, z6, o622, tA, tB, tot = [int(x) for x in mo.groups()]
assert 2 * b6 * b2a * b2b == tA and z6 * o622 == tB and tA + tB == tot
# every case of the list formed again
cases = re.findall(r"\(([\d,]+)\): ([\d·]+) \+ (\d+)·(\d+) = (?:\d+ \+ \d+ = )?(\d+)", b)
for name, prod, a, c, t in cases:
    v = 1
    for f in prod.split("·"): v *= int(f)
    assert v + int(a) * int(c) == int(t), (name, prod, a, c, t)
mo2 = re.search(r"The largest number is (\d+)", b); assert int(mo2.group(1)) == tot == max(int(c[4]) for c in cases)
st = q["P106"]["block"]
mo = re.search(r"at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* bad signings outside F_0", st); assert mo
E, S, III, NP, row = [int(x) for x in mo.groups()]
assert III == 2 * tot and E + S + III + NP == row
lim = (CL - E - S - NP) // 2
print("P106: the proof's list of %d cases with a type A product, each formed again; the largest %d at (6,2,2) = 2·%d·%d·%d + %d·%d; the row is %d + %d + 2·%d + %d = %d and stays at most %d while the lemma's number is at most %d" % (len(cases), tot, b6, b2a, b2b, z6, o622, E, S, tot, NP, row, CL, lim))
t = 2 * 24 * b2a * b2b + z6 * o622
print("(a) with 24 for the %d (bad signings of a class of six: the value for six elements): 2·24·%d·%d + %d = %d, and the row is %d + %d + %d + %d = %d: %s" % (b6, b2a, b2b, tB, t, E, S, 2 * t, NP, E + S + 2 * t + NP, "open" if E + S + 2 * t + NP > CL else "closed"))
assert E + S + 2 * t + NP > CL
t = tA + z6 * 42
print("(b) with 42 for the %d (N1's Theorem 5, its number for the 3-split (6,2,2) of ten elements): %d + %d·42 = %d, and the row is %d: %s" % (o622, tA, z6, t, E + S + 2 * t + NP, "open" if E + S + 2 * t + NP > CL else "closed"))
assert E + S + 2 * t + NP > CL
n1 = q["N1-beta6"]["block"]; assert "needs β(6) = 11/32 exactly (row (6,2,2))" in n1
print("    N1 itself (cut): “in Theorem 5 the value β(10) = 73/256 needs β(6) = 11/32 exactly (row (6,2,2))”")
# ---- the row (15,3), Lemma L153 (a): T15's Remark S' and its second table
s15 = q["T15-S'"]["block"]; assert s15.endswith("(1) In every row the column N can read 1202.")
r555 = ints(q["T15-555"]["block"]); N, II3, III3, tot2 = r555[3], r555[4], r555[5], r555[6]
assert N + II3 + III3 == tot2
big = q["T15-S'-largest"]["block"]; assert "The largest is %d, at (5,5,5)" % tot2 in big
l = q["L153-end"]["block"]; mo = re.search(r"at most (\d+) \+ (\d+) = \*\*(\d+)\*\*", l); a8316, np2, r153 = [int(x) for x in mo.groups()]
assert a8316 == 2 * tot2 and a8316 + np2 == r153
lim2 = (CL - np2) // 2
print("L153 (a): %d = 2·%d, and T15's second table has (5,5,5): %d + %d + %d = %d, with “In every row the column N can read %d”; the row (15,3) is %d + %d = %d and stays at most %d while the %d is at most %d, that is while the %d is at most %d (the other two summands held)" % (a8316, tot2, N, II3, III3, tot2, N, a8316, np2, r153, CL, tot2, lim2, N, N + lim2 - tot2))
assert 2 * (tot2 + 62) + np2 == CL and 2 * (tot2 + 64) + np2 > CL
print("(c) with %d for the %d: 2·%d + %d = %d, closed; with %d: 2·%d + %d = %d, open. So through the %d the row (15,3) needs T15's %d within %d (in steps of 2)" % (N + 62, N, tot2 + 62, np2, 2 * (tot2 + 62) + np2, N + 64, tot2 + 64, np2, 2 * (tot2 + 64) + np2, tot2, N, 62))
# ---- the row (8,8,2), Lemma P88
p = q["T18-P88-proof"]["block"]
mo = re.search(r"at most (\d+)·\|O_C\| \+ (\d+)·M_C", p); c78, c8 = int(mo.group(1)), int(mo.group(2))
mo = re.search(r"\(4,2,2\) \(\|O\| ≤ (\d+), M ≤ (\d+)\): (\d+) \+ (\d+) = (\d+);", p); o, m, x1, x2, t816 = [int(x) for x in mo.groups()]
assert c78 * o == x1 and c8 * m == x2 and x1 + x2 == t816
st = q["P88"]["block"]; mo = re.search(r"at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* bad signings outside F_0", st)
E, S, III, NP, row = [int(x) for x in mo.groups()]; assert III == 2 * t816 and E + S + III + NP == row
lim3 = (CL - E - S - NP) // 2
t = c78 * 10 + c8 * m
print("P88: %d = %d·%d + %d·%d at (4,2,2), T16's Lemma S8's |O| ≤ %d and M ≤ %d there; the row is %d + %d + 2·%d + %d = %d and stays at most %d while the lemma's number is at most %d" % (t816, c78, o, c8, m, o, m, E, S, t816, NP, row, CL, lim3))
print("(d) with 10 for the %d of |O| at (4,2,2) (the two coefficients held): %d·10 + %d·%d = %d, above %d, and the row is %d: open; with %d for the M ≤ %d: %d·%d + %d·%d = %d, at most %d" % (o, c78, c8, m, t, lim3, E + S + 2 * t + NP, m + 16, m, c78, o, c8, m + 16, c78 * o + c8 * (m + 16), lim3))
assert t > lim3 and c78 * o + c8 * (m + 16) <= lim3
# ---- after the second looks: referee j18b's trials beside (a) to (d) (its offered 1 and its list "My own, unread"), formed again
print("TRIALS of referee j18b at its second look, formed again (the same cut sentences; one number raised, the rest held):")
E, S, III, NP, row = [int(x) for x in re.search(r"at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* bad signings outside F_0", q["P106"]["block"]).groups()]
t = 2 * 23 * b2a * b2b + z6 * o622; r_ = E + S + 2 * t + NP; assert r_ <= CL
print("(a′) with 23 for the %d: 2·23·%d·%d + %d = %d, and the row is %d: closed; so the 22 is needed exactly in steps of two (24 opens the row, 23 does not)" % (b6, b2a, b2b, tB, t, r_))
t = tA + z6 * 41; r_ = E + S + 2 * t + NP; assert r_ > CL
print("(b′) with 41 for the %d: %d + %d·41 = %d, and the row is %d: open; so the 40 is needed exactly, also in steps of one" % (o622, tA, z6, t, r_))
rooms = []
for name, prod, a, c, tt in cases:
    v = 1
    for f in prod.split("·"): v *= int(f)
    oN = int(c); k = 0
    while v + int(a) * (oN + k + 1) <= lim: k += 1
    rooms.append((name, oN, k))
print("    the rooms of N1's numbers in the eight cases of P106's list that have a product (the largest raise at which the case stays at most %d): %s" % (lim, "; ".join("(%s): %d may rise by %d" % r for r in rooms)))
assert dict((r[0], r[2]) for r in rooms)["6,2,2"] == 0
assert 2 * (tot2 + 62) + np2 + 2 <= CL + 2 and 2 * tot2 + 2 * 63 + np2 > CL
print("(c′) with 63 more in the %d: 2·%d + %d = %d: open (the %d and the %d taken as integers; in steps of one)" % (tot2, tot2 + 63, np2, 2 * (tot2 + 63) + np2, N, tot2))
Ep, Sp, IIIp, NPp, rowp = [int(x) for x in re.search(r"at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* bad signings outside F_0", q["P88"]["block"]).groups()]
t = c78 * 9 + c8 * m; r_ = Ep + Sp + 2 * t + NPp; assert r_ <= CL
print("(d′) with 9 for the %d of |O| at (4,2,2): %d·9 + %d·%d = %d, and the row is %d: closed; so the 8 is needed in steps of two (10 opens the row, 9 does not)" % (o, c78, c8, m, t, r_))
th1 = int(re.search(r"T15's Theorem 1 \((\d+)\)", q["L153-head"]["block"]).group(1)); s15 = int(re.search(r"Lemma 15s \((\d+) for \(13,1,1\)\)", q["L153-head"]["block"]).group(1))
print("    the case (13,1,1) of Lemma L153 (a): %d + %d + %d = %d; the %d alone may rise by %d before the row opens" % (th1, s15, np2, th1 + s15 + np2, s15, CL - np2 - th1 - s15))
print("RESULT lemmas18: the four sums of referee j18a's change 1 and the trials of referee j18b's second look formed again from the cut sentences; no assertion failed")
