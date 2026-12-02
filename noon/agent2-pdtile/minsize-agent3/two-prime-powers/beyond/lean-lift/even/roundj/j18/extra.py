# The sums of my own that parts 3, 4 and 5 use, each formed from numbers cut out of the quoted blocks
# (quotes.json) and asserted (role J18).  They are mine and no text's unless the line says so.
import json, re
q = json.load(open("quotes.json"))
def n(key, pat, g=1):
    mo = re.search(pat, q[key]["block"]); assert mo, (key, pat)
    return int(mo.group(g))
F0 = 48620; CL = n("A18-end", r"at most (\d+) = 57604 − 48620"); assert CL == 57604 - F0
print("closed means at most", CL, "outside F_0")
# (6,6,6) without the trade of Lemma E666: the four columns of the table
e = n("M", r"has at most (\d+) \+ 1248"); iii = n("M", r"\|III \\ F_0\| ≤ (\d+)"); s1 = n("E666-7", r"\((\d+) \+ 456 = 552\)"); np_ = n("N18-head", r"\*\*\|N′\(B\)\| ≤ (\d+)\*\*")
print("X1 (6,6,6) with the single bounds %d and %d in the place of Lemma E666 (7)'s 552: %d + %d + %d + %d = %d, above %d by %d" % (s1, np_, e, s1, iii, np_, e + s1 + iii + np_, CL, e + s1 + iii + np_ - CL)); assert e + s1 + iii + np_ > CL
# (10,4,4)
e10 = n("R10-R", r"has at most (\d+) \+ 1368"); iii10 = n("R10-R", r"\+ (\d+) \+ 634"); t10 = n("R10-R", r"\+ (\d+) = 8962"); col = n("R10-III", r"T18's column III has (\d+) for III")
print("X2 (10,4,4) with T18's column III (%d) in the place of Lemma III's %d: %d + %d + %d = %d, above %d by %d" % (col, iii10, e10, col, t10, e10 + col + t10, CL, e10 + col + t10 - CL)); assert e10 + col + t10 > CL
need = CL - e10 - iii10
r4 = n("R10-item3", r"T18's \(R4\)|where (\d+) would do", 1) if False else None
m = re.search(r"at most (\d+) \+ (\d+) otherwise", q["R10-R"]["block"]); a456, a170 = int(m.group(1)), int(m.group(2))
would = n("R10-item3", r"where (\d+) would do")
r4 = n("R10-Rprime1", r"(\d+) \+ 170 = 654") if False else None
print("X3 (10,4,4) needs |S′| + |N′(B)| at most %d − %d − %d = %d; in the case that is not heavy the statement has %d + %d = %d, and the text says that %d would do in the place of %d: %d + %d = %d" % (CL, e10, iii10, need, a456, a170, a456 + a170, would, a170, a456, would, a456 + would)); assert a456 + would == need
# (8,6,4)
e8 = n("R8-R8", r"has at most (\d+) \+ 1248"); t8 = n("R8-R8", r"\+ (\d+) = 8966"); p86 = n("R8-c", r"Lemma P86, (\d+) pairs"); iii86 = n("R8-c", r"III ≤ (\d+)\)"); need8 = n("R8-c", r"\|S′\| \+ \|N′\(B\)\| ≤ (\d+)")
assert 6 * p86 == iii86 and CL - e8 - iii86 == need8
print("X4 (8,6,4) without Remark P86′: 6·%d = %d, the row needs %d − %d − %d = %d (the text's number) and has %d: %d + %d + %d = %d, above %d by %d" % (p86, iii86, CL, e8, iii86, need8, t8, e8, iii86, t8, e8 + iii86 + t8, CL, e8 + iii86 + t8 - CL))
# (15,3), the case (13,1,1) of Lemma L153 (a)
th1 = n("L153-head", r"T15's Theorem 1 \((\d+)\)"); s15 = n("L153-head", r"Lemma 15s \((\d+) for \(13,1,1\)\)"); l153 = n("L153-end", r"at most (\d+) \+ 544")
print("X5 (15,3): Lemma L153 (a) is the larger of %d + %d = %d (the class of fifteen with 3-split (13,1,1): T15's Theorem 1 and Lemma 15s, which is given T15's Proposition B′) and %d (T15's Remark S′, twice); the first case stays at most %d − %d = %d while Lemma 15s's %d is at most %d" % (th1, s15, th1 + s15, l153, CL, np_, CL - np_, s15, CL - np_ - th1)); assert th1 + s15 <= l153
# equality
nums = {"(6,6,6)": 57604, }
tM = n("M", r"that is at most (\d+) bad signings"); t14 = n("R14a-R", r"that is at most (\d+) bad signings of 262144"); t10_ = n("R10-R", r"that is at most (\d+) bad signings of 262144"); t8_ = n("R8-R8", r"that is at most (\d+) bad signings of 262144")
r18 = open("rules18.out", encoding="utf-8").read(); mo = re.search(r"the largest is \(10, 6, 2\) (\d+) that is (\d+)", r18); t33 = int(mo.group(2))
others = max(t14, t10_, t8_, t33)
print("X6 the rows other than (6,6,6): %d, %d, %d and, for the 33 of the table, %d: the largest is %d; so more than %d bad signings need the first split (6,6,6), and %d is %d below %d" % (t14, t10_, t8_, t33, others, others, others, tM - others, tM)); assert others == t14 < tM
m81 = n("Mprime", r"= 8936 bad signings outside F_0: at most (\d+)\.\*\*"); m81o = n("Mprime", r"7184 \+ 1200 \+ 552 = (\d+)"); assert m81 == m81o + F0
t14b = n("R14a-T-a", r"every other multiset of the row has at most 8966 \((\d+)\)")
print("X7 on a modulus that 81 does not divide: (6,6,6) at most %d (Corollary M′, its sentence on 81); the other rows at most %d; given also R14a's Remark T (a) as it stands after the second looks, (14,2,2) at most %d, and the largest of %d, %d, %d, %d, %d is %d" % (m81, others, t14b, m81, t14b, t10_, t8_, t33, max(m81, t14b, t10_, t8_, t33)))
# ---- after the reports: sums that the two referees gave as their own, formed again here
b = q["T18-item1-room"]["block"]
mo = re.search(r"exactly (\d+) \+ (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = (\d+) in the last case, against the (\d+) that the row allows", b); assert mo
g = [int(x) for x in mo.groups()]; assert sum(g[:5]) == g[5] == g[6]
c18p = q["T18-C18prime"]["block"]; mo = re.search(r"\|N_7\(B\) \\ F_0\(B\)\| ≤ (\d+), and \d+ is attained", c18p); assert mo; n252 = int(mo.group(1))
e6p = q["E666prime-head"]["block"]
print("X8 (6,6,6), the last of the seven sums of Lemma E666 (7): %d + %d + %d + %d + %d = %d against %d (T18's sum, its part 6); with Remark C18′'s %d in the place of the %d: %d (referee j18b's sum, formed again)" % (g[0], g[1], g[2], g[3], g[4], g[5], g[6], n252, g[1], g[0] + n252 + g[2] + g[3] + g[4]))
assert g[0] + n252 + g[2] + g[3] + g[4] < g[6]
rp = n("R10-Rplus", r"that is at most \*\*(\d+)\*\* bad signings")
print("X9 given all that Theorem J18 is given: more than %d bad signings need the first split (6,6,6) or (14,2,2): the largest of %d, %d, %d is %d (referee j18b's sum, formed again)" % (max(t10_, t8_, t33), t10_, t8_, t33, max(t10_, t8_, t33)))
print("X10 given all that Theorem J18 is given and also R10's Theorem R⁺ (%d; both referees' of R10, added after its reports; itself given what R10's Theorem R is given and Lemma S⁺, only its 66 for (6,4,4,2,2)), the row (10,4,4) lies below the largest row of the table (%d), and more than %d bad signings need one of the first splits (6,6,6), (14,2,2), (8,6,4) (referee j18a's sum, formed again)" % (rp, t33, t33)); assert rp < t33
r18 = open("row18.out", encoding="utf-8").read(); mo = re.search(r"RESULT row18: the row \(18\) has the exact largest count (\d+)", r18); assert mo
rp_ = q["T18-rules-proof"]["block"]; assert "(R0) is Lemma T." in rp_ and "(R1) (18): by definition." in rp_
print("X11 the row (18) is exact: 48620 + 544 = %s, given the row (18) of T18's Theorem A18, that is Lemma N18's 544 with T18's Rules (R0) and (R1), of which (R0) is N1's Lemma T by T18's proof of the Rules, and a count on Z_35 (referee j18b's finding; counted again in row18.py and by referee j18a)" % mo.group(1)); assert 48620 + 544 == int(mo.group(1))
c = open("count18.out", encoding="utf-8").read(); mo = re.search(r"\| R14a \| Z_945 \| \(14,2,2\) \| (\d+) \|", c); assert mo
tc = q["R14a-T-c"]["block"]; assert "T18's named multiset [54, 54, 168, 168, 219, 219, 381, 381, 465, 465, 482, 482, 585, 585, 603, 603, 622, 622] on Z_945" in tc
print("X12 on a modulus that 81 does not divide the largest count lies between %s (the multiset on Z_945 = Z_(27·35) that R14a's Remark T (c) counts and calls “T18's named multiset”, counted in part 2 (f); a count, not a search) and %d (X7, given all that Theorem J18 is given and what X7 takes besides) (referee j18b's, formed again)" % (mo.group(1), max(m81, t14b, t10_, t8_, t33)))
print("RESULT extra: twelve sums formed and asserted")
