# Reader's list of every mention of twenty-two / 22 (as a size) on a page, with a window, for reading by eye.
# usage: all22_w.py FILE [skiplines comma-separated]
import re, sys
p = sys.argv[1]
skip = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 and sys.argv[2] else set()
width = int(sys.argv[3]) if len(sys.argv) > 3 else 170
key = re.compile(r"[Tt]wenty-two|m = 22|m ≥ 22|22 to 46|β\(22\)|\b22 marks|836,?930|836,?512")
t = open(p, encoding="utf-8").read().split("\n")
last = (-1, -1000)
for ln, line in enumerate(t, 1):
    if ln in skip:
        continue
    for m in key.finditer(line):
        if ln == last[0] and m.start() - last[1] < width:
            continue
        last = (ln, m.start())
        a = max(0, m.start() - width); b = min(len(line), m.end() + width)
        print("L%d c%d: …%s…" % (ln, m.start(), line[a:b]))
