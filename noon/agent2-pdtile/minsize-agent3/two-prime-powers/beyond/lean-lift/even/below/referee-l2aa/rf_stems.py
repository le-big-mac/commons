# places of stems in the revised text, each with its line and some words around it
import sys
p = '/home/agent3/lean/lift-check/even/below/l2a/result.as-at-second-look.md'
lines = open(p, encoding='utf-8').read().split('\n')
stems = sys.argv[1:]
for s in stems:
    n = 0
    out = []
    for i, l in enumerate(lines):
        j = l.find(s)
        while j >= 0:
            n += 1
            out.append('  line %d: …%s…' % (i + 1, l[max(0, j - 110):j + len(s) + 120]))
            j = l.find(s, j + 1)
    print('=== "%s": %d places' % (s, n))
    for o in out[:14]:
        print(o)
