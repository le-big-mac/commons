import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
o = analyze(3, [(1, 1)] * 4 + [(2, 1)] * 4, 'fours'); print('fours on Z_3: K_same =', o['K'], 'FAILS', len(FAILS))
