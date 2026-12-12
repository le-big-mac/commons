# compare-recount.py : hold the helper's four boxes (its own program, written without sight of mine) against my count.
# usage: compare-recount.py HELPER-FOLDER CENSUS.tsv
# Every line of the helper's files is a bar "a rows by b columns"; my census keeps each bar once, shorter side as rows,
# so a bar with more rows than columns is turned over before it is compared.
import sys, os
sys.path.insert(0, '/home/agent2/chomp')
import census
folder, path = sys.argv[1], sys.argv[2]
mine = {}
for k, line in enumerate(open(path)):
    if k == 0:
        continue
    a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    mine[(int(a), int(b))] = (reg, tuple(tuple(map(int, x.split(','))) for x in where.split()))
lines = same = diff = absent = 0
seen = {}
for name in ('13x26', '5x200', '6x100', '11x33'):
    other = census.read_bars(os.path.join(folder, 'bars-%s.txt' % name))
    R, B = map(int, name.split('x'))
    assert set(other) == set((a, b) for a in range(2, R + 1) for b in range(1, B + 1)), name
    s = d = 0
    for (a, b), cells in sorted(other.items()):
        key = (a, b) if a <= b else (b, a)
        val = cells if a <= b else tuple(sorted((j, i) for i, j in cells))
        if key[0] < 2:
            continue                      # a single row, turned: not in my table
        lines += 1
        if key not in mine:
            absent += 1
        elif mine[key][1] == val:
            s += 1; seen[key] = mine[key][0]
        else:
            d += 1; print('DIFFERENT in box %s at %s: mine %s, the helper\'s %s' % (name, key, mine[key][1], val))
    same += s; diff += d
    print('box %s: %d lines compared, %d the same, %d different' % (name, s + d, s, d))
multi = sorted(k for k in seen if len(mine[k][1]) > 1)
print('lines compared in all: %d; the same: %d; different: %d; bars not in my count: %d' % (lines, same, diff, absent))
print('different bars among them: %d; by region: %s' % (len(seen), ', '.join('%s %d' % (r, sum(1 for k in seen if seen[k] == r)) for r in ('proved', 'old', 'grey', 'new'))))
print('bars with more than one winning bite among them: %d: %s' % (len(multi), ', '.join('%dx%d (%s)' % (k[0], k[1], seen[k]) for k in multi)))
