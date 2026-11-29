import re, sys
from collections import Counter
tot = Counter()
for f in sys.argv[1:]:
    for line in open(f):
        if line.startswith('by sizes: '):
            for a, b, n in re.findall(r"\((\d+),(\d+)\): (\d+)", line):
                a, b = sorted((int(a), int(b))); tot[(a, b)] += int(n)
print("by sizes (unordered):", ", ".join("(%d,%d): %d" % (k[0], k[1], v) for k, v in sorted(tot.items())), " sum", sum(tot.values()))
print("with a class of six or more:", sum(v for k, v in tot.items() if k[1] >= 6), "; with a class of ten or more:", sum(v for k, v in tot.items() if k[1] >= 10), "; one class empty:", sum(v for k, v in tot.items() if k[0] == 0))
