# Referee's test of Lemma C18 and Lemma N18 on built multisets of eighteen elements on moduli prime to 3.
# Exact counts from the definition (rc.py).  Usage: tst.py SEED SECONDS
import sys, time, random
import numpy as np
from rc import bad_at, signs, structure, divisors, factor, live_levels, all_live, crt
from tabs import tool1, table5, parts_exact

seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed)
S, zero = signs(18); nz = ~zero
HEAVY = {(4, 4, 4, 4, 2): (512, 544), (6, 4, 4, 2, 2): (480, 512), (6, 6, 2, 2, 2): (450, 482), (8, 4, 2, 2, 2): (448, 480), (10, 2, 2, 2, 2): (420, 484)}
T5 = table5(18)
MID = [(gs, R) for v, gs, R in T5 if 168 < v <= 256]
LOW = [(gs, R) for v, gs, R in T5 if 140 < v <= 168]*3 + [(gs, R) for v, gs, R in T5 if v <= 140]
T7 = [(12,1,1,1,1,1,1), (9,4,1,1,1,1,1), (10,3,1,1,1,1,1), (7,6,1,1,1,1,1), (7,4,3,1,1,1,1), (8,5,1,1,1,1,1), (5,5,4,1,1,1,1),
      (8,3,3,1,1,1,1), (6,5,3,1,1,1,1), (5,4,3,3,1,1,1), (6,3,3,3,1,1,1), (4,3,3,3,3,1,1), (11,2,1,1,1,1,1), (6,6,2,1,1,1,1)]
E7 = [(4,4,2,2,2,2,2), (6,2,2,2,2,2,2), (5,3,2,2,2,2,2), (4,3,3,2,2,2,2), (3,3,3,3,2,2,2), (4,4,4,2,2,1,1), (6,4,2,2,2,1,1)]

def rpart(k, maxparts):
    # a random partition of k into at most maxparts parts
    while True:
        p = []; left = k
        while left and len(p) < maxparts:
            a = rng.randint(1, left); p.append(a); left -= a
        if left == 0: return sorted(p, reverse=True)

def deeper(idx, level, dig, maxlev):
    # split the class idx (elements with equal digits so far) at the levels level..maxlev of 5
    r = len(idx)
    if level > maxlev or r < 2 or rng.random() < 0.3: return
    opts = []
    if r == 10: opts += [[5, 5], [2]*5, [6, 1, 1, 1, 1], [2]*5, [6, 1, 1, 1, 1], [5, 5]]
    if r == 5: opts += [[1]*5]*3
    if r == 6: opts += [[2, 1, 1, 1, 1], [2, 2, 2], [5, 1], [3, 3]]
    if r == 8: opts += [[4, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1][:5], [2, 2, 2, 1, 1], [2, 2, 2, 2], [5, 3]]
    opts.append(rpart(r, 5))
    p = rng.choice(opts)
    if sum(p) != r: p = rpart(r, 5)
    idx = idx[:]; rng.shuffle(idx); ds = rng.sample(range(5), len(p)); pos = 0
    for a, d in zip(p, ds):
        sub = idx[pos:pos+a]; pos += a
        for e in sub: dig[e][level-1] = d
        deeper(sub, level+1, dig, maxlev)

def tree_from_groups(groups, Rparts, maxlev, top_level):
    # groups: list of size tuples (full groups at level top_level); Rparts: list of lists (subclass sizes of groups that are not full)
    dig = [[0]*maxlev for _ in range(18)]
    idx = list(range(18)); rng.shuffle(idx); pos = 0
    ngr = len(groups)+len(Rparts)
    if top_level == 1: assert ngr == 1
    gd = rng.sample(range(5), ngr) if top_level > 1 else [0]
    for g, d0 in zip(list(groups)+list(Rparts), gd):
        ds = rng.sample(range(5), len(g))
        for a, d in zip(g, ds):
            sub = idx[pos:pos+a]; pos += a
            for e in sub:
                if top_level > 1: dig[e][top_level-2] = d0
                dig[e][top_level-1] = d
            deeper(sub, top_level+1, dig, maxlev)
    assert pos == 18
    return dig

