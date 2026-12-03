import sys
path = sys.argv[1]
t = ' '.join(open(path, encoding='utf-8').read().split())
for q in sys.argv[2:]:
    n = t.count(q)
    i = t.find(q)
    print(repr(q), 'count', n, '| context:', t[max(0, i-260):i+len(q)+200] if i >= 0 else '-')
    print()
