# usage: refctx.py FILE REGEX [before] [after] [maxhits] : hits of REGEX in the text of FILE with the line breaks taken out
import re, sys
p = sys.argv[1]; pat = sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
t = " ".join(open(p, encoding="utf-8").read().split())
hits = list(re.finditer(pat, t))
print("FILE %s | pattern %s | hits: %d" % (p, pat, len(hits)))
for n, m in enumerate(hits[:mx]):
    print("--- hit %d at %d: …%s…" % (n + 1, m.start(), t[max(0, m.start() - b):m.end() + a]))
