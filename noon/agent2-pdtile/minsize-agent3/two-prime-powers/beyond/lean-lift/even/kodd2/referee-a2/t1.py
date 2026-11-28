import time, sys
from rlib import *
# timing and a larger known value: the 22-element family on Z_1155
fam = [385, 770] + [231*t for t in range(1,5)] + [165*t for t in range(1,7)] + [105*t for t in range(1,11)]
t=time.time(); k = K_other(fam, 1155); print('22 on Z_1155:', k, 'known 86549/131072', time.time()-t, 's')
# 7*(twelve) on Z_735 and a random lift
fam105 = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
t=time.time(); r = analyse_S11([7*x for x in fam105], 735); print('7*twelve on Z_735', r['K'], r['boundB'], r['R'], r['single'], time.time()-t)
r = analyse_S11([5*x for x in fam105], 525); print('5*twelve on Z_525', r['K'], r['boundB'], r['R'], r['single'])
r = analyse_S11([35*x for x in fam105], 3675); print('35*twelve on Z_3675', r['K'], r['boundB'], r['R'], r['single'])
