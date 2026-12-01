# Reads the 52 rows out of T22's table (the final text itself), counts the partitions of 22 that can be a first split,
# and writes rows41.json: first split -> the number in all that the SECTION's table claims for it.
import re, json, itertools
T22 = "/home/agent3/lean/lift-check/even/round22/t22/result.final.md"
lines = open(T22, encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("| 3-split | equal sums"))
rows = {}
detail = {}
i = start + 2
while lines[i].startswith("|"):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    sp = cells[0]
    def last(c):
        c = c.replace("†", "").strip()
        return int(c.split(";")[-1].strip())
    e, ii, iii, npr, row, tot = (last(c) for c in cells[1:7])
    rows[sp] = row
    detail[sp] = (e, ii, iii, npr, row, tot, cells[7])
    i += 1
print("rows in T22's table:", len(rows))
# every row: the four columns add up, and row + 705432 is the next column
bad = [sp for sp, (e, ii, iii, npr, row, tot, w) in detail.items() if e + ii + iii + npr != row or row + 705432 != tot]
print("rows whose columns do not add up or whose total is not row + 705432:", bad)
# the partitions of 22 into at most three parts (classes modulo 3^j: at most three classes of one class modulo 3^(j-1)),
# with at least two parts, and (22) for "never parts"
parts = [(22,)]
for a in range(22, 0, -1):
    for b in range(a, 0, -1):
        if a + b == 22:
            parts.append((a, b))
        for c in range(b, 0, -1):
            if a + b + c == 22:
                parts.append((a, b, c))
names = ["(" + ",".join(map(str, p)) + ")" for p in parts]
print("partitions of 22 into one part, two parts or three parts (order of the classes not counted):", len(parts),
      " two parts:", sum(1 for p in parts if len(p) == 2), " three parts:", sum(1 for p in parts if len(p) == 3))
print("partitions missing from the table:", sorted(set(names) - set(rows)), " rows that are no such partition:", sorted(set(rows) - set(names)))
closed = [sp for sp in rows if rows[sp] <= 131498]
opened = [sp for sp in rows if rows[sp] > 131498]
print("closed (row <= 131498):", len(closed), " open:", len(opened), sorted(opened))
print("largest closed row:", max((rows[sp], sp) for sp in closed), " in all:", max(rows[sp] for sp in closed) + 705432)
print("largest open row:", max((rows[sp], sp) for sp in opened), " in all:", max(rows[sp] for sp in opened) + 705432)
print("rows marked closed/open in the last cell agree with the numbers:",
      all(("open" in detail[sp][6]) == (rows[sp] > 131498) for sp in rows))
# "By the Rules alone, with the 8206: 40 rows close": the first numbers of the cells
first = {}
i = start + 2
while lines[i].startswith("|"):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    first[cells[0]] = int(cells[5].replace("†", "").split(";")[0].strip())
    i += 1
print("closed by the first numbers (the Rules alone):", sum(1 for v in first.values() if v <= 131498),
      " open:", sum(1 for v in first.values() if v > 131498))
print("open rows with three classes of even sizes each:", all(all(int(x) % 2 == 0 for x in sp.strip("()").split(",")) and sp.count(",") == 2 for sp in opened))
# against the author's reading
F = json.load(open("/home/agent3/pq2/rule-drafts/round-sec41/facts41.json"))["_"]
print("facts41.json rows equal the table's rows:", F["rows"] == rows, " open list equal:", sorted(F["open"]) == sorted(opened),
      " largest closed:", F["largest_closed"])
sec = {"(18,2,2)": 836930, "(14,4,4)": 836882, "(10,6,6)": 836820, "(10,8,4)": 836586, "(12,6,4)": 836312, "(8,8,6)": 836136}
out = {sp: (sec[sp] if sp in sec else rows[sp] + 705432) for sp in rows}
print("the section's numbers: largest of the 46:", max(v for sp, v in out.items() if sp not in sec), " largest of all but (18,2,2):",
      max(v for sp, v in out.items() if sp != "(18,2,2)"), " largest:", max(out.values()))
json.dump(out, open("rows41.json", "w"), indent=0)
