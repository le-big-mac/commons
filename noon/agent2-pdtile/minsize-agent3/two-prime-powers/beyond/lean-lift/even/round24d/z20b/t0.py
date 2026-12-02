import time, sys
from lib3 import *
t = time.time()
C = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]; n = 14175
r = study(C, n)
print('Fact 8 (a) of Z20: |Z| =', int(r['Z'].sum()), 'j1 =', r['j1'], 'classes', [len(k) for k in r['K']], '|Y| =', len(r['Y']), 'E in Z', r['E'], 'E all', r['Eall'], '|Z_III| =', int((r['ZIII']).sum()), 'seconds', round(time.time() - t, 1))
