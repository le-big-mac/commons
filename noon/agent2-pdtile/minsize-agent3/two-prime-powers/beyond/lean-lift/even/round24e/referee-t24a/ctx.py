# show context around every occurrence of a pattern in ONE named text
import sys, re
f, pat = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 200
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
t = open(f, encoding='utf-8').read()
n = 0
last = -1
for m in re.finditer(pat, t):
    if m.start() < last: continue
    a = max(0, m.start() - before); b = min(len(t), m.end() + after)
    line = t.count('\n', 0, m.start()) + 1
    print('--- line', line, ':', t[a:b].replace('\n', ' // '))
    last = b
    n += 1
    if n >= mx: break
print('=== occurrences shown:', n, 'of', len(re.findall(pat, t)))
