# my h0(m) against the author's jtable.out, part 3 (read after my own runs)
import re
mine = {}
for line in open("table.out"):
    mm = re.match(r"\s+m, h0, m - h0, ceil\(lambda m - 1/2\): \((\d+), (\d+), (\d+), (\d+)\)", line)
    if mm:
        mine[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(4)))
theirs = {}
t = open("/home/agent3/lean/lift-check/even/below/j/jtable.out").read()
part3 = t.split("3. lambda")[1].split("\n4.")[0]
for line in part3.splitlines():
    mm = re.match(r"(\d+) \| (\d+) \| (\d+) \| [0-9.]+ \| (\d+)", line)
    if mm:
        theirs[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(4)))
common = sorted(set(mine) & set(theirs))
print("rows in mine:", len(mine), " in the author's part 3:", len(theirs), " common:", len(common))
print("differences:", [(m, mine[m], theirs[m]) for m in common if mine[m] != theirs[m]])
print("even m <= 60 all in both:", all(m in mine and m in theirs for m in range(2, 61, 2)))
print("mine:", " ".join("%d:%d" % (m, mine[m][0]) for m in sorted(mine)))
