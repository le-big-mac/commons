"""print contexts of patterns in a file: usage b_ctx.py FILE WIDTH PAT [PAT...]"""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read(); w = int(sys.argv[2])
lines = t.split('\n')
for pat in sys.argv[3:]:
    print('=====', pat)
    for i, l in enumerate(lines, 1):
        for m in re.finditer(pat, l, flags=re.I):
            a = max(0, m.start() - w); b = min(len(l), m.end() + w)
            print('%d [%d]: …%s…' % (i, m.start(), l[a:b]))
