# findtxt.py FILE REGEX [before] [after] [max]
# Searches a text with its line breaks taken out (runs of white space become one blank)
# and prints every match with some context.  Reads only; writes nothing.
import re
import sys

path, pat = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 200
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
txt = open(path, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", txt)
hits = list(re.finditer(pat, flat))
print(f"[{path}] pattern {pat!r}: {len(hits)} match(es)")
for k, m in enumerate(hits[:mx]):
    a = max(0, m.start() - before)
    b = min(len(flat), m.end() + after)
    print(f"--- {k + 1} at character {m.start()}:")
    print(flat[a:b])
