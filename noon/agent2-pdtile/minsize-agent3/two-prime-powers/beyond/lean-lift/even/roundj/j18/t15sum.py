# Referee j18b's sum with T15's 1204 (its second look, change 2; by its word its own and unread), formed again
# from T15's sentences and its second table, each cut by quotes.py (role J18, last replacements).
import json, re
q = json.load(open("quotes.json"))
CL = 8984
s = q["T15-1204"]["block"]
mo = re.match(r"So \|N\(B\)\| ≤ (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = (\d+)\. \(Added after the reports: the lemma's own clauses give (\d+), with the cases of equality; that is Proposition B′ below\. Lemma S keeps the (\d+) that it was given\.\)", s); assert mo, s
g = [int(x) for x in mo.groups()]; assert sum(g[:4]) == g[4] == g[6] and g[5] == g[4] - 2
n1204, n1202 = g[4], g[5]
print("T15, at the end of the statement of its Lemma B15 (cut): “%s”" % s)
t = q["T15-table2"]["block"]
assert "the last column is the row of Lemma S as returned" in t
rows = re.findall(r"\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", t)
rows = [(r[0], int(r[1]), int(r[2]), int(r[3]), int(r[4]), int(r[5])) for r in rows]
print("T15's second table: %d rows; column N is %d in %d of them; N + II + III is the total in %d of them" % (len(rows), n1202, sum(1 for r in rows if r[1] == n1202), sum(1 for r in rows if r[1] + r[2] + r[3] == r[4])))
assert all(r[1] == n1202 and r[1] + r[2] + r[3] == r[4] for r in rows)
two = [r for r in rows if r[5] == r[4] + 2]; more = [r for r in rows if r[5] != r[4] + 2]
print("    the column 'as returned' is the total + 2 in %d rows; it is larger in %d rows: %s" % (len(two), len(more), "; ".join("(%s) %d against %d" % (r[0], r[5], r[4]) for r in more)))
twocl = [r for r in more if r[0].count(",") == 1]
print("    of these %d, %d have two classes (there Remark S′ (2), T15's third referee's, strikes the column II) and the others are: %s" % (len(more), len(twocl), "; ".join("(%s)" % r[0] for r in more if r not in twocl) or "none"))
has13 = [r for r in rows if r[0] == "13,1,1"]
print("    the row (13,1,1) is %s the table" % ("in" if has13 else "not in"))
big = sorted(rows, key=lambda r: -r[4])[:3]
print("    the largest totals: %s" % "; ".join("(%s) %d" % (r[0], r[4]) for r in big))
# the sum: 1204 for the 1202 in the column N of every row, the other columns held (that is Remark S′ (2) and (3) kept)
new_tot = {r[0]: r[4] + (n1204 - n1202) for r in rows}
note = q["T15-table2-note"]["block"]; s3 = q["T15-S'-3"]["block"]
assert "1036 + 2796 = 3832" in s3
r1131 = [r for r in rows if r[0] == "11,3,1"][0]
print("    the row (11,3,1): total %d (“%s …”), as returned %d; Remark S′ (3) takes for a multiset that is not heavy at 5 a number of Proposition B′ itself (cut): “%s”" % (r1131[4], note[:75], r1131[5], s3))
new_tot["11,3,1"] = max(new_tot["11,3,1"], r1131[5])     # without Proposition B′ the row as returned stands for (11,3,1)
mx = max(v for k, v in new_tot.items() if k != "13,1,1"); arg = [k for k, v in new_tot.items() if v == mx and k != "13,1,1"]
l = q["L153-end"]["block"]; np2 = int(re.search(r"at most \d+ \+ (\d+) = \*\*\d+\*\*", l).group(1))
th1 = int(re.search(r"T15's Theorem 1 \((\d+)\)", q["L153-head"]["block"]).group(1)); s15 = int(re.search(r"Lemma 15s \((\d+) for \(13,1,1\)\)", q["L153-head"]["block"]).group(1))
assert s15 == n1202 + 34
print("Y1 with T15's %d for the %d in the column N of every row and the columns II and III held (for (11,3,1) the row as returned, %d): the largest row is (%s) with %d, and the row (15,3) of T18's table reads 2·%d + %d = %d: %s; the case (13,1,1) reads %d + %d + %d = %d" %
      (n1204, n1202, r1131[5], arg[0], mx, mx, np2, 2 * mx + np2, "closed" if 2 * mx + np2 <= CL else "open", th1, s15 + 2, np2, th1 + s15 + 2 + np2))
assert 2 * mx + np2 <= CL and mx == 4160
asr = max(r[5] for r in rows if r[0] != "13,1,1"); ar = [r[0] for r in rows if r[5] == asr and r[0] != "13,1,1"]
print("Y2 with the whole column 'as returned' (Lemma S as returned, without Remark S′ (1), (2), (3)): the largest row is (%s) with %d, and the row (15,3) would read 2·%d + %d = %d: %s" % (ar[0], asr, asr, np2, 2 * asr + np2, "closed" if 2 * asr + np2 <= CL else "open"))
r18 = open("rules18.out", encoding="utf-8").read(); mo = re.search(r"\| NU\(15\) \| 1202 \| ([^|]+)\| (\d+) \|", r18); assert mo
print("Y3 the three rows that take NU(15) by the Rules (%s) stay closed while it is at most %s: %d is within" % (mo.group(1).strip(), mo.group(2), n1204)); assert n1204 <= int(mo.group(2))
print("RESULT t15sum: referee j18b's sum with 1204 formed again (Y1); what it keeps of Remark S′ shown by Y2")
