# Y(C) for classes of sixteen with 3-split (6,6,4) on Z_75, Z_225, Z_375, Z_525: the list at 5 fixed by construction
# (lists that meet the clause of Lemma III16 (b), lists that miss it), the 3-classes dealt at random over the elements,
# second digits of 5 spread or random.  Y(C) = the signings of Z(C) with unequal class sums and a witness at the split level.
import sys, random, time
import numpy as np
import refcnt as rc, rowlib as rl
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_z16b-%d.out' % seed, 'w')
MEET = [(4,4,4,4), (6,6,4), (6,6,2,2), (6,4,4,2), (6,5,4,1), (6,5,3,2), (5,5,4,2), (5,5,3,3), (5,4,4,3), (6,6,3,1), (6,4,3,3), (5,5,5,1)[:0] or (6,5,5)[:0] or (6,6,4)]
MISS = [(4,3,3,3,3), (4,4,4,3,1), (6,6,2,1,1), (5,5,2,2,2), (6,4,2,2,2), (4,4,4,2,2), (5,4,3,2,2), (7,7,2), (7,7,1,1), (7,5,4), (6,5,5), (5,5,5,1), (7,6,3), (8,4,4), (7,4,4,1)]
sg = rc.signs(16); cc = np.arange(65536)
def yz(C, n):
    Zt, T = rl.zc_table(C, n, 8)
    j1, cl = rc.split3(C, n)
    sums = [sg[:, v].sum(axis=1) for v in cl.values()]
    uneq = ~((sums[0] == sums[1]) & (sums[1] == sums[2]))
    W = np.zeros(65536, dtype=bool)
    for e in rc.divisors(n):
        if e % 3 == 0 or n % (3 ** j1 * e): continue
        NE = np.zeros((256, 256), dtype=bool)
        for g in rc.divisors(e): NE |= T[g]
        X = T[3 ** j1 * e] & ~NE
        W |= X[cc & 255, cc >> 8]
    return int(Zt.sum()), int((W & uneq).sum())
t0 = time.time(); st = {}
it = 0
while time.time() - t0 < budget:
    it += 1
    kind, LL = (('meets', MEET) if it % 2 else ('misses', MISS))
    sizes = random.choice(LL)
    n5 = random.choice([25, 25, 125]); q7 = random.choice([1, 1, 7]); n3 = random.choice([3, 3, 9])
    cls = random.sample(range(5), len(sizes))
    r5 = []
    for c, s in zip(cls, sizes):
        mode = random.choice(['spread', 'rand', 'one'])
        off = random.randrange(5)
        for j in range(s):
            d = (j + off) % 5 if mode == 'spread' else (random.randrange(5) if mode == 'rand' else 0)
            d2 = random.randrange(5) if n5 == 125 else 0
            r5.append(c + 5 * d + 25 * d2)
    three = [0] * 6 + [1] * 6 + [2] * 4; random.shuffle(three)
    mods = [n3, n5] + ([7] if q7 == 7 else [])
    C = []
    for k in range(16):
        rs = [three[k] + (3 * random.randrange(3) if n3 == 9 else 0), r5[k]] + ([random.randrange(7)] if q7 == 7 else [])
        C.append(rc.crt(rs, mods))
    n = 1
    for m in mods: n *= m
    okb, ib, szb = rl.clause_b(C, n)
    j1, c3 = rl.three_split_sizes(C, n)
    assert c3 == (6, 6, 4)
    z, y = yz(C, n)
    assert z <= 2226
    if okb: assert y == 0 and z <= 2208, ('Lemma III16 (b) FAILS', C, n, z, y)
    s_ = st.setdefault((kind, okb), {'n': 0, 'Ypos': 0, 'maxY': 0, 'maxZ': 0, 'ex': None, 'lists': {}})
    s_['n'] += 1; s_['Ypos'] += int(y > 0); s_['maxZ'] = max(s_['maxZ'], z)
    if y > s_['maxY']: s_['maxY'] = y; s_['ex'] = (n, sorted(C), szb)
    if y > 0: s_['lists'][szb] = max(s_['lists'].get(szb, 0), y)
    out.write('%s clause=%s n=%d C=%s list5=%s |Z|=%d |Y|=%d\n' % (kind, okb, n, sorted(C), szb, z, y))
for k, v in sorted(st.items()):
    print('built as', k[0], '; clause holds:', k[1], '| classes', v['n'], '| with Y not empty:', v['Ypos'], '| largest |Y|', v['maxY'], '| largest |Z|', v['maxZ'], '| lists at 5 with Y not empty (largest |Y|):', sorted(v['lists'].items()), '| e.g.', v['ex'])
print('seconds', round(time.time() - t0, 1))
