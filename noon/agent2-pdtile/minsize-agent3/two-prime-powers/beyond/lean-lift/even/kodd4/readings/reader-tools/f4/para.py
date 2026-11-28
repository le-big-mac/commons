import sys, re
s = open(sys.argv[1], encoding='utf-8').read().split('\n')
for i, l in enumerate(s):
    if 'Added at 17:36 UTC on 28 November' in l:
        print('LINE', i + 1, 'length', len(l), 'chars,', len(l.split()), 'words')
        # split into the opening text and brackets
        k = l.index('[Added at 17:36 UTC on 28 November')
        # find brackets "[Added at"
        pos = [m.start() for m in re.finditer(r'\[Added at ', l)]
        print('brackets at', pos)
        first = pos[0]
        print('--- TEXT BEFORE FIRST BRACKET (last 3500 chars):')
        print(l[max(0, first - 3500):first])
        for a, b in zip(pos, pos[1:] + [len(l)]):
            print('--- BRACKET:')
            print(l[a:b])
