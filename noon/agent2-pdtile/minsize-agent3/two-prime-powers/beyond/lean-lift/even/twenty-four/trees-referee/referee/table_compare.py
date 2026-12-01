# Referee: my table of Step B (own_numbers-52.out) against the author's (a copy of mixed_bound2.py and tree_dp.py run in
# my folder: author-mixed_bound2.out), line by line.
import re
mine = {}
for line in open("own_numbers-52.out"):
    m = re.match(r"GTABLE x=(\d+): G=(\d+) at \((\d+), (\d+), (\d+)\); first such level alone (\d+); D=(\d+)", line)
    if m: mine[int(m.group(1))] = (int(m.group(2)), int(m.group(7)), (int(m.group(3)), int(m.group(4)), int(m.group(5))))
auth = {}
for line in open("author-mixed_bound2.out"):
    m = re.match(r"MIXED2 x=(\d+): G=(\d+) at \(a, b, c\)=\((\d+), (\d+), (\d+)\); D=(\d+)", line)
    if m: auth[int(m.group(1))] = (int(m.group(2)), int(m.group(6)), (int(m.group(3)), int(m.group(4)), int(m.group(5))))
both = sorted(set(mine) & set(auth))
print(f"TABLECOMPARE sizes in both tables: {len(both)} ({both[0]} to {both[-1]}); G differs in {sum(1 for x in both if mine[x][0] != auth[x][0])}; "
      f"D differs in {sum(1 for x in both if mine[x][1] != auth[x][1])}; place of the largest differs in {sum(1 for x in both if mine[x][2] != auth[x][2])}; "
      f"sizes only in mine: {sorted(set(mine) - set(auth))}")
