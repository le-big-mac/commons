# Reader's helper: print every match of a regular expression in a text file with some context.
# usage: ctx.py FILE PATTERN [before] [after] [max]
import re, sys

path, pat = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 200
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
lines = open(path, encoding="utf-8").read().split("\n")
k = 0
for ln, line in enumerate(lines, 1):
    for mm in re.finditer(pat, line):
        a, b = max(0, mm.start() - before), min(len(line), mm.end() + after)
        print(f"[{path.split('/')[-2]}:{ln}:{mm.start()}] …{line[a:b]}…\n")
        k += 1
        if k >= mx:
            sys.exit(0)
