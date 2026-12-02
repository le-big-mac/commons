import time, numpy as np
from cnt24 import *
n = 1785
B = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394]
for d in (1, 3, 5, 105, 1785):
    t = time.time(); b = badset(B, d); t1 = time.time() - t
    G = gmat([x % d for x in B], d)
    t = time.time(); SL = signs(12) @ G[:12]; SR = signs(12) @ G[12:]; t2 = time.time() - t
    X = np.ascontiguousarray(np.vstack([SL, -SR]).astype(np.int16))
    t = time.time(); u = np.unique(X, axis=0, return_inverse=True); t3 = time.time() - t
    print(d, len(b), G.shape, round(t1, 3), round(t2, 3), round(t3, 3))
