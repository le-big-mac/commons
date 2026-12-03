# Referee ta, second look, run 2: my rows of (I) against the author's tables-I, row by row; the rows (a,c,1); the text's numbers of (I) read by program.
import sys, pickle, re, os
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

R, nums = pickle.load(open('/home/agent3/lean/lift-check/even/below/referee-ta/mytableI.pkl', 'rb'))
base = '/home/agent3/lean/lift-check/even/below/t26/tables-I/'
print('files in tables-I:', sorted(os.listdir(base)))
tot = same = 0
diffs = []
n1odd = n1even = tie1 = tie2 = 0
for m in range(18, 39):
    path = base + 'rows-%d.txt' % m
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
    assert set(mine) == set(theirs), m
    ns = 0
    for sp in order:
        q = mine[sp]
        last = q['osn'] if m % 2 else Z(m) + q['num']
        mv = [q['E'], q['II'], q['III'], q['N'], q['num'], last]
        rule, tv, mark = theirs[sp]
        assert tv[0] + tv[1] + tv[2] + tv[3] == tv[4], (m, sp)
        if m % 2:
            mymark = ('*' if q['num'] == R[m]['b'] else '') + ('o' if q['osn'] == R[m]['os'] else '')
        else:
            mymark = '*' if q['num'] == R[m]['big'] else ''
        if m % 2 and len(sp) == 3 and 1 in sp:
            if sp[0] % 2:
                n1odd += 1
                tie1 += (tv[0] + tv[1] == q['II'] and q['by'] == 'R5')
            else:
                n1even += 1
                tie2 += (tv[1] == q['II'] and q['by'] == 'R5')
        if mv == tv and mymark.replace(' ', '') == mark.replace(' ', ''):
            ns += 1
        else:
            what = [n for n, a, c in zip(('E', 'II', 'III', 'N', 'number', 'last'), mv, tv) if a != c]
            if mymark.replace(' ', '') != mark.replace(' ', ''):
                what.append('mark %r/%r' % (mymark, mark))
            diffs.append((m, sp, rule, q['kind'], q['by'], tuple(what)))
    tot += len(order)
    same += ns
    print('size', m, ': rows', len(order), '; equal in all six numbers and the mark:', ns)
print('SIZES 18..38: rows', tot, 'equal', same, 'different', len(diffs))
import collections
kinds = collections.Counter((d[3], d[4], d[5]) for d in diffs)
print('kinds of difference (my kind, my term, columns that differ):', dict(kinds))
print('differences in number, N, III, last column or mark:', [d for d in diffs if set(d[5]) - {'E', 'II'}])
print('odd sizes 19..37: rows (a,c,1), a, c odd:', n1odd, '; author E + II = the (R5) number:', tie1, '; a, c even:', n1even, '; author II = the (R5) number:', tie2)

# the numbers of (I) in the revised text, read by program
txt = open('/home/agent3/lean/lift-check/even/below/t26/result.as-at-second-look.md', encoding='utf-8').read()
one = txt.replace('\n', ' ')
ms = re.findall(r'X_I\(26\) = (\d+), X_I\(28\) = (\d+), X_I\(30\) = (\d+), X_I\(32\) = (\d+), X_I\(34\) = (\d+), X_I\(36\) = (\d+), X_I\(38\) = (\d+)', one)
print('lines with the seven X_I(m):', len(ms), 'all equal to mine:', all([int(v) for v in t] == [R[m]['X'] for m in range(26, 39, 2)] for t in ms))
seg = one[one.index('**Theorem T26 (I)'):one.index('**Theorem T26 (II)')]
tr = re.findall(r'r = (\d+): (\d+), (\d+), (\d+)', seg)
print('triples of (I) (b):', len(tr), 'all equal to mine:', all((int(b), int(o), int(u)) == (R[int(r)]['b'], R[int(r)]['os'], R[int(r)]['NU']) for r, b, o, u in tr))
m4 = re.findall(r'b_I\(18\), b_I\(20\), b_I\(22\), b_I\(24\) = (\d+), (\d+), (\d+), (\d+)', seg)
print('b_I(18..24) even sizes in (I) (b):', m4, [nums['b'][r] for r in (18, 20, 22, 24)])
# part 0 tables
ne = no = 0
ok = True
bylab = {"R4'": "(R4')", 'D': '(rule D)', 'R4': '(R4)'}
for line in txt.split('\n'):
    c = [x.strip().replace('*', '') for x in line.strip().strip('|').split('|')]
    if len(c) == 14 and c[0].isdigit() and int(c[0]) in range(26, 39, 2):
        m = int(c[0]); q = R[m]; t = q['at'][0]
        mine = [str(m), str(q['n']), str(q['NP']), '(' + ','.join(map(str, t['split'])) + ')', str(t['E']), '%d %s' % (t['II'], bylab[t['by']]), str(t['III']),
                str(q['X']), str(largestX(m) - q['X']), fmt5(share_up(q['X'], m))]
        ne += 1
        if mine != c[:10]:
            ok = False
            print('DIFF even', c[:10], mine)
    if len(c) == 10 and c[0].isdigit() and int(c[0]) in range(19, 38, 2):
        r = int(c[0]); q = R[r]
        mine = [str(r), str(q['n']), str(q['NU']), str(q['b']), '(' + ','.join(map(str, q['at'][0])) + ')', str(q['os']), '(' + ','.join(map(str, q['osat'][0])) + ')']
        theirs7 = [c[0], c[1], c[2].split(' ')[0], c[3], c[4], c[5], c[6]]
        no += 1
        if mine != theirs7 or len(q['at']) != 1 or len(q['osat']) != 1:
            ok = False
            print('DIFF odd', theirs7, mine)
print('part 0, the columns of (I): even lines', ne, 'odd lines', no, 'all equal to mine:', ok)
