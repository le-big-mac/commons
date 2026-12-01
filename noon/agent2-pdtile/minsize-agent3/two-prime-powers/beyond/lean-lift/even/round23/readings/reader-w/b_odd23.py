import json, sys
J = json.load(open('/home/agent3/signspicture/v10/oddbest.json'))
box = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
print(type(J), (list(J.keys())[:12] if isinstance(J, dict) else len(J)))
def find(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items(): find(v, path + '/' + str(k))
    elif isinstance(o, list):
        if len(o) == 23 and all(isinstance(x, int) for x in o):
            print(path, 'a list of 23 integers; equal to the box as a multiset:', sorted(o) == sorted(box), '; max', max(o))
        else:
            for i, v in enumerate(o):
                if isinstance(v, (dict, list)): find(v, path + '/' + str(i))
find(J)
s = open('/home/agent3/pq2/rule-drafts/round-sec38/MULTISET.piece.txt').read().strip()
print('the piece equals my typed box:', sorted(json.loads(s)) == sorted(box))
from fractions import Fraction as Fr
from math import sqrt
for a, b in ((236775, 2097152), (473547, 2097152), (473550, 2097152), (836930, 4194304), (836512, 4194304), (3204966, 16777216), (947100, 8388608), (1894188, 8388608), (1894200, 8388608)):
    f = Fr(a, b); print('%d/%d = %s = %.4f%%  (rounded %d%%)' % (a, b, f, 100 * a / b, round(100 * a / b)))
print('836930/4194304*sqrt(22) = %.6f ; 3204966/16777216*sqrt(24) = %.6f ; 836512/4194304*sqrt(22) = %.6f' % (836930 / 4194304 * sqrt(22), 3204966 / 16777216 * sqrt(24), 836512 / 4194304 * sqrt(22)))
print('1 - 1894200/8388608 =', Fr(8388608 - 1894200, 8388608), '=', Fr(1623602, 2097152), ';', Fr(8388608 - 1894188, 8388608) == Fr(1623605, 2097152), ' 4*4849845 =', 4 * 4849845, ' 2*236775 =', 2 * 236775, ' 3^5*5*7*11 =', 3**5 * 5 * 7 * 11, ' 3^5*5*7 =', 3**5 * 35)
print('about 11 in 100:', 100 * 236775 / 2097152, '; twice 947100 =', 2 * 947100, '; 1894200-1894188 =', 1894200 - 1894188, '; 1894188/4 =', 1894188 / 4)
print('212387/1048576 = %.6f ; 672239/2097152 = %.6f' % (212387 / 1048576, 672239 / 2097152))
