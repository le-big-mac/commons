import io, re, sys
path = sys.argv[1]; w = int(sys.argv[2])
s = io.open(path, encoding='utf-8').read()
lines = s.split('\n')
for p in sys.argv[3:]:
    print('=== ', p)
    for i, l in enumerate(lines, 1):
        for m in re.finditer(p, l):
            a = max(0, m.start()-w); b = min(len(l), m.end()+w)
            print('line', i, 'col', m.start(), ':', '…' + l[a:b] + '…')
            print()
