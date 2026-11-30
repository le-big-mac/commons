import re, sys
# usage: B1-ctx.py FILE START_LINE WIDTH PATTERN...   prints context of each regex match from START_LINE on
f, start, width = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = open(f, encoding='utf-8').read().split('\n')
t = '\n'.join(lines[start - 1:])
for pat in sys.argv[4:]:
    for m in re.finditer(pat, t):
        ln = start + t.count('\n', 0, m.start())
        print('[%s line %d] …%s…' % (pat, ln, t[max(0, m.start() - width):m.end() + width].replace('\n', ' ')))
        print()
