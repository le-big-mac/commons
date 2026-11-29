import sys, re
# usage: ctx.py FILE BEFORE AFTER MAX PATTERN...
f, b, a, mx = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
s = open(f, encoding='utf-8').read()
for p in sys.argv[5:]:
    n = 0
    for m in re.finditer(p, s):
        n += 1
        if n > mx: continue
        i, j = max(0, m.start() - b), min(len(s), m.end() + a)
        line = s.count('\n', 0, m.start()) + 1
        print('--- [%s] line %d: %s' % (p, line, s[i:j].replace('\n', ' ⏎ ')))
    print('=== [%s]: %d matches' % (p, n))
