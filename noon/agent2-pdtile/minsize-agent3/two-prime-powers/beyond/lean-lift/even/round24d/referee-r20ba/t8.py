"""Statement 5 (c) (and (a), (b)) on multisets U of twenty-two elements alone: one group of 5 with the sizes
(5,5,4,4,4), (6,5,4,4,3), (6,6,4,3,3) (and the two even lists), random or laid for the signings of the kinds Li and Lh.
Every such U lies in a multiset of twenty-four with the sizes (6,6,4,4,4).  usage: t8.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
LISTS = [(5, 5, 4, 4, 4), (6, 5, 4, 4, 3), (6, 6, 4, 3, 3), (6, 6, 4, 4, 2), (6, 4, 4, 4, 4)]
cnt = 0
stats = {}
while time.time() - t0 < secs:
    u = LISTS[cnt % 3] if cnt % 8 else LISTS[3 + (cnt // 8) % 2]
    mode = ['rand', 'li', 'li', 'host', 'li49'][int(rng.integers(5))]
    with11 = bool(rng.integers(3) == 0)
    a5 = 2 if mode == 'host' or rng.integers(3) == 0 else 1
    b7 = 2 if mode == 'li49' else 1
    lab5 = [k for k, s in enumerate(u) for _ in range(s)]
    perm7 = [int(x) for x in rng.permutation(7)]
    r7 = [int(rng.integers(7 ** b7)) for _ in range(22)]
    if mode in ('li', 'li49') and u in LISTS[:3]:
        pos = {k: [j for j in range(22) if lab5[j] == k] for k in range(5)}
        var = int(rng.integers(2))
        if u == (5, 5, 4, 4, 4) and var == 0:      # sums (5,5,-2,-2,-2)
            lay = [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4]] + [[5, 6, r, r] for r in rng.integers(7, size=3)]
        elif u == (5, 5, 4, 4, 4):                 # sums (3,3,-4,-4,-4)
            lay = [[4, 5, 6, a, a] for a in rng.integers(7, size=2)] + [[0, 1, 2, 3]] * 3
        elif u == (6, 5, 4, 4, 3):                 # sums (4,-3,4,4,-3)
            b, a = int(rng.integers(7)), int(rng.integers(7))
            lay = [[0, 1, 2, 3, b, b], [a, a, 4, 5, 6], [0, 1, 2, 3], [0, 1, 2, 3], [4, 5, 6]]
        else:                                      # (6,6,4,3,3): sums (4,4,4,-3,-3)
            lay = [[0, 1, 2, 3, int(b), int(b)] for b in rng.integers(7, size=2)] + [[0, 1, 2, 3], [4, 5, 6], [4, 5, 6]]
        for k in range(5):
            for j, v in zip(pos[k], rng.permutation(lay[k])):
                r7[j] = perm7[int(v)] + (7 * int(rng.integers(7)) if b7 == 2 else 0)
    perm5 = [int(x) for x in rng.permutation(5)]
    r5 = [perm5[l] for l in lab5]
    if a5 == 2:
        for k in range(5):
            mem = [j for j in range(22) if lab5[j] == k]
            if mode == 'host' and len(mem) == 5:
                for j, dg in zip(mem, rng.permutation(5)):
                    r5[j] += 5 * int(dg)
            elif mode == 'host':
                dg = int(rng.integers(5))
                for j in mem:
                    r5[j] += 5 * dg
            else:
                for j in mem:
                    r5[j] += 5 * int(rng.integers(5))
    mods = [5 ** a5, 7 ** b7]; res = [r5, r7]
    if with11:
        mods.append(11); res.append([int(rng.integers(11)) for _ in range(22)])
    n = int(np.prod(mods))
    U = [rc.crt([x[j] for x in res], mods) for j in range(22)]
    o = rf.check5(U, n, 1)
    cnt += 1
    s = stats.setdefault(o['u'], dict(n=0, Np=0, A=0, NmA=0))
    s['n'] += 1; s['Np'] = max(s['Np'], o['Np']); s['A'] = max(s['A'], o['A']); s['NmA'] = max(s['NmA'], o.get('NminusA', 0))
    print('%s %s n=%d | N\'=%d A=%d N\' minus A=%s | U=%s' % (o['u'], mode, n, o['Np'], o['A'], o.get('NminusA', '-'), U), flush=True)
for u, s in sorted(stats.items()):
    print('SUMMARY %s: multisets %d; largest |N\'(U)| %d; largest |A(U)| %d; largest |N\'(U) minus A(U)| %d (Li + Lh = %s)' % (
        u, s['n'], s['Np'], s['A'], s['NmA'], sum(rf.Li_Lh(u)) if any(x % 2 for x in u) else '-'))
print('ALL ASSERTIONS HELD (Statement 5 (a), (b), (c)) on %d multisets of twenty-two elements; %.0f s' % (cnt, time.time() - t0))
