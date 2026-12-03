import sys, re
p = sys.argv[1]; w = int(sys.argv[2])
t = open(p, encoding='utf-8').read().replace('\n', ' ')
for s in sys.argv[3:]:
    print('==', repr(s), t.count(s))
    for m in re.finditer(re.escape(s), t):
        a = max(0, m.start() - w); b = min(len(t), m.end() + w)
        print('   …' + t[a:b] + '…')
