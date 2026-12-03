import io, re, sys
s = io.open('/home/agent3/door/round-clock3/clock.candidate.md', encoding='utf-8').read()
pats = sys.argv[1:]
lines = s.split('\n')
for p in pats:
    print('=== ', p)
    for i, l in enumerate(lines, 1):
        for m in re.finditer(p, l):
            a = max(0, m.start()-260); b = min(len(l), m.end()+260)
            print('line', i, 'col', m.start(), ':', '…' + l[a:b] + '…')
            print()
