# own_ref.py -- a sum of the referee's own over numbers of the final texts (read by nobody): the largest number of a row
# other than (20,2,2) when the row (18,4,2) is taken by T24's Remark R1842' (iii) and not by its table.
import re
EVEN = "/home/agent3/lean/lift-check/even/"
t24 = open(EVEN + "round24e/t24/result.final.md", encoding="utf-8").read()
flat = " ".join(t24.split())
rows = {}
for ln in t24.split("\n"):
    m = re.match(r"\| \(([\d,]+)\) \|(.*)\| (closed|\*\*open\*\*) ", ln)
    if m:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows[tuple(int(x) for x in m.group(1).split(","))] = (int(re.findall(r"\d+", cells[5].split(";")[-1])[0]), m.group(3))
assert len(rows) == 61
closed = {s: v for s, (v, k) in rows.items() if k == "closed"}
assert len(closed) == 50 and closed[(18, 4, 2)] == 501868
# the two other numbers of T24 for (18,4,2), each asserted to stand in its final text with the words around it
assert "B has at most 350064 + 13068 + 101616 + 30928 = **495676** bad signings outside F_0" in flat
assert "without them 12·8558 = 102696 and the row 496756, still closed with 5198 to spare" in flat
assert 350064 + 13068 + 101616 + 30928 == 495676 and 350064 + 13068 + 102696 + 30928 == 496756
openrows = {}
for ln in open("rownum_ref.txt"):
    k, v = ln.split(); openrows[tuple(int(x) for x in k.split(","))] = int(v)
del openrows[(18, 4, 2)]; main = openrows.pop((20, 2, 2))
assert len(openrows) == 10 and main == 501954
for name, v1842 in [("T24's table (Lemma R1842, with the number beta(18))", 501868),
                    ("Remark R1842' (iii) (W18's Theorem 8 in the place of beta(18), with its two referees' remarks)", 495676),
                    ("Remark R1842' (iii) without the two referees' remarks", 496756)]:
    c = dict(closed); c[(18, 4, 2)] = v1842
    mc = max(c.values()); sc = max(c, key=c.get)
    mo = max(openrows.values()); so = max(openrows, key=openrows.get)
    top = max(mc, mo)
    print(f"(18,4,2) by {name}: the largest closed row {mc} at {sc}; the largest of the ten open rows other than the main one {mo} at {so}; "
          f"so every row but (20,2,2) has at most {top} outside sum 0, {top + 2704156} in all, {501954 - top} below the record")
print("the ten numbers, largest first:", sorted(openrows.items(), key=lambda kv: -kv[1]))
