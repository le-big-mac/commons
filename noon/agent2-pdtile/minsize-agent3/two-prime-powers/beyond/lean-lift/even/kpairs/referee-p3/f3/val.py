import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
def show(name, L, els, grouped=None):
    o = analyze(L, [(x, 1) for x in els], 'val')
    print(name, 'K=', o['K'], 'Kbar=', o['Kb'], 'E#T=', o['ET'], 'E#R=', o['ER'], 'K3=', o['K'] - o['Kb'], {k: str(v) for k, v in o.items() if k in ('K3pp', 'K3p', 'Kp', 'g1', 'g2', 'crossed', 'gam', 'KF1', 'KFG')}, flush=True)
    return o
show('Z3 {1,1,2,2} (expect 145/128)', 3, [1, 1, 2, 2])
show('PropO q=5 (expect 581/512, 129/128, 65/512)', 15, [1, 1, 11, 11, 12, 12, 3, 3, 9, 9])
show('Z45 (expect 145/128, Kbar 129/128)', 45, [1, 1, 2, 2, 9, 9, 18, 18, 27, 27, 36, 36])
show('Z15 {3,5,6,9,10,12} (author says 17/16)', 15, [3, 5, 6, 9, 10, 12])
o1 = show('Z135 (expect 2383/2048, 2063/2048, K3 5/32)', 135, [1, 1, 2, 2, 3, 3, 6, 6, 27, 27, 54, 54, 81, 81, 108, 108])
# the same, grouped (validation of the weighted evaluator against the brute one)
o2 = analyze(135, [(1, 1), (1, 1), (2, 1), (2, 1), (3, 2), (6, 2), (27, 2), (54, 2), (81, 2), (108, 2)], 'valg')
print('grouped Z135 equal to brute:', all(o1[k] == o2[k] for k in o1), flush=True)
o3 = show('crossed Z105 of statement 8 (expect E#T=1/8+17/8192)', 105, [88, 70, 98, 95, 3, 51, 36, 27, 27, 9, 24, 15, 75, 75, 60])
print('E#T - 1/8 =', o3['ET'] - Fraction(1, 8))
print('FAILS', len(FAILS))
for k in sorted(C): print(k, C[k])
