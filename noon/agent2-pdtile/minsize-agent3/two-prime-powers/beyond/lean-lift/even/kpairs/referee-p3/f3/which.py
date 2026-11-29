import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
B1 = [(1, 6), (7, 4), (12, 2), (8, 6), (14, 4), (9, 2)]
decs = {'B1': (15, B1), 'B5': (45, [(1, 1), (1, 1), (2, 1), (2, 1)] + [(3 * x, m) for x, m in B1]), 'B6': (45, [(1, 1), (10, 1), (2, 1), (2, 1)] + [(3 * x, m) for x, m in B1]),
        'B9': (45, B1 + [(27, 2), (36, 1), (18, 1)]), 'B10': (135, B1 + [(27, 2), (54, 2)])}
for nm, (L, at) in decs.items():
    c0 = dict(C); o = analyze(L, at, nm)
    print(nm, 'r =', o['r'], {k: C[k] - c0.get(k, 0) for k in ('dec with v_3 in A (clause used)', 'dec with new value at 3m in A (clause used)', 'T2(b) equality', 'T2(b) refined equality', 'P4 (J) equality', 'L1(ii) strict at some signing')}, 'u3' , o.get('u3'), 'ET', o['ET'], 't1', o.get('t1'))
print('FAILS', len(FAILS))
