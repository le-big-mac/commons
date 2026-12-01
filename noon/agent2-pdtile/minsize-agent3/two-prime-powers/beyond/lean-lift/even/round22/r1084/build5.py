"""R1084: a multiset of eleven pairs on Z_8505 (an argument) put on Z_93555 with its pairs in eleven different classes
modulo 11, as build3.py does for (a) and (b); counted exactly by the planner's pieces22.analyse (counter exactn.py).
usage: build5.py label b1,...,b11"""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round22/plan')
import pieces22
label = sys.argv[1]; P = [int(x) for x in sys.argv[2].split(',')]
Q = [next(x for x in range(p, 93555, 8505) if x % 11 == i) for i, p in enumerate(P)]
print('==', label, 'pairs on Z_8505:', P, ' pairs on Z_93555:', Q, flush=True)
pieces22.analyse(93555, sorted(Q + Q))
