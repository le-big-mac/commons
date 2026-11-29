from lib13 import *
import time, sys
sys.path.insert(0, '/home/agent3/signspicture')
B = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
t = time.time(); bv = badvecs(B, 15015); print('time', time.time() - t)
tot = np.zeros(4096, bool)
for d, v in bv.items():
    if v.any(): print(d, 2 * int(v.sum()))
    tot |= v
print('total', 2 * int(tot.sum()))
import eng
for B, n in (([0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155), ([0,0,0,1,2,3,39,75,90], 105), ([3, 168, 15, 117, 123, 51, 213, 213, 69], 315), ([2,9,15,18,20,21,22,31,33,39], 45)):
    bv = badvecs(B, n); tot = np.zeros(1 << (len(B) - 1), bool)
    for v in bv.values(): tot |= v
    cnt, r = eng.values(B, n)
    print(n, 2 * int(tot.sum()), cnt.get(0, 0))
