"""print context around fixed strings: B-ctx.py FILE BEFORE AFTER MAXHITS STRING..."""
import sys
f, b, a, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
s = open(f, encoding='utf-8').read()
for q in sys.argv[5:]:
    i = -1; n = 0
    print('=== %r in %s: %d hits' % (q, f.split('/even/')[-1], s.count(q)))
    while n < m:
        i = s.find(q, i + 1)
        if i < 0: break
        ln = s.count('\n', 0, i) + 1
        print('  [line %d] …%s…' % (ln, s[max(0, i - b):i + len(q) + a].replace('\n', ' ⏎ ')))
        n += 1
