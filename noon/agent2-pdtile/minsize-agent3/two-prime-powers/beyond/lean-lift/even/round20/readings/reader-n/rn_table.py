# Recomputes T20's table (final text) from its own columns: row sums, row + 184756, closed or not, the order of the rows.
import re, sys
from math import comb
path = "/home/agent3/lean/lift-check/even/round20/t20/result.final.md"
lines = open(path, encoding="utf-8").read().split("\n")
rows = []
for l in lines:
    m = re.match(r"^\| \((\d+(?:,\d+)*)\) \|", l)
    if m and l.count("|") >= 8:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        rows.append(cells)
print("rows parsed:", len(rows))


def nums(cell):
    # every alternative of a cell: numbers separated by ';'  (first number of each alternative)
    out = []
    for part in cell.split(";"):
        mm = re.search(r"\d+", part.replace("(4,4,4,4,4)", ""))
        out.append(int(mm.group(0)))
    return out


parts = set()
for a in range(20, 0, -1):
    for b in range(min(a, 20 - a), -1, -1):
        c = 20 - a - b
        if c <= b and c >= 0:
            parts.add(tuple(x for x in (a, b, c) if x > 0))
print("partitions of 20 into at most three parts:", len(parts))
seen = set()
final = {}
bad_lines = 0
for cells in rows:
    split = tuple(int(x) for x in cells[0].strip("()").split(","))
    seen.add(split)
    e, ii, iii, npr, row, rowp = (nums(c) for c in cells[1:7])
    s_last = e[-1] + ii[-1] + iii[-1] + npr[-1]
    s_first = e[0] + ii[0] + iii[0] + npr[0]
    ok_last = (s_last == row[-1])
    ok_first = (s_first == row[0])
    ok_plus = (row[-1] + 184756 == rowp[-1])
    closed = row[-1] <= 34434
    said_closed = ("closed" in cells[7].split(";")[-1]) and ("open" not in cells[7].split(";")[-1])
    final[split] = row[-1]
    flag = "" if (ok_last and ok_first and ok_plus and closed == said_closed) else "  <-- LOOK"
    if flag:
        bad_lines += 1
    # E from the definition of (R4) where three even classes
    extra = ""
    if len(split) == 3 and all(x % 2 == 0 for x in split):
        x, y, z = split
        E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-20, 21, 2) if s != 0 and abs(s) <= z)
        extra = " E recomputed %d %s" % (E, "ok" if E == e[-1] else "DIFFERS")
    print("%-10s cols(last) %s sum %d row %s %s | first-form sum %d row %d %s | +184756 = %d text %s %s | %s (text: %s)%s%s" % (
        split, (e[-1], ii[-1], iii[-1], npr[-1]), s_last, row[-1], "ok" if ok_last else "DIFF", s_first, row[0], "ok" if ok_first else "DIFF",
        row[-1] + 184756, rowp[-1], "ok" if ok_plus else "DIFF", "closed" if closed else "OPEN", cells[7][-40:], extra, flag))
print("rows that need a look:", bad_lines)
print("the table's 3-splits are exactly the partitions of 20 into at most three parts:", seen == parts, len(seen))
closed_rows = sorted([s for s in final if final[s] <= 34434], key=lambda s: -final[s])
open_rows = sorted([s for s in final if final[s] > 34434], key=lambda s: -final[s])
print("closed:", len(closed_rows), "open:", len(open_rows), [(s, final[s], final[s] + 184756) for s in open_rows])
five = {(16, 2, 2), (8, 6, 6), (10, 6, 4), (12, 4, 4), (8, 8, 4)}
rest = sorted([s for s in final if s not in five], key=lambda s: -final[s])
print("rows other than the five:", len(rest), "; largest five:", [(s, final[s], final[s] + 184756) for s in rest[:5]])
print("(8,8,4):", final[(8, 8, 4)], final[(8, 8, 4)] + 184756, "to spare", 34434 - final[(8, 8, 4)], "; (14,4,2) to spare", 34434 - final[(14, 4, 2)])
