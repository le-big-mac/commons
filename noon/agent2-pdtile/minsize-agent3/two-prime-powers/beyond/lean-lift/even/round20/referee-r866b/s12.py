# Third look: Remark S1 on multisets of my own building: one full group (12,2,2,2,2) at a level of 5, both unions large.
# T_Y, T_Z, S' from the definition (pieces20.py); every earlier assertion of t20.py runs as well.
# usage: s12.py SEED SECONDS
import sys, time, random
seed = int(sys.argv[1]); secs = float(sys.argv[2])
sys.argv = ['t20.py', str(seed), '0', 'none']
src = open('t20.py').read().split("MODL = [")[0]
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse, crt, mutate = ns['analyse'], ns['crt'], ns['mutate']
import pieces20
random.seed(seed)
T0 = time.time()
st = dict(n=0, s12_both=0, s12_both_nYZ_pos=0, s12_both_nYZ_8=0, s12_both_constants=0, s12_other=0, max_Sp=0, max_Np=0, max_SpNp=0, max_total=0, max_Sp_all=0)
spvals = {}
nyzvals = {}


def col5(q):
    """residues modulo q (5 or 25): X the four classes of two, Y and Z in the fifth class"""
    cl = random.sample(range(5), 5)
    c0 = cl[0]
    X = []
    for c in cl[1:]:
        if q == 5:
            X += [c, c]
        else:
            a = random.randrange(5)
            b = a if random.random() < 0.6 else random.randrange(5)
            X += [c + 5 * a, c + 5 * b]
    if q == 5:
        YZ = [c0] * 12
    else:
        r = random.random()
        lifts = random.sample(range(5), 5)
        if r < 0.45:
            sizes = random.choice([(4, 2, 2, 2, 2), (4, 2, 2, 2, 2), (4, 4, 2, 2, 0), (6, 2, 2, 2, 0), (2, 2, 2, 2, 4), (3, 3, 2, 2, 2), (8, 1, 1, 1, 1), (12, 0, 0, 0, 0)])
            YZ = []
            for l, s in zip(lifts, sizes):
                YZ += [c0 + 5 * l] * s
        elif r < 0.7:
            YZ = [c0 + 5 * lifts[0]] * 12
        else:
            YZ = [c0 + 5 * random.randrange(5) for _ in range(12)]
        rr = random.random()
        if rr < 0.5:
            random.shuffle(YZ)
        elif rr < 0.75:
            # pairs kept together inside Y and inside Z where possible
            YZ = YZ[0::2] + YZ[1::2]
    random.shuffle(X)
    return X + YZ[:6] + YZ[6:]


def colq(q):
    p = [pp for pp in (7, 11, 13) if q % pp == 0][0]
    r = random.random()
    if p == 7 and r < 0.5:
        cl = random.sample(range(7), 7)
        lift = lambda c: c + 7 * random.randrange(q // 7)
        X = []
        for c in cl[:4]:
            v = lift(c); X += [v, v]
        Y = []
        Z = []
        for c in cl[4:]:
            v = lift(c); Y += [v, v]
            v2 = v if random.random() < 0.7 else lift(c); Z += [v2, v2]
        random.shuffle(X); random.shuffle(Y); random.shuffle(Z)
        return X + Y + Z
    if r < 0.7:
        return [random.randrange(q)] * 20
    pool = random.sample(range(q), random.randrange(2, min(q, 8)))
    col = []
    for part in (8, 6, 6):
        for _ in range(part // 2):
            v = random.choice(pool)
            col += [v, v] if random.random() < 0.7 else [v, random.choice(pool)]
    return col


def build():
    m5 = random.choice([5, 25, 25, 25])
    extra = random.choice([[], [7], [7], [7], [49], [11], [13], [7, 11]])
    m3 = random.choice([3, 3, 9])
    mods = [m3, m5] + extra
    cols = [col5(m5)] + [colq(q) for q in extra]
    if m3 == 3:
        c3 = [0] * 8 + [1] * 6 + [2] * 6
    else:
        c3 = [3 * random.randrange(3) for _ in range(8)] + [1 + 3 * random.randrange(3) for _ in range(6)] + [2 + 3 * random.randrange(3) for _ in range(6)]
    n = 1
    for m in mods:
        n *= m
    return [crt([c3[t]] + [c[t] for c in cols], mods) for t in range(20)], n, mods


def look(B, n):
    o = analyse(B, n)
    st['n'] += 1
    st['max_Sp_all'] = max(st['max_Sp_all'], o['Sp'])
    assert o['Sp'] <= 452, ('Remark S1: |S\'| above 452', B, n, o['Sp'])
    is12 = 's' in o and sorted(o['s']) == [2, 2, 2, 2, 12]
    if o['kind'].startswith('c') and is12:
        assert o['TY'] == 0 and o['TZ'] == 0, ('Remark S1: T_Y or T_Z not empty', B, n, o['TY'], o['TZ'])
        assert o['Sp'] == o['TX'] <= 452
        st['s12_both'] += 1
        st['s12_both_nYZ_pos'] += int(o['nYZ'] > 0)
        st['s12_both_nYZ_8'] += int(o['nYZ'] == 8)
        st['s12_both_constants'] += int(o['nXY'] == 32 and o['nXZ'] == 32)
        spvals[o['Sp']] = spvals.get(o['Sp'], 0) + 1
        nyzvals[o['nYZ']] = nyzvals.get(o['nYZ'], 0) + 1
        st['max_Sp'] = max(st['max_Sp'], o['Sp']); st['max_Np'] = max(st['max_Np'], o['Np'])
        st['max_SpNp'] = max(st['max_SpNp'], o['Sp'] + o['Np']); st['max_total'] = max(st['max_total'], o['total'])
        assert o['Np'] <= 1840, ('Remark R2 as used fails', B, n, o['Np'])
    else:
        st['s12_other'] += 1
    return o


while time.time() - T0 < secs:
    B, n, mods = build()
    look(B, n)
    for step in range(6):
        if time.time() - T0 > secs:
            break
        B2 = mutate(B, n, mods)
        try:
            pieces20.reorder(B2, n)
        except AssertionError:
            continue
        look(B2, n)
        if random.random() < 0.5:
            B = B2
print('s12 seed', seed, 'seconds', round(time.time() - T0))
for k, v in st.items():
    print(k, v)
print('values of |S\'| among the (12,2,2,2,2) multisets with both unions large:', dict(sorted(spvals.items())))
print('values of n_YZ among them:', dict(sorted(nyzvals.items())))