def rsplit_R(R):
    if R == 0: return []
    c = rng.random()
    if R == 2: return [[2]] if c < 0.8 else [[1, 1]]
    if R == 4: return rng.choice([[[4]], [[2, 2]], [[2], [2]], [[4]], [[3, 1]]])
    if R == 6: return rng.choice([[[6]], [[4, 2]], [[2, 2, 2]], [[4], [2]], [[6]]])
    return rng.choice([[[R]], [[R-2, 2]], [[R//2, R-R//2]]])

def build():
    """returns (B, n, kind)"""
    kind = rng.choice(['low', 'low', 'low', 'mid', 'heavy1', 'rand5'])
    maxlev = rng.choice([1, 2, 2, 3])
    r7 = [0]*18; r11 = [0]*18; r13 = [0]*18; r17 = [0]*18; use7 = use11 = use13 = use17 = False; a7 = 1
    if kind == 'heavy1':
        s = rng.choice(list(HEAVY)); maxlev = max(maxlev, rng.choice([1, 2, 3])); dig = tree_from_groups([s], [], maxlev, 1)
    elif kind == 'heavy2':
        s = rng.choice(list(HEAVY)); maxlev = max(maxlev, 2); dig = tree_from_groups([s], [], maxlev, 2)
    elif kind in ('mid', 'low'):
        gs, R = rng.choice(MID if kind == 'mid' else LOW); maxlev = max(maxlev, 2)
        dig = tree_from_groups(list(gs), rsplit_R(R), maxlev, 2)
    elif kind == 'tprime':
        # (10,2,2,2,2) at level 1; the class of ten is (6,1,1,1,1) at level 2 (or two (1^5) at level 3, or (2^5));
        # residues modulo 7 made for the signings of T': the six get six different residues, everything else one residue
        maxlev = rng.choice([2, 3]); dig = [[0]*maxlev for _ in range(18)]
        idx = list(range(18)); rng.shuffle(idx); ten = idx[:10]
        for j in range(4):
            for e in idx[10+2*j:12+2*j]: dig[e][0] = j+1
        var = rng.choice(['61111', '61111', '61111', '55', '22222'])
        if var == '61111':
            lev = rng.randint(2, maxlev)
            for j, e in enumerate(ten[6:]): dig[e][lev-1] = j+1
            if lev < maxlev and rng.random() < 0.5: deeper(ten[:6], lev+1, dig, maxlev)
            for j, e in enumerate(ten[:6]): r7[e] = j+1
            use7 = True
            if rng.random() < 0.3:
                for e in range(18): r7[e] = rng.randrange(7) if rng.random() < 0.15 else r7[e]
        else:
            deeper_fixed = [5, 5] if var == '55' else [2]*5
            pos = 0
            for d, a in enumerate(deeper_fixed):
                for e in ten[pos:pos+a]: dig[e][1] = d
                if var == '55' and maxlev >= 3:
                    for j, e in enumerate(ten[pos:pos+a]): dig[e][2] = j
                pos += a
            use7 = rng.random() < 0.7
            if use7:
                pat = rng.choice(E7[:2]); cls = [c for c, a in enumerate(pat) for _ in range(a)]
                if rng.random() < 0.5: rng.shuffle(cls)
                order = sorted(range(18), key=lambda e: dig[e])
                for e, c in zip(order, cls): r7[e] = c
    elif kind == 'rand5':
        dig = [[0]*maxlev for _ in range(18)]; deeper(list(range(18)), 1, dig, maxlev)
    elif kind == 'seven':
        # a full group of 7 with single elements; the single elements have one residue at 5; each larger subclass T gets
        # residues at 5 from a random partition
        pat = rng.choice(T7); maxlev = rng.choice([1, 1, 2]); dig = [[0]*maxlev for _ in range(18)]
        idx = list(range(18)); rng.shuffle(idx); pos = 0; use7 = True
        for c, a in enumerate(pat):
            sub = idx[pos:pos+a]; pos += a
            for e in sub: r7[e] = c
            if a >= 2:
                p = rpart(a+1, 5) if rng.random() < 0.5 else rng.choice([q for q in [list(x) for k in range(1, 6) for x in parts_exact(a+1, k)] if len({y % 2 for y in q}) == 1] or [[a+1]])
                # the single element sits in a random part: that part has residue 0 at 5
                j0 = rng.randrange(len(p)); p = p[:]; p[j0] -= 1
                ds = [0 if j == j0 else None for j in range(len(p))]; free = rng.sample(range(1, 5), len(p)-1) if len(p) > 1 else []
                fi = 0
                for j in range(len(p)):
                    if ds[j] is None: ds[j] = free[fi]; fi += 1
                q = 0
                for j, a2 in enumerate(p):
                    for e in sub[q:q+a2]: dig[e][0] = ds[j]
                    if maxlev > 1 and rng.random() < 0.3: deeper(sub[q:q+a2], 2, dig, maxlev)
                    q += a2
        if rng.random() < 0.25:
            # perturb: a random 5-tree instead
            dig = [[0]*maxlev for _ in range(18)]; deeper(list(range(18)), 1, dig, maxlev)
    elif kind == 'eleven':
        pat = rng.choice([(8,)+(1,)*10, (6, 3)+(1,)*9, (5, 4)+(1,)*9, (4, 3, 3)+(1,)*8, (6,)+(1,)*10+(2,), (1,)*11+(7,), (7,)+(1,)*10+(1,)])
        maxlev = 1; dig = [[0] for _ in range(18)]; idx = list(range(18)); rng.shuffle(idx); pos = 0; use11 = True; use7 = True
        for c, a in enumerate(pat):
            sub = idx[pos:pos+a]; pos += a
            for e in sub: r11[e] = min(c, 10) if c < 11 else 0
            if c >= 11:
                for e in sub: r11[e] = 0   # a second element or more in class 0: makes the group other than planned; kept as a variation
            if a >= 2:
                m7 = rng.choice(['17', '3111111', 'same', 'rand'])
                for j, e in enumerate(sub):
                    r7[e] = {'17': (j+1) % 7, '3111111': max(0, j-1) % 7, 'same': 0, 'rand': rng.randrange(7)}[m7]
                m5 = rng.choice(['same', '5ones', 'rand', 'same'])
                for j, e in enumerate(sub):
                    dig[e][0] = {'same': 0, '5ones': max(0, j-3) % 5, 'rand': rng.randrange(5)}[m5]
        use5 = True
    elif kind == 'thirteen':
        pat = rng.choice([(6,)+(1,)*12, (4, 3)+(1,)*11, (4,)+(1,)*12+(2,), (1,)*13+(5,)])
        maxlev = 1; dig = [[0] for _ in range(18)]; idx = list(range(18)); rng.shuffle(idx); pos = 0; use13 = True; use7 = True
        for c, a in enumerate(pat):
            sub = idx[pos:pos+a]; pos += a
            for e in sub: r13[e] = c if c < 13 else 0
            if a >= 2:
                m7 = rng.choice(['17', 'same', 'rand'])
                for j, e in enumerate(sub): r7[e] = {'17': (j+1) % 7, 'same': 0, 'rand': rng.randrange(7)}[m7]
                m5 = rng.choice(['same', '5ones', 'rand', 'same'])
                for j, e in enumerate(sub): dig[e][0] = {'same': 0, '5ones': (j+1) % 5, 'rand': rng.randrange(5)}[m5]
        if rng.random() < 0.3: use11 = True; r11 = [0]*18
    else:
        maxlev = 1; dig = [[rng.randrange(5)] for _ in range(18)]; use17 = True
        pat = rng.choice([(2,)+(1,)*16, (1,)*17+(1,)]); idx = list(range(18)); rng.shuffle(idx); pos = 0
        for c, a in enumerate(pat):
            for e in idx[pos:pos+a]: r17[e] = c % 17
            pos += a
    # residues modulo 7 for the kinds that have none yet
    if kind in ('heavy1', 'heavy2', 'mid', 'low', 'rand5'):
        c = rng.random()
        if c < 0.2: use7 = False
        else:
            use7 = True
            leaves = {}
            for e in range(18): leaves.setdefault(tuple(dig[e]), []).append(e)
            if c < 0.45:
                pat = rng.choice(E7); cls = [k for k, a in enumerate(pat) for _ in range(a)]
                order = sorted(range(18), key=lambda e: (dig[e], rng.random()))
                if rng.random() < 0.3: rng.shuffle(order)
                for e, k in zip(order, cls): r7[e] = k
            elif c < 0.65:
                for lf, es in leaves.items():
                    k = rng.randrange(7)
                    for e in es: r7[e] = k
            elif c < 0.85:
                # one set of six or seven elements with different residues, the others one residue
                cls = {}
                for e in range(18): cls.setdefault(tuple(dig[e][:rng.randint(1, maxlev)]), []).append(e)
                big = [v for v in cls.values() if len(v) >= 6]
                es = rng.choice(big)[:] if big else list(range(18))
                rng.shuffle(es)
                for j, e in enumerate(es[:rng.choice([6, 6, 7])]): r7[e] = (j+1) % 7
            else:
                for e in range(18): r7[e] = rng.randrange(7)
        if rng.random() < 0.1:
            use11 = True; r11 = [rng.randrange(11) for _ in range(18)]
    mods = [5**maxlev]; res = [[sum(d*5**j for j, d in enumerate(dg)) for dg in dig]]
    if use7: mods.append(7); res.append(r7)
    if use11: mods.append(11); res.append(r11)
    if use13: mods.append(13); res.append(r13)
    if use17: mods.append(17); res.append(r17)
    n = 1
    for m in mods: n *= m
    B = sorted(crt([r[e] for r in res], mods) for e in range(18))
    return B, n, kind

def lp(d): return max(factor(d)) if d > 1 else 1
def OR(arrs):
    out = np.zeros(S.shape[0], dtype=bool)
    for a in arrs: out |= a
    return out
def cnt(a): return 2*int(a.sum())

st = dict(n=0, kinds={}, mods={}, maxNP=0, maxP5=0, maxN7=0, maxN11=0, maxN13=0, maxA=0, maxA7=0, maxK11=0, maxK13=0, two=0, heavy={}, mid=0, midmax=0,
          midrest=0, tprime_present=0, t_present=0, heavy_with_a=0, nofull7single=0, nofull7single_max=0, k_and_a7=0, low=0, lowmax=0, n17=0, best=None, midst={})
t0 = time.time()
while time.time()-t0 < limit:
    B, n, kind = build()
    f = factor(n); divs = divisors(n)
    bs = {d: bad_at(B, d) for d in divs}
    NP = OR(bs.values()) & nz
    a5 = f.get(5, 0)
    lev5 = {k: bs[5**k] & nz for k in range(1, a5+1)}
    P5 = OR(lev5.values())
    live = {d: all_live(B, d) for d in divs if d > 1}
    Nq = {q: OR(bs[d] for d in divs if d > 1 and lp(d) == q and live[d]) for q in (5, 7, 11, 13, 17)}
    A = OR(bs[d] for d in divs if d > 1 and d % 5) & nz
    A7all = OR(bs[d] for d in divs if d > 1 and set(factor(d)) == {7})
    A7 = A7all & nz
    K11 = OR(bs[d] for d in divs if d % 5 and lp(d) == 11 and live[d]) & nz
    K13 = OR(bs[d] for d in divs if d % 5 and lp(d) == 13 and live[d]) & nz
    nNP, nP5 = cnt(NP), cnt(P5)
    tag = (B, n, kind)
    # Lemma C18
    assert not (NP & ~(Nq[5] | Nq[7] | Nq[11] | Nq[13])).any(), tag
    assert not ((Nq[5] & nz) ^ P5).any(), tag            # N_5 outside sum 0 = bad at a power of 5 outside sum 0
    assert not Nq[17].any(), tag
    assert nP5 <= 512, tag
    assert cnt(Nq[7] & nz) <= 254, tag
    assert cnt(Nq[11]) <= 26, tag
    assert cnt(Nq[13]) <= 8, tag
    L = [k for k in lev5 if lev5[k].any()]
    cl_i = None
    if L:
        i = L[0]; full, R, oth = structure(B, 5, i)
        # the first tool at every level
        for k in L:
            fk, Rk, ok = structure(B, 5, k)
            assert cnt(lev5[k]) <= tool1(fk, Rk), tag
    if len(L) >= 2:
        st['two'] += 1
        assert full == ((10, 2, 2, 2, 2),) and R == 0, tag
        assert nP5 <= 452, tag
    T = Tp = None
    if L and full == ((10, 2, 2, 2, 2),) and R == 0:
        cls = {}
        for e, b in enumerate(B): cls.setdefault(b % 5**i, []).append(e)
        ten = [v for v in cls.values() if len(v) == 10][0]
        T = np.abs(S[:, ten].sum(axis=1)) == 10
        for v in cls.values():
            if len(v) == 2: T &= S[:, v].sum(axis=1) == 0
        for k in L[1:]: assert not (lev5[k] & ~T).any(), tag
        # a level at which the class of ten is one full group (6,1,1,1,1)
        for k in range(i+1, a5+1):
            if len({B[e] % 5**(k-1) for e in ten}) == 1:
                sub = {}
                for e in ten: sub.setdefault(B[e] % 5**k, []).append(e)
                if sorted(len(v) for v in sub.values()) == [1, 1, 1, 1, 6]:
                    six = [v for v in sub.values() if len(v) == 6][0]; four = [v[0] for v in sub.values() if len(v) == 1]
                    Tp = (np.abs(S[:, six].sum(axis=1)) == 6) & (np.abs(S[:, four].sum(axis=1)) == 4) & (S[:, six[0]] != S[:, four[0]])
                    for v in cls.values():
                        if len(v) == 2: Tp &= S[:, v].sum(axis=1) == 0
    if nP5 > 256:
        assert len(full) == 1 and R == 0 and full[0] in HEAVY, tag
        s = full[0]
        assert cnt(lev5[i]) == HEAVY[s][0], tag
        rest = NP & ~P5 & ~A
        if s != (10, 2, 2, 2, 2):
            assert len(L) == 1 and not rest.any(), tag
            assert nNP <= nP5+32 and nNP <= HEAVY[s][1], tag
        else:
            rest2 = NP & ~lev5[i] & ~A
            if Tp is not None:
                assert not (rest2 & ~Tp).any(), tag
                if (rest2 & Tp).any(): st['tprime_present'] += 1
            else:
                assert not (rest2 & ~T).any(), tag
                if rest2.any(): st['t_present'] += 1
            assert nNP <= 484, tag
        h = st['heavy'].setdefault(s, [0, 0, 0]); h[0] += 1; h[1] = max(h[1], nNP); h[2] = max(h[2], cnt(A))
        if A.any(): st['heavy_with_a'] += 1
    elif nP5 > 168:
        st['mid'] += 1; st['midmax'] = max(st['midmax'], nNP)
        key = (full, R); st['midst'][key] = st['midst'].get(key, 0)+1
        assert not (NP & ~P5 & ~A).any(), tag
        assert nNP <= nP5+32 <= 288, tag
    else:
        st['low'] += 1; st['lowmax'] = max(st['lowmax'], nNP)
        assert nNP <= nP5+254+26+8, tag
        if nP5 > 140:
            # the referee's extension of (d): the same conclusion for 140 < P5 <= 168
            st['ext'] = st.get('ext', 0)+1; st['extmax'] = max(st.get('extmax', 0), nNP)
            key = (full, R); st.setdefault('extst', {}); st['extst'][key] = st['extst'].get(key, 0)+1
            assert not (NP & ~P5 & ~A).any(), tag
    # Lemma N18 (a)
    assert cnt(A) <= 32 and cnt(A7) <= 32 and cnt(K11) <= 6 and cnt(K13) <= 2, tag
    if K11.any() or K13.any():
        assert not A7.any(), tag
    # Lemma C18 (7): a full group at the first live level of 7 without a single element
    if 7 in f:
        ll = live_levels(B, 7, f[7])
        if ll:
            fg, R7, o7 = structure(B, 7, ll[0])
            if any(min(g) >= 2 for g in fg):
                st['nofull7single'] += 1; st['nofull7single_max'] = max(st['nofull7single_max'], cnt(Nq[7] & nz))
                assert cnt(Nq[7] & nz) <= 32, tag
    assert nNP <= 544, tag
    st['n'] += 1; st['kinds'][kind] = st['kinds'].get(kind, 0)+1; st['mods'][n] = st['mods'].get(n, 0)+1
    for key, val in (('maxNP', nNP), ('maxP5', nP5), ('maxN7', cnt(Nq[7] & nz)), ('maxN11', cnt(Nq[11])), ('maxN13', cnt(Nq[13])), ('maxA', cnt(A)),
                     ('maxA7', cnt(A7)), ('maxK11', cnt(K11)), ('maxK13', cnt(K13))):
        if val > st[key]:
            st[key] = val
            if key in ('maxNP', 'maxN7', 'maxN11', 'maxN13', 'maxK11', 'maxK13'): st['ex_'+key] = (n, B)
    if nP5 <= 168 and (st['best'] is None or nNP > st['best'][0]): st['best'] = (nNP, nP5, n, B)
print('seed', seed, ':', st['n'], 'multisets of eighteen elements on moduli prime to 3,', round(time.time()-t0), 'seconds; every assertion passed')
for k in sorted(st):
    print('  ', k, ':', st[k] if k != 'mods' else sorted(st[k].items()))
