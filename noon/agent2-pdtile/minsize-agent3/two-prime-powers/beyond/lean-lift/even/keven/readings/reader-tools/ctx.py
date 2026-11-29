"""ctx.py FILE WIDTH PATTERN [PATTERN...]: print line number and WIDTH characters of context on both sides of every
match of each (regular-expression) pattern.  Reads only; writes nothing.  Optional env MAXLINE / MINLINE limit lines."""
import os, re, sys
f, w = sys.argv[1], int(sys.argv[2])
lo = int(os.environ.get('MINLINE', '0')); hi = int(os.environ.get('MAXLINE', '10**9').replace('10**9', '1000000000'))
lines = open(f, encoding='utf-8').read().split('\n')
for p in sys.argv[3:]:
    print('=== pattern', repr(p))
    n = 0
    for i, l in enumerate(lines, 1):
        if not (lo <= i <= hi):
            continue
        for m in re.finditer(p, l):
            n += 1
            a, b = max(0, m.start() - w), min(len(l), m.end() + w)
            print('  L%d c%d: …%s…' % (i, m.start(), l[a:b]))
    print('  matches:', n)
