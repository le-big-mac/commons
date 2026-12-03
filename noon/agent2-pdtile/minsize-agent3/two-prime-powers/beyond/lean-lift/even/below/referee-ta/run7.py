# Referee ta, run 7: the numbers of the text (part 0 tables, Theorem (a), (b)) read by program and held against my table.
import sys, pickle, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

R, nums = pickle.load(open('/home/agent3/lean/lift-check/even/below/referee-ta/mytable.pkl', 'rb'))
txt = open('/home/agent3/lean/lift-check/even/below/t26/result.as-returned.md', encoding='utf-8').read().split('\n')
ok = True
ne = no = 0
bylab = {"R4'": "(R4')", 'D': '(rule D)', 'R4': '(R4)'}
for line in txt:
    c = [x.strip().replace('*', '') for x in line.strip().strip('|').split('|')]
    if len(c) == 11 and c[0].isdigit() and int(c[0]) in range(26, 39, 2):
        m = int(c[0])
        q = R[m]
        t = q['at'][0]
        mine = [str(m), str(q['n']), str(q['NP']), '(' + ','.join(map(str, t['split'])) + ')', str(t['E']), '%d %s' % (t['II'], bylab[t['by']]), str(t['III']),
                str(q['X']), str(largestX(m)), str(largestX(m) - q['X']), fmt5(share_up(q['X'], m))]
        ne += 1
        if mine != c or len(q['at']) != 1 or not closes(q['X'], m):
            ok = False
            print('DIFF even', c, mine)
    if len(c) == 8 and c[0].isdigit() and int(c[0]) in range(25, 38, 2):
        r = int(c[0])
        q = R[r]
        mine = [str(r), str(q['n']), str(q['NU']), str(q['b']), '(' + ','.join(map(str, q['at'][0])) + ')', fmt5(share_up(q['b'], r)), str(q['os']),
                '(' + ','.join(map(str, q['osat'][0])) + ')']
        no += 1
        if mine != c or len(q['at']) != 1 or len(q['osat']) != 1:
            ok = False
            print('DIFF odd', c, mine)
print('part 0: even lines', ne, 'odd lines', no, 'all equal to mine:', ok)
one = ' '.join(txt)
ms = re.findall(r'X\(26\) = (\d+), X\(28\) = (\d+), X\(30\) = (\d+), X\(32\) = (\d+), X\(34\) = (\d+), X\(36\) = (\d+), X\(38\) = (\d+)', one)
print('lines with the seven X(m):', len(ms), 'all equal to mine:', all([int(v) for v in t] == [R[m]['X'] for m in range(26, 39, 2)] for t in ms))
ms = re.findall(r'r = (\d+): (\d+), (\d+), (\d+)', one)
print('triples (b, os, NU) of (b):', len(ms), 'all equal to mine:', all((int(b), int(o), int(u)) == (R[int(r)]['b'], R[int(r)]['os'], R[int(r)]['NU']) for r, b, o, u in ms))
