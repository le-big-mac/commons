"""R1084: the two multisets of Remark L on Z_93555 = Z_(3^5*5*7*11): each multiset of eleven pairs on Z_8505 with its
pairs in eleven different classes modulo 11 (the record's kind).  (a) the multiset with 832316 (build2.py, the order
j_X = 2 < j_Y = 3 < j_6 = 4); (b) the lift of the search's multiset with 832464 (lift-105.out, its first).
Counted exactly by the planner's pieces22.analyse (counter exactn.py)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round22/plan')
import pieces22, build2
A = build2.build(jX=2, j6=4, jY=3)
B = [2484, 2917, 3647, 4862, 5103, 5122, 5842, 6562, 7050, 7296, 8046]
for name, P in (('(a)', A), ('(b)', B)):
    Q = [next(x for x in range(p, 93555, 8505) if x % 11 == i) for i, p in enumerate(P)]
    print('==', name, 'pairs on Z_8505:', P, ' pairs on Z_93555:', Q, flush=True)
    pieces22.analyse(93555, sorted(Q + Q))
