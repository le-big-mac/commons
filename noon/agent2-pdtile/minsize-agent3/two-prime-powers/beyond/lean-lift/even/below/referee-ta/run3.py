# Referee ta, run 3: my rows against the author's row tables, row by row, term by term.
import sys, pickle, re, collections
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

R, nums = pickle.load(open('/home/agent3/lean/lift-check/even/below/referee-ta/mytable.pkl', 'rb'))
tot_rows = 0
tot_same = 0
cross = collections.Counter()
diffs = []
for m in range(25, 43):
    folder = 'tables' if m <= 38 else 'beyond'
    path = '/home/agent3/lean/lift-check/even/below/t26/%s/rows-%d.txt' % (folder, m)
    theirs = {}
    order = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        cells = [c.strip() for c in line.rstrip('\n').split('|')]
        sp = tuple(int(t) for t in re.findall(r'\d+', cells[0]))
        assert sp not in theirs
        theirs[sp] = (cells[1], [int(c) for c in cells[2:8]], cells[8] if len(cells) > 8 else '')
        order.append(sp)
    mine = {q['split']: q for q in R[m]['rows']}
    assert len(mine) == R[m]['n']
    same_set = set(mine) == set(theirs)
    nsame = 0
    for sp in order:
        if sp not in mine:
            diffs.append((m, sp, 'not a row of mine'))
            continue
        q = mine[sp]
        last = q['osn'] if m % 2 else Z(m) + q['num']
        mv = [q['E'], q['II'], q['III'], q['N'], q['num'], last]
        rule, tv, mark = theirs[sp]
        cross[(m % 2, q['kind'], q['by'], rule)] += 1
        # marks
        if m % 2:
            mymark = ('*' if q['num'] == R[m]['b'] else '') + ('o' if q['osn'] == R[m]['os'] else '')
        else:
            mymark = '*' if q['num'] == R[m]['big'] else ''
        if mv == tv and mymark.replace(' ', '') == mark.replace(' ', ''):
            nsame += 1
        else:
            what = [n for n, a, c in zip(('E', 'II', 'III', 'N', 'number', 'last'), mv, tv) if a != c]
            if mymark.replace(' ', '') != mark.replace(' ', ''):
                what.append('mark %r/%r' % (mymark, mark))
            diffs.append((m, sp, rule, q['kind'], q['by'], what, mv, tv))
    for sp in mine:
        if sp not in theirs:
            diffs.append((m, sp, 'not a row of the author'))
    tot_rows += len(order)
    tot_same += nsame
    print('size', m, folder, ': rows author', len(order), 'mine', len(mine), 'same set', same_set, '; equal in all six numbers and the mark:', nsame)
    if m == 38:
        print('SIZES 25..38: rows', tot_rows, 'equal', tot_same)
print('SIZES 25..42: rows', tot_rows, 'equal', tot_same)
print('differences:', len(diffs))
for d in diffs:
    print('  ', d)
print('rule labels of the author against my kind and my term:')
for k in sorted(cross, key=lambda t: (t[0], t[1], t[2], t[3])):
    print('  ', 'odd ' if k[0] else 'even', k[1], '|', k[2], '|', k[3], ':', cross[k])
