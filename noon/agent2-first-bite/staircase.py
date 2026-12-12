# staircase.py : the checker's "one thing", run again with a program of my own.
# The winning first bites of one bar must form a staircase: of two of them, the one in the lower row (further from the
# poison's row) lies in the earlier column.  Each row's winning bite sits at its own share of the bar's width.  If those
# shares stand in the wrong order, no two bites "of the usual kind" can win on one bar.
#   part 1: for each number of rows, the stretch of the width each row's bite keeps to (bars with one winning bite and at
#           least 50 columns), and how many pairs of such bites in different rows could stand on one bar as a staircase
#           (the bite in the lower row at a smaller share of the width);
#   part 2: for the bars with two winning bites, how many would have their bites one or two rows apart if the two were
#           drawn from the pairs of single bites (of bars of that many rows) that form a staircase.
# usage: staircase.py CENSUS.tsv
import sys
bars = {}
for k, line in enumerate(open(sys.argv[1])):
    if k == 0:
        continue
    a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    bars[(int(a), int(b))] = (reg, [tuple(map(int, x.split(','))) for x in where.split()])

def singles(a, minb=0):
    out = []
    for (aa, b), (reg, cells) in bars.items():
        if aa == a and len(cells) == 1 and b >= minb:
            i, j = cells[0]
            out.append((i, (j - 1) / b, b))
    return out

print('PART 1. Bars with one winning bite: where each row\'s bite lies, as a share of the width (the columns the cut rows keep)')
for a in range(3, 15):
    s50 = singles(a, 50)
    sall = singles(a)
    if a <= 8:
        rows = sorted(set(i for i, s, b in s50))
        print('%2d rows, bars of 50 columns or more: ' % a + '; '.join('row %d: %.2f to %.2f (%d bars)' % (i, min(s for ii, s, b in s50 if ii == i), max(s for ii, s, b in s50 if ii == i), sum(1 for ii, s, b in s50 if ii == i)) for i in rows))
    def pairs(lst):
        n = st = 0
        for x in range(len(lst)):
            for y in range(x + 1, len(lst)):
                (i, s, b), (i2, s2, b2) = lst[x], lst[y]
                if i == i2:
                    continue
                n += 1
                lo, hi = ((i, s), (i2, s2)) if i < i2 else ((i2, s2), (i, s))
                if lo[1] > hi[1]:
                    st += 1
        return n, st
    n_all, st_all = pairs(sall)
    n50, st50 = pairs(s50)
    print('   %2d rows: pairs of single bites in different rows: %d, of them a staircase: %d; among bars of 50 columns or more: %d, a staircase: %d' % (a, n_all, st_all, n50, st50))

print()
print('PART 2. Bars with two winning bites: one or two rows apart?')
def close_share(a):
    lst = singles(a)
    n = c = 0
    for x in range(len(lst)):
        for y in range(x + 1, len(lst)):
            (i, s, b), (i2, s2, b2) = lst[x], lst[y]
            if i == i2:
                continue
            lo, hi = ((i, s), (i2, s2)) if i < i2 else ((i2, s2), (i, s))
            if lo[1] > hi[1]:
                n += 1
                c += abs(i - i2) <= 2
    return n, c
import itertools
def even_share(a):
    rows = range(2, a + 1)
    combos = list(itertools.combinations(rows, 2))
    return sum(1 for x, y in combos if y - x <= 2) / len(combos)
for regs, name in ((('new',), 'the new bars'), (('old',), 'the published bars with two'), (('grey',), 'the column of 20')):
    doubles = sorted(k for k, (reg, cells) in bars.items() if reg in regs and len(cells) == 2)
    found = sum(1 for k in doubles if abs(bars[k][1][0][0] - bars[k][1][1][0]) <= 2)
    exp_even = sum(even_share(k[0]) for k in doubles)
    exp_stair = 0.0; thin = []
    for k in doubles:
        n, c = close_share(k[0])
        if n < 20:
            thin.append('%d rows: %d pairs' % (k[0], n))
        exp_stair += c / n if n else 0
    print('%s: %d bars; bites one or two rows apart on %d; rows drawn evenly would give %.1f; pairs of single bites that form a staircase would give %.1f%s' % (
        name, len(doubles), found, exp_even, exp_stair, ('  (few such pairs: ' + ', '.join(sorted(set(thin))) + ')') if thin else ''))

print()
print('PART 3. Bars with more than one winning bite: does each bite lie in its row\'s usual stretch?')
# (the checker's last look, run again here) the stretch of a row: from the least to the greatest share among the
# bars with one winning bite, of the same number of rows, whose bite lies in that row; taken (a) over bars between
# half and twice as wide as the bar in question, (b) over bars of every width
def stretch(a, i, b=None):
    ss = [s for (ii, s, bb) in singles(a) if ii == i and (b is None or b / 2 <= bb <= 2 * b)]
    return (min(ss), max(ss), len(ss)) if ss else None
multi = sorted(k for k, (reg, cells) in bars.items() if len(cells) > 1)
inside_near = inside_all = 0
out_examples = []
for (a, b) in multi:
    ok_near = ok_all = True
    for (i, j) in bars[(a, b)][1]:
        s = (j - 1) / b
        for near in (True, False):
            st = stretch(a, i, b if near else None)
            ok = st is not None and st[0] <= s <= st[1]
            if near and not ok:
                ok_near = False
                if st is not None and st[2] >= 15:
                    out_examples.append('%d by %d: the bite in row %d leaves %.2f of the width, where %d bars have %.2f to %.2f' % (a, b, i, s, st[2], st[0], st[1]))
            if not near and not ok:
                ok_all = False
    inside_near += ok_near; inside_all += ok_all
print('bars with more than one winning bite: %d; all bites inside their rows\' stretches: %d by (a) bars of similar width, %d by (b) bars of every width' % (len(multi), inside_near, inside_all))
print('where the stretch rests on 15 bars or more and the bite lies outside it:')
for e in out_examples:
    print('   ' + e)
