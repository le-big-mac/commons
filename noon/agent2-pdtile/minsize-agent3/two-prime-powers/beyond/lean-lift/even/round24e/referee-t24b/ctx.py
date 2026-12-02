# Referee: print each place of a literal phrase in a text, with the line number and some context.
import sys
f, before, after = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = open(f, encoding='utf-8').read().split('\n')
for p in sys.argv[4:]:
    hits = 0
    for i, l in enumerate(lines, 1):
        k = l.find(p)
        while k >= 0:
            hits += 1
            print('[%s] line %d: ...%s...' % (p, i, l[max(0, k - before):k + len(p) + after]))
            k = l.find(p, k + 1)
    if hits == 0:
        print('[%s] not found' % p)
