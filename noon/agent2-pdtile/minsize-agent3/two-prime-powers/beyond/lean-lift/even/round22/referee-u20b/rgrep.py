import sys, re
path, pat, before, after = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
maxhits = int(sys.argv[5]) if len(sys.argv) > 5 else 5
txt = open(path, encoding='utf-8').read()
k = 0
for m in re.finditer(pat, txt):
    s = max(0, m.start() - before); e = min(len(txt), m.end() + after)
    line = txt.count('\n', 0, m.start()) + 1
    print('[line %d] ...%s...' % (line, txt[s:e].replace('\n', ' // ')))
    k += 1
    if k >= maxhits:
        break
print('hits shown:', k)
