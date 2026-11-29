import sys, re
t = open(sys.argv[1]).read()
for p in sys.argv[2:]:
    print('==', p)
    for m in re.finditer(re.escape(p), t):
        ln = t.count('\n', 0, m.start()) + 1
        a = max(0, m.start() - 130); b = min(len(t), m.end() + 90)
        print('  line', ln, ':', t[a:b].replace('\n', ' // '))
