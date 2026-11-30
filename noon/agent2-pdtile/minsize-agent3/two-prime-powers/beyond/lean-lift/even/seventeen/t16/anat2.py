from t16lib import *
import numpy as np
B = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]; n = 945
r = analyse(B, n); A, s, bm, N, II, III = r['masks']; F0 = s == 0
cls = {t: [i for i, b in enumerate(B) if b % 3 == t] for t in range(3)}
print({t: [B[i] for i in c] for t, c in cls.items()})
print('mod 5:', {t: [B[i] % 5 for i in c] for t, c in cls.items()}); print('mod 7:', {t: [B[i] % 7 for i in c] for t, c in cls.items()})
print('mod 9:', {t: [B[i] % 9 for i in c] for t, c in cls.items()}); print('mod 27:', {t: [B[i] % 27 for i in c] for t, c in cls.items()})
sums = np.stack([A[:, cls[t]].sum(axis=1) for t in range(3)], axis=1)
eq = (sums[:, 0] == sums[:, 1]) & (sums[:, 1] == sums[:, 2])
S = II & ~F0 & ~N & ~eq
for k in np.nonzero(S)[0]:
    print('signs', A[k].astype(int).tolist(), 'class sums', sums[k].astype(int).tolist(), 'bad at', [d for d in sorted(bm) if bm[d][k]])
