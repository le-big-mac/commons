"""Print each occurrence of a regular expression in a file with some characters of context on each side.
usage: ctx.py REGEX WIDTH FILE..."""
import re, sys
rx = re.compile(sys.argv[1], re.I); w = int(sys.argv[2])
for path in sys.argv[3:]:
    s = open(path, encoding='utf-8', errors='replace').read()
    print("=== " + path)
    last = -1
    for m in rx.finditer(s):
        a = max(0, m.start() - w); b = min(len(s), m.end() + w)
        if a < last: a = last
        if a >= b: continue
        line = s.count('\n', 0, m.start()) + 1
        print(f"  [line {line}] …" + s[a:b].replace('\n', ' ⏎ ') + "…")
        last = b
