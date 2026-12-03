import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read().replace('\n', ' ')
for w in sys.argv[2:]:
    print(repr(w), t.count(w))
