import sys, re, os
# usage: F-ctx.py FILE WIDTH FROMLINE TOLINE PATTERN...
f, w, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
pats = sys.argv[5:]
L = open(os.path.expanduser(f), encoding='utf-8').read().split('\n')
rx = re.compile('|'.join('(?:%s)' % p for p in pats))
n = 0
for i, l in enumerate(L, 1):
    if i < lo or i > hi: continue
    last = -10**9
    for m in rx.finditer(l):
        if m.start() < last + w: continue
        last = m.start(); n += 1
        a, b = max(0, m.start() - w), min(len(l), m.end() + w)
        print('%d@%d: ...%s[[%s]]%s...' % (i, m.start(), l[a:m.start()], m.group(0), l[m.end():b]))
print('hits shown:', n)
