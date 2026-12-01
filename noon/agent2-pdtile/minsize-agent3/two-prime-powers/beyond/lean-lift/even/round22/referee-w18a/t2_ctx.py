"""Second look: occurrences of given stretches in the revised text, with their line and a little context; usage: t2_ctx.py WIDTH PATTERN..."""
import sys
txt = open('/home/agent3/lean/lift-check/even/round22/w18/result.as-at-second-look.md', encoding='utf-8').read()
lines = txt.split('\n')
w = int(sys.argv[1])
for p in sys.argv[2:]:
    n = txt.count(p)
    print('== %r : %d time(s)' % (p, n))
    for i, l in enumerate(lines):
        k = l.find(p)
        while k >= 0:
            print('   line %d: ...%s...' % (i + 1, l[max(0, k - w):k + len(p) + w]))
            k = l.find(p, k + 1)
