import time, sys
from core17 import *
B = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
n = 255255
t = time.time(); r = analyse(B, n); print('brief multiset: bad =', cnt(r['bad']), 'N =', cnt(r['N']), {q: cnt(v) for q, v in r['Nq'].items()}, 'split', r['split'], 'time %.1f' % (time.time() - t))
for q, big in ((5, 13), (7, 11), (11, 7), (13, 5)):
    h = heavy(B, n, q, big); print(q, h)
print('17:', structure(B, n, 17), 'u:', r['parts'])
