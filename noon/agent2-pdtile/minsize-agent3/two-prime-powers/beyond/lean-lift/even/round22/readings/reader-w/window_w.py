# Reader's helper: print a window around every occurrence of a literal string in given lines of a file.
# usage: window_w.py FILE "literal" before after [line numbers comma-separated]
import sys
p, lit, before, after = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
only = set(int(x) for x in sys.argv[5].split(",")) if len(sys.argv) > 5 and sys.argv[5] else None
for ln, line in enumerate(open(p, encoding="utf-8").read().split("\n"), 1):
    if only and ln not in only:
        continue
    i = line.find(lit)
    while i >= 0:
        print("L%d c%d: …%s…" % (ln, i, line[max(0, i - before): i + len(lit) + after]))
        i = line.find(lit, i + 1)
