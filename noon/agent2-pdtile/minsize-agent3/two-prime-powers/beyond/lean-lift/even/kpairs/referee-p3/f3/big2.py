import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
B1 = [(1, 6), (7, 4), (12, 2), (8, 6), (14, 4), (9, 2)]
def rep(name, o):
    keys = ['K', 'Kb', 'ET', 'ER', 'Kp', 't1', 'u3', 'K3p', 'K3pp', 'f', 'g1', 'g2', 'crossed', 'gam', 'KFG']
    print(name, '|', ', '.join('%s=%s' % (k, o[k]) for k in keys if k in o), '| K3(D)=', o['K'] - o['Kb'], flush=True)
# B5: Z_45, equal pairs {1,1},{2,2} over 3*B1: f = 45, f_0 = 5; D'' = B1 has v_3 = v_5 at a signing (a value at 3 that is in V(D'' mod f_0))
o = analyze(45, [(1, 1), (1, 1), (2, 1), (2, 1)] + [(3 * x, m) for x, m in B1], 'B5: equal pairs over 3*B1, Z_45, 28 elements'); rep('B5', o)
print('   P5: E#R =', o['ER'], ' K3(D\'\')/4 =', o['K3pp'] / 4, ' (K(D\')-1)/4 =', (o['Kp'] - 1) / 4, ' side form rhs', o['t1'] + o['u3'] + o['K3p'] / 4, flush=True)
# B6: Z_45, pairs {1,10},{2,2}: f = 9
o = analyze(45, [(1, 1), (10, 1), (2, 1), (2, 1)] + [(3 * x, m) for x, m in B1], 'B6: pairs {1,10},{2,2} over 3*B1, Z_45'); rep('B6', o)
print('   P5: E#R =', o['ER'], ' K3(D\'\')/4 =', o['K3pp'] / 4, ' side form: K3(D) <= rhs?', o['K'] - o['Kb'] <= o['t1'] + o['u3'] + o['K3p'] / 4, flush=True)
# B9: Z_45, the layers of B1 (10 and 10 elements, v_3 = v_5 at a signing) with an inner part that has elements prime to 5 and multiples of 9
c0 = dict(C)
o = analyze(45, B1 + [(27, 2), (36, 1), (18, 1)], 'B9: layers of B1 with more inner elements, Z_45, 28 elements'); rep('B9', o)
print('   v_3 in A at some signing:', C['dec with v_3 in A (clause used)'] - c0.get('dec with v_3 in A (clause used)', 0), flush=True)
# B10: Z_135: B1 lifted, layer classes flat at 9-divisors impossible (10 distinct), inner chain {9,9},{18,18} -> T2(b) with coincidences
o = analyze(135, B1 + [(27, 2), (54, 2)], 'B10: layers of B1 on Z_135'); rep('B10', o)
print('FAILS', len(FAILS))
for f in FAILS[:10]: print('  ', f)
for k in sorted(C):
    if not k.startswith('chk:') and not k.startswith('r='): print(k, C[k])
