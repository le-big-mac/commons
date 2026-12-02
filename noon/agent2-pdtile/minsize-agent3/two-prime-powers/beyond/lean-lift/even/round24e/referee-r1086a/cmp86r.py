# Compares my list (frame86r-N.out, lines PAIR) with the author's list (r1086/iiibound86-N.out and -N-full.out):
# the largest value of the frame for each 3-split of X and each kind of Y.
import re, sys
for N in ('0', '2'):
    mine = {}
    for line in open('frame86r-%s.out' % N):
        if line.startswith('PAIR'):
            _, x, y, v = line.split()
            mine[(x, y)] = int(v)
    for suffix in ('', '-full'):
        theirs = {}
        for line in open('../r1086/iiibound86-%s%s.out' % (N, suffix)):
            m = re.match(r"\('(\([0-9,]+\))', '(Y[012])'\) (\d+) ", line)
            if m:
                theirs[(m.group(1), m.group(2))] = int(m.group(3))
        diff = [(k, mine.get(k), theirs.get(k)) for k in sorted(set(mine) | set(theirs)) if mine.get(k) != theirs.get(k)]
        print("n' = %s, the author's output iiibound86-%s%s.out: %d pairs of mine, %d of the author's, %d differ %s" % (N, N, suffix, len(mine), len(theirs), len(diff), diff))
        assert not diff
    assert max(mine.values()) == {'0': 60176, '2': 61472}[N]
    print("ASSERTED: n' = %s: my largest value is %d, and every pair (3-split of X, kind of Y) has the author's number" % (N, max(mine.values())))
