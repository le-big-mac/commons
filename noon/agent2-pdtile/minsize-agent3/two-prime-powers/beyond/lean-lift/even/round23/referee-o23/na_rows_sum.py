# NUM-A: from the table of part 2 AS PRINTED IN THE TEXT: the largest II + III (Corollary P23 uses 560802), and N + II + III = total.
import re, sys
txt = open(sys.argv[1]).read()
rows = re.findall(r"^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", txt, flags=re.M)
print("rows parsed:", len(rows))
best = max((int(b) + int(c), a) for a, n, b, c, t in rows)
print("largest II + III:", best)
badsum = [(a, n, b, c, t) for a, n, b, c, t in rows if int(n) + int(b) + int(c) != int(t)]
print("rows where N + II + III differs from the total:", badsum)
print("largest total:", max((int(t), a) for a, n, b, c, t in rows))
print("all N equal 237866:", all(n == "237866" for a, n, b, c, t in rows))
splits = sorted(tuple(int(x) for x in a.split(",")) for a, n, b, c, t in rows)
exp = sorted(set([(23,)] + [(a, 23 - a) for a in range(12, 23)] + [(a, b, 23 - a - b) for a in range(1, 22) for b in range(1, a + 1) if 1 <= 23 - a - b <= b]) - {(21, 1, 1)})
print("the 3-splits of the table are all partitions of 23 into at most three parts but (21,1,1):", splits == exp, len(exp))
