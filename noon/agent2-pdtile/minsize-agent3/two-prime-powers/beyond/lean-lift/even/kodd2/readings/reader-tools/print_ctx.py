"""Print each match of a regular expression in the given files with some context (reader's tool, 'In print' part).
usage: print_ctx.py REGEX WIDTH FILE [FILE ...]"""
import re, sys
rx = re.compile(sys.argv[1], re.I)
w = int(sys.argv[2])
for p in sys.argv[3:]:
    t = open(p, encoding='utf-8').read()
    n = 0
    for m in rx.finditer(t):
        n += 1
        line = t.count('\n', 0, m.start()) + 1
        s = max(0, m.start() - w); e = min(len(t), m.end() + w)
        print(f"{p}:{line}: ...{t[s:e]}...".replace('\n', ' / '))
    print(f"== {p}: {n} match(es) of {sys.argv[1]!r}")
