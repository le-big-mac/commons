# Referee's test of Lemma L10, Lemma L622, the facts (K1)-(K3), from the definitions (core22.py).
# usage: t_classes.py seed seconds modulus [modulus ...]
import sys, time, random
from core22 import *

L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64),
       (8, 1, 1): (26, 110, 0), (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0),
       (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32), (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
K6Z = {(6,): 0, (5, 1): 0, (3, 2, 1): 0, (4, 2): 12, (3, 3): 2, (4, 1, 1): 0, (2, 2, 2): 8}

def info(A, n):
    divs = divisors(n)
    lev = [v3(d) for d in divs]
    a = v3(n)
    mk = masks(A, n)
    levmask = [0] * (a + 1)
    for i, d in enumerate(divs):
        levmask[lev[i]] |= 1 << i
    return divs, lev, a, mk, levmask

def sub(A, pos):
    return [A[i] for i in pos]

def restrict(s, pos):
    # index of the signing of the sub-multiset
    r = 0
    for t, i in enumerate(pos):
        if (s >> i) & 1:
            r |= 1 << t
    return r

def six_facts(K, n, st, fails):
    divs, lev, a, mk, levmask = info(K, n)
    sm = sums(6)
    j, sizes, cls = split(K, n)
    O = [s for s in mk if sm[s] != 0]
    key = ('six', sizes, bool(O))
    rec = st.setdefault(key, {'n': 0, 'O': 0, 'Zge': 0, 'K3max20': 0})
    rec['n'] += 1
    rec['O'] = max(rec['O'], len(O))
    if len(O) > 2:
        fails.append(('K1 |O|>2', K, n))
    vK = None
    if O:
        lv = set()
        for s in O:
            for v in range(a + 1):
                if mk[s] & levmask[v]:
                    lv.add(v)
        if len(lv) != 1:
            fails.append(('K1 levels', K, n, sorted(lv)))
        vK = min(lv)
        if sizes not in ((2, 2, 2), (4, 1, 1), (3, 3)) or j is None or vK < j:
            fails.append(('FactK(i) split', K, n, sizes, j, vK))
        if sizes in ((2, 2, 2), (4, 1, 1)) and vK != j:
            fails.append(('FactK(i) vK=j', K, n))
        if sizes == (3, 3) and not vK > j:
            fails.append(('K6 (3,3) v>j', K, n))
        if any(mk[s] & levmask[0] for s in O):
            fails.append(('O bad at e prime to 3', K, n))
    # (K2): bad at d = 3^v e, not bad at e  =>  O nonempty and v = vK
    idx = {d: i for i, d in enumerate(divs)}
    for s, m in mk.items():
        for i, d in enumerate(divs):
            if lev[i] >= 1 and (m >> i) & 1 and not (m >> idx[epart(d)]) & 1:
                if not O or lev[i] != vK:
                    fails.append(('K2', K, n, s, d))
    # (K3) and Lemma K6's Z_>=
    if j is not None:
        ge = 0
        for v in range(j, a + 1):
            ge |= levmask[v]
        Zge = [s for s in mk if sm[s] == 0 and mk[s] & ge]
        rec['Zge'] = max(rec['Zge'], len(Zge))
        if len(Zge) > K6Z[sizes]:
            fails.append(('K6 Zge', K, n, sizes, len(Zge)))
        if O and len(Zge) > 8:
            fails.append(('K6 Zge>8 with O', K, n))
    for w in range(0, a + 1):
        gw = 0
        for v in range(w, a + 1):
            gw |= levmask[v]
        cnt = sum(1 for s in mk if sm[s] == 0 and mk[s] & gw)
        qb = 8 if (O and j is not None and w >= j) else 20
        if cnt > qb:
            fails.append(('K3', K, n, w, cnt, qb))
    return vK

def ten_facts(X, n, st, fails):
    divs, lev, a, mk, levmask = info(X, n)
    sm = sums(10)
    j, sizes, cls = split(X, n)
    O = [s for s in mk if sm[s] != 0]
    Np = [s for s in O if mk[s] & levmask[0]]
    npr = len(Np)
    alpha = [sum(1 for s in mk if mk[s] & levmask[v]) for v in range(a + 1)]
    rec = st.setdefault(('ten', sizes), {'n': 0, 'Ostar': 0, 'aII': 0, 'mX': 0, 'Np': 0, 'below': 0, 'O': 0})
    rec['n'] += 1
    rec['Np'] = max(rec['Np'], npr)
    rec['O'] = max(rec['O'], len(O))
    if npr > 2:
        fails.append(('N1 Lemma N', X, n, npr))
    if j is None:
        for v in range(a + 1):
            if alpha[v] > 252 + npr:
                fails.append(('below', X, n))
        return
    ge = 0
    for v in range(j, a + 1):
        ge |= levmask[v]
    Ost = [s for s in O if mk[s] & ge]
    o, aII, mX = L10[sizes]
    rec['Ostar'] = max(rec['Ostar'], len(Ost))
    rec['aII'] = max(rec['aII'], alpha[j])
    if j < a:
        rec['mX'] = max(rec['mX'], max(alpha[j + 1:]))
    rec['below'] = max(rec['below'], max(alpha[:j]) - npr)
    if len(Ost) > o:
        fails.append(('L10 o*', X, n, sizes, len(Ost)))
    if alpha[j] > aII:
        fails.append(('L10 a_II', X, n, sizes, alpha[j]))
    if any(alpha[v] > mX for v in range(j + 1, a + 1)):
        fails.append(('L10 m_X', X, n, sizes, alpha))
    if any(alpha[v] > 252 + npr for v in range(j)):
        fails.append(('L10 below', X, n, sizes, alpha))
    if sizes == (7, 3):
        j3 = split(sub(X, cls[1]), n)[0]
        for s in mk:
            for v in range(j, a + 1):
                if mk[s] & levmask[v] and v != j3:
                    fails.append(('L10 (7,3) level', X, n, s, v, j3))
    if sizes == (6, 2, 2):
        X6 = sub(X, cls[0])
        d6, l6, a6, mk6, lm6 = info(X6, n)
        sm6 = sums(6)
        j6 = split(X6, n)[0]
        O6 = [s for s in mk6 if sm6[s] != 0]
        v6 = None
        if O6:
            v6 = min(v for v in range(a + 1) if mk6[O6[0]] & lm6[v])
        r30 = set()
        r8 = set()
        for s, m in mk.items():
            cs = [sum(1 - 2 * ((s >> i) & 1) for i in c) for c in cls]
            if m & levmask[j]:
                if not (cs[0] == cs[1] == cs[2]):
                    fails.append(('L622(1) equal sums', X, n, s, cs))
                if sm[s] != 0:
                    r30.add(s)
            for i, d in enumerate(divs):
                if lev[i] > j and (m >> i) & 1:
                    if cs[1] != 0 or cs[2] != 0:
                        fails.append(('L622(2) opposite', X, n, s))
                    s6 = restrict(s, cls[0])
                    if not (mk6.get(s6, 0) >> i) & 1:
                        fails.append(('L622(2) part bad at d', X, n, s, d))
                    if sm[s] != 0:
                        if s6 not in O6 or lev[i] != v6:
                            fails.append(('L622(2) v=v6', X, n, s, d))
                        r8.add(s)
                        rec2 = st.setdefault(('R8 class sums', tuple(sorted(map(abs, cs), reverse=True)), split(X6, n)[1]), {'n': 0})
                        rec2['n'] += 1
        rr = st.setdefault(('622', bool(O6)), {'n': 0, 'R30': 0, 'R8': 0, 'a_lt_j6': 0, 'a_ge_j6_not_v6': 0, 'a_v6': 0, 'aII': 0, 'F0atj': 0})
        rr['n'] += 1
        rr['R30'] = max(rr['R30'], len(r30))
        rr['R8'] = max(rr['R8'], len(r8))
        rr['aII'] = max(rr['aII'], alpha[j])
        rr['F0atj'] = max(rr['F0atj'], alpha[j] - len(r30))
        if len(r30) > 30 or len(r8) > 8 or alpha[j] > 110 or alpha[j] - len(r30) > 80:
            fails.append(('L622 counts', X, n))
        if set(Ost) - (r30 | r8):
            fails.append(('L622(3) O* subset', X, n))
        for s in Ost:
            mu = min(v for v in range(j, a + 1) if mk[s] & levmask[v])
            if s in r30 and mu != j:
                fails.append(('L622(3) mu R30', X, n))
            if s in r8 and s not in r30 and mu != v6:
                fails.append(('L622(3) mu R8', X, n))
            if s in r8 and s in r30:
                fails.append(('L622(3) R8 and R30 meet', X, n))
        for v in range(j + 1, a + 1):
            if j6 is None or v < j6:
                rr['a_lt_j6'] = max(rr['a_lt_j6'], alpha[v])
                if alpha[v] > 80:
                    fails.append(('L622(4) 80', X, n, v))
            elif O6:
                if v == v6:
                    rr['a_v6'] = max(rr['a_v6'], alpha[v])
                    if alpha[v] > 40:
                        fails.append(('L622(4) 40', X, n, v))
                else:
                    rr['a_ge_j6_not_v6'] = max(rr['a_ge_j6_not_v6'], alpha[v])
                    if alpha[v] > 32:
                        fails.append(('L622(4) 32', X, n, v, alpha[v]))
            else:
                rr['a_ge_j6_not_v6'] = max(rr['a_ge_j6_not_v6'], alpha[v])
                if alpha[v] > 48:
                    fails.append(('L622(4) 48', X, n, v, alpha[v]))

def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    mods = [int(x) for x in sys.argv[3:]]
    rng = random.Random(seed)
    st = {}
    fails = []
    t0 = time.time()
    cnt = 0
    while time.time() - t0 < secs and len(fails) < 20:
        n = rng.choice(mods)
        a = v3(n)
        q = n // 3 ** a
        fams = ['free', 'few', 'pairs'] + (['five', 'five'] if q % 5 == 0 else [])
        if q == 1:
            fams = ['few']
        fam = rng.choice(fams)
        r3 = rand3(10, a, rng, pstay=rng.choice([0.15, 0.35, 0.5]), ppair=rng.choice([0.0, 0.0, 0.3, 0.7, 0.95]))
        rq = randq(10, q, rng, fam)
        X = [crt(r3[i], 3 ** a, rq[i], q) for i in range(10)]
        ten_facts(X, n, st, fails)
        r3 = rand3(6, a, rng, pstay=rng.choice([0.15, 0.35, 0.5]), ppair=rng.choice([0.0, 0.0, 0.3, 0.7, 0.95]))
        rq = randq(6, q, rng, rng.choice(['free', 'few', 'pairs']) if q > 1 else 'few')
        K = [crt(r3[i], 3 ** a, rq[i], q) for i in range(6)]
        six_facts(K, n, st, fails)
        cnt += 1
    print('seed', seed, 'moduli', mods, 'multisets of ten and of six each:', cnt, 'seconds', round(time.time() - t0))
    for k in sorted(st, key=str):
        print(k, st[k])
    print('FAILURES:', len(fails))
    for f in fails[:20]:
        print(f)

main()
