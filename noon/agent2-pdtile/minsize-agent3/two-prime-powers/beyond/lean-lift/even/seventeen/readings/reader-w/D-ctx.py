import sys, re
page, before, after_ = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
s = open(page, encoding='utf-8').read()
lo = int(sys.argv[4]) if len(sys.argv) > 4 else 0
hi = int(sys.argv[5]) if len(sys.argv) > 5 else len(s)
for m in re.finditer(r'[Aa]dded (at )?99:99|Changed 99:99', s):
    k = m.start()
    if not (lo <= k < hi): continue
    ln = s.count('\n', 0, k) + 1
    e = s.find(']', k)
    print('--- line', ln)
    print(s[max(0, k - before):k].replace('\n', ' // '), '<<<', s[k:e + 1 + after_].replace('\n', ' // '))
    print()
