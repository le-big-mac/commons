# Referee ta, run 6: sums of the terms in the author's files; the rows (a,c,1) of the odd sizes; the rows formed by hand in part 8.
import sys, pickle, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

R, nums = pickle.load(open('/home/agent3/lean/lift-check/even/below/referee-ta/mytable.pkl', 'rb'))
nrow = 0
nsum = 0
tie_odd = tie_even = n_odd1 = n_even1 = 0
labels = {}
for m in range(25, 39):
    path = '/home/agent3/lean/lift-check/even/below/t26/tables/rows-%d.txt' % m
    mine = {q['split']: q for q in R[m]['rows']}
    stars = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        cells = [c.strip() for c in line.rstrip('\n').split('|')]
        sp = tuple(int(t) for t in re.findall(r'\d+', cells[0]))
        v = [int(c) for c in cells[2:8]]
        nrow += 1
        if v[0] + v[1] + v[2] + v[3] == v[4]:
            nsum += 1
        if m % 2 == 0:
            assert v[5] == v[4] + Z(m)
        if len(cells) > 8 and '*' in cells[8]:
            stars.append((sp, v[4]))
        if m % 2 and len(sp) == 3 and 1 in sp:
            q = mine[sp]
            lab = cells[1]
            labels[lab] = labels.get(lab, 0) + 1
            if sp[0] % 2:
                n_odd1 += 1
                if v[0] + v[1] == q['II'] and q['by'] == 'R5':
                    tie_odd += 1
            else:
                n_even1 += 1
                if v[1] == q['II'] and q['by'] == 'R5':
                    tie_even += 1
    print(m, 'author largest:', stars)
print('rows', nrow, '; E + II + III + N = number in', nsum)
print('odd sizes 25..37, rows (a,c,1) with a, c odd:', n_odd1, '; author E + II equals the (R5) number:', tie_odd)
print('odd sizes 25..37, rows (a,c,1) with a, c even:', n_even1, '; author II equals the (R5) number:', tie_even)
print('labels of the author in the rows with a class of one element, odd sizes 25..37:', labels)
for m, sp in ((25, (9, 9, 7)), (25, (11, 8, 6)), (25, (21, 2, 2)), (25, (12, 12, 1)), (25, (23, 2)), (26, (10, 10, 6)), (26, (24, 2)), (26, (23, 3)),
              (36, (16, 10, 10)), (36, (13, 13, 10)), (36, (34, 1, 1))):
    q = [x for x in R[m]['rows'] if x['split'] == sp][0]
    print(m, {k: q[k] for k in q})
