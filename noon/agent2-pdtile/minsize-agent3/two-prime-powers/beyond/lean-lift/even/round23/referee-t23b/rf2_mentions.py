import re, sys
t = open('../t23/result.as-at-second-look.md', encoding='utf-8').read()
key = sys.argv[1]
n = 0
for m in re.finditer(re.escape(key), t):
    n += 1
    a = max(0, m.start() - int(sys.argv[2])); b = min(len(t), m.end() + int(sys.argv[3]))
    line = t.count('\n', 0, m.start()) + 1
    print('[%d] line %d: ...%s...' % (n, line, t[a:b].replace('\n', ' / ')))
    print()
