# Referee j22a: search single named texts for stems; every hit with its line number, the head
# of its line and its surroundings.  usage: stems.py WIDTH FILE stem [stem ...]
import sys, re
width = int(sys.argv[1]); path = sys.argv[2]; stems = sys.argv[3:]
lines = open(path, encoding='utf-8').read().split('\n')
print('FILE', path, '(', len(lines), 'lines )')
for st in stems:
    hits = 0
    for i, l in enumerate(lines, 1):
        s = re.sub(r'\s+', ' ', l)
        for m in re.finditer(re.escape(st), s):
            hits += 1
            a = max(0, m.start() - width); b = min(len(s), m.end() + width)
            print('  [%s] line %d (%s…) @%d: …%s…' % (st, i, s[:40], m.start(), s[a:b]))
    print('STEM', repr(st), ': hits', hits)
