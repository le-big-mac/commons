# threerows.py CENSUS.tsv : where the winning first bite lies on bars of three rows, held against what was known before
# this study (added 12 December 2026, after the first release; see the write-up, sections 3 and 6.2).
#
# Known before (A. E. Brouwer's page on Chomp, "Sequences from 3-by-n Chomp"; a = 1 + sqrt(2)/2, b = 1 + sqrt(2)):
#   (i)   the lost positions (p,q,q): for each q one p; p grows like a q, and "(For n below 130000 the n-th term lies
#         between an-1.310 and an+2.141.)"   [n = q; a first bite in row 2 at column q+1 of the bar of 3 by p leaves it]
#   (ii)  the p for which there is a lost position (p,p,r): the n-th "lies between bn-1.506 and bn+1.493"
#   (iii) the r of those positions: the n-th lies "between an-1.853 and an+0.940"
#         [a first bite in row 3 at column r+1 of the bar of 3 by p leaves (p,p,r)]
# Friedman and Landsberg's chapter of 2009 gives the shares of the two rows as the "probabilities" 2 - sqrt(2) (row 2) and
# sqrt(2) - 1 (row 3), which are 1/a and 1/b.
# Here the same differences are worked out from this study's table of bars, for the bars of 3 by 3 to 3 by 1,500.
# Then, for three to six rows, how far a row's bites lie from one straight line through the corner (bars of 50
# columns or more with one winning bite): the slope by least squares, and the largest misses in columns.
import math, sys
a = 1 + math.sqrt(2) / 2; b = 1 + math.sqrt(2)
rows = {}
for k, line in enumerate(open(sys.argv[1])):
    if k == 0: continue
    A, B, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    rows.setdefault(int(A), []).append((int(B), [tuple(map(int, w.split(','))) for w in where.split()]))
r3 = sorted(rows[3]); assert all(len(w) == 1 for _, w in r3) and [p for p, _ in r3] == list(range(3, r3[-1][0] + 1))
two = [(p, j - 1) for p, w in r3 for i, j in w if i == 2]; three = sorted((p, j - 1) for p, w in r3 for i, j in w if i == 3)
assert len(two) + len(three) == len(r3)
print('three rows: %d bars, 3 to %d columns; the winning first bite lies in row 2 on %d and in row 3 on %d' % (len(r3), r3[-1][0], len(two), len(three)))
print('  of 100 bars: row 2 %.1f, row 3 %.1f; the lines of (i) and (ii) give 100/a = %.1f and 100/b = %.1f' % (100 * len(two) / len(r3), 100 * len(three) / len(r3), 100 / a, 100 / b))
print('  share of the width left of the bite, as the lines give it: row 2 1/a = %.4f, row 3 a/b = %.4f' % (1 / a, a / b))
# (i): every q once, and p - a q inside the known strip
qs = sorted(q for p, q in two); assert qs == list(range(1, len(qs) + 1)), 'a q is missing or stands twice'
d1 = [p - a * q for p, q in two]
print('(i)   row 2: every q from 1 to %d stands once; p - a q lies between %.3f and %.3f; known to 130,000: between -1.310 and 2.141; inside: %s' % (len(qs), min(d1), max(d1), 'yes' if -1.310 <= min(d1) and max(d1) <= 2.141 else 'NO'))
# (ii), (iii): the known sequences begin with the position (2,2,1), which is no bar of this table (it begins at 3 columns): this table's first is their second
assert three[0] == (5, 3), three[0]
d2 = [p - b * (n + 2) for n, (p, r) in enumerate(three)]; d3 = [r - a * (n + 2) for n, (p, r) in enumerate(three)]
print('(ii)  row 3: %d positions (p,p,r); the n-th p less b n lies between %.3f and %.3f; known: between -1.506 and 1.493; inside: %s' % (len(three), min(d2), max(d2), 'yes' if -1.506 <= min(d2) and max(d2) <= 1.493 else 'NO'))
print('(iii) row 3: the n-th r less a n lies between %.3f and %.3f; known: between -1.853 and 0.940; inside: %s' % (min(d3), max(d3), 'yes' if -1.853 <= min(d3) and max(d3) <= 0.940 else 'NO'))
print('how far from one straight line through the corner (bars of 50 columns or more with one winning bite; t = columns left of the bite):')
for A in (3, 4, 5, 6):
    worst = 0.0
    for i in range(2, A + 1):
        pts = [(p, j - 1) for p, w in rows[A] if len(w) == 1 and p >= 50 for ii, j in w if ii == i]
        s = sum(p * t for p, t in pts) / sum(p * p for p, t in pts); dev = [t - s * p for p, t in pts]; worst = max(worst, -min(dev), max(dev))
        print('  %d rows, row %d: %d bars; slope %.4f; t less slope times width lies between %.1f and %.1f' % (A, i, len(pts), s, min(dev), max(dev)))
    print('  %d rows: the largest miss of any row is %.1f columns' % (A, worst))
