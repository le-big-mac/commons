# List II B with the referee's counter: heavy pair, seven single elements of 7 and two outside, on Z_735 = 3*5*49.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
t0 = time.time(); I = range(9); n = 735
r3 = []
for D in itertools.combinations(I, 2):
    v = [0]*9; v[D[0]] = 1; v[D[1]] = 2; r3.append(v)
r5 = []
for Q in itertools.combinations(I, 4):
    v = [0]*9
    for t, e in enumerate(Q): v[e] = t+1
    r5.append(v)
POS = {'same subclass': (1, 1), 'same group, two subclasses': (1, 8), 'two groups': (1, 2)}
m3 = 490; m5 = 441; m49 = 540     # 490 = 1 mod 3, 0 mod 245; 441 = 1 mod 5, 0 mod 147; 540 = 1 mod 49, 0 mod 15
assert m3 % 3 == 1 and m3 % 245 == 0 and m5 % 5 == 1 and m5 % 147 == 0 and m49 % 49 == 1 and m49 % 15 == 0
r3 = np.array(r3); r5 = np.array(r5)
for name, (pf, pf2) in POS.items():
    stats = new_stats(); dist = Counter()
    r49 = []
    for F in itertools.combinations(I, 2):
        v = [0]*9; t = 0
        for e in I:
            if e == F[0]: v[e] = pf
            elif e == F[1]: v[e] = pf2
            else: v[e] = 7*t; t += 1
        r49.append(v)
    r49 = np.array(r49)
    for a in range(len(r3)):
        for b0 in range(0, len(r5), 9):
            blk = r5[b0:b0+9]
            Bs = (r3[a][None, None, :]*m3 + blk[:, None, :]*m5 + r49[None, :, :]*m49) % n
            Bs = Bs.reshape(-1, 9)
            res = bad_by_div(Bs, n)
            u = np.zeros_like(res[1])
            for d in res: u |= res[d]
            for v, c2 in zip(*np.unique(2*u.sum(axis=1), return_counts=True)): dist[int(v)] += int(c2)
            if a % 6 == 0 and b0 % 27 == 0:      # the full check of all statements on a part of them
                for idx in range(len(Bs)): check([int(x) for x in Bs[idx]], n, {d: res[d][idx] for d in res}, stats)
    print('position of the two outside elements:', name, '; configurations:', sum(dist.values()), '; numbers of bad signings:', sorted(dist.items()),
          '; all statements checked on', stats['n'], 'of them;', round(time.time()-t0), 's', flush=True)
