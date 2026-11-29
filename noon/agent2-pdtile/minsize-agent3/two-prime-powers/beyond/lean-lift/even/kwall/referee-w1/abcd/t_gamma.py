"""Theorem 5, shape (gamma) aimed, levels j = 1, 2 of 5 and i = 1, 2 of 3: six elements built in the shape as worded
(x must be 1/32), and the same with one element of the pair or one single element moved (x = 1/32 iff a shape holds:
checked through the recogniser of t_single.py, rebuilt here)."""
import sys, random, numpy as np
sys.argv = ['t_gamma.py', 'rnd', sys.argv[1], '6', '0', '0']
src = open('t_single.py').read().split("if mode == 'exh':")[0]
exec(src)
random.seed(77 + M)
def crt3(r3, r5):
    return next(v for v in range(M) if v % P3 == r3 % P3 and v % 5 ** v5 == r5 % 5 ** v5 and v % (M0 // 5 ** v5) == 0)
Bs = []; lab = []
for _ in range(600):
    j = random.randrange(1, v5 + 1); i = random.randrange(1, a + 1)
    base5 = random.randrange(5 ** (j - 1)); cls = random.sample(range(5), 5)
    def r5(k): return base5 + 5 ** (j - 1) * cls[k] + 5 ** j * random.randrange(5 ** (v5 - j))
    s3 = random.randrange(3 ** i); lift = lambda: 3 ** i * random.randrange(P3 // 3 ** i)
    B = [crt3(s3 + lift(), r5(k)) for k in range(1, 5)] + [crt3(s3 + 3 ** (i - 1) + lift(), r5(0)), crt3(s3 + 2 * 3 ** (i - 1) + lift(), r5(0))]
    Bs.append(B); lab.append('built (j=%d, i=%d)' % (j, i))
    C = list(B); C[random.randrange(6)] = random.randrange(M); Bs.append(C); lab.append('one element moved')
Bs = np.array(Bs); o = check(Bs, 'aimed gamma')
al, be, ga = shapes6(Bs)
from collections import Counter as Cn
built = np.array([l.startswith('built') for l in lab])
print('Z_%d: built in shape (gamma): %d, by levels %s; of them x = 1/32: %d, recognised as gamma: %d' % (M, built.sum(), dict(Cn(l for l in lab if l.startswith('built'))), int((o['x'][built] == 2).sum()), int(ga[built].sum())))
print('   one element moved: %d; x = 1/32 in %d, x = 0 in %d; recognised (alpha, beta, gamma): %d, %d, %d' % ((~built).sum(), int((o['x'][~built] == 2).sum()), int((o['x'][~built] == 0).sum()), int(al[~built].sum()), int(be[~built].sum()), int(ga[~built].sum())))
print('   failures:', sum(v for k, v in stat.items() if k.startswith('FAIL')), fails[:3])
