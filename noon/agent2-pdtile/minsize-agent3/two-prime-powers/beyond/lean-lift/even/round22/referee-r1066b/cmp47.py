# Referee: my list of the 47 vectors s (largest FF, FF + 1408 + NB) against the author's ff66.out, row by row
import re
mine = {}
for line in open('fflist.out'):
    m = re.match(r"\((\d+), (\d+), (\d+), (\d+), (\d+)\) (heavy|not heavy) NB (\d+) max FF (\d+) at .*FF\+1408\+NB = (\d+)", line)
    if m: mine[tuple(int(m.group(i)) for i in range(1, 6))] = (m.group(6), int(m.group(8)), int(m.group(9)))
theirs = {}
for line in open('../r1066/ff66.out'):
    m = re.match(r"\s*s = \((\d+), (\d+), (\d+), (\d+), (\d+)\) \((heavy|not heavy)\): largest FF (\d+) at .*FF \+ 1408 \+ NB\(s\) = (\d+)", line)
    if m: theirs[tuple(int(m.group(i)) for i in range(1, 6))] = (m.group(6), int(m.group(7)), int(m.group(8)))
diff = [(s, mine.get(s), theirs.get(s)) for s in sorted(set(mine) | set(theirs)) if mine.get(s) != theirs.get(s)]
print("vectors s in my list: %d; in the author's output: %d; rows that differ (heavy or not, largest FF, FF + 1408 + NB): %d %s" % (len(mine), len(theirs), len(diff), diff))
