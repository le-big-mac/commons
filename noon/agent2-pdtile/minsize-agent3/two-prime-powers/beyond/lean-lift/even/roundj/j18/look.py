# usage: look.py FILE PATTERN [BEFORE] [AFTER] [MAX]: every hit of the regular expression PATTERN in FILE
# (line breaks taken out, runs of blanks made one), with its context.  A helper for reading (role J18).
import re, sys
f, p = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 150
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
txt = " ".join(open(f, encoding="utf-8").read().split())
hits = list(re.finditer(p, txt))
print("HITS", len(hits), "of", repr(p), "in", f)
for mo in hits[:mx]:
    print("--- at character", mo.start())
    print(txt[max(0, mo.start() - b):mo.end() + a])
