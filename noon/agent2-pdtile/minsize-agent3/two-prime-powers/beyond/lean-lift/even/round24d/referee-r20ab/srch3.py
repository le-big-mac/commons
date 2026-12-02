# Referee r20ab: random samples with assertions (my counter cnt24.py; exact counts over all signings).
# mode 'seven': case (alpha), the class of twenty in FORM(1) (shape (A)), pairs whole or split modulo 7, residues modulo 11 dealt.
# mode 'five' : the residues modulo 5 dealt for each case of the list (6,6,4,4,4).
import sys, time, random
sys.path.insert(0, '.')
from cnt24 import crt, analyse

R = {
 'a1': (72, 20, 1, 5), 'a2': (72, 22, 1, 5), 'a3': (153, 3, 5, 7), 'a4': (153, 3, 5, 7), 'a5': (234, 3, 3, 2), 'a6': (234, 3, 3, 2),
 'b1': (219, 0, 1, 8), 'b2': (219, 10, 0, 4), 'b3': (219, 5, 1, 8), 'b4': (219, 15, 0, 4), 'b5': (174, 2, 2, 3), 'b6': (174, 7, 2, 3), 'b7': (48, 12, 2, 9), 'b8': (48, 17, 2, 9),
 'c1': (87, 20, 6, 10), 'c2': (87, 22, 6, 10), 'c3': (195, 4, 6, 1), 'c4': (195, 4, 6, 1), 'c5': (141, 4, 5, 6), 'c6': (141, 4, 5, 6),
 'p1': (142, 1, 4, 0), 'p2': (142, 1, 4, 0), 'q1': (236, 1, 4, 0), 'q2': (236, 1, 4, 0)}
names = list(R)
K8 = ['b%d' % i for i in range(1, 9)]; K6 = ['a%d' % i for i in range(1, 7)]; K6p = ['c%d' % i for i in range(1, 7)]

def build(m7=None, m25=None, m11=None, m243=None):
    els = []
    for k in names:
        r243, r25, r7, r11 = R[k]
        if m243 and k in m243: r243 = m243[k]
        if m25 and k in m25: r25 = m25[k]
        if m11 and k in m11: r11 = m11[k]
        if m7 and k in m7: r7 = m7[k]
        x, n = crt({243: r243, 25: r25, 7: r7, 11: r11})
        els.append(x)
    return els, n

def gen_seven(rng):
    nl = list(rng.choice([(2, 2, 2, 2, 0, 0, 0), (2, 2, 2, 2, 0, 0, 0), (2, 2, 2, 1, 1, 0, 0), (2, 2, 1, 1, 1, 1, 0), (2, 1, 1, 1, 1, 1, 1)]))
    rng.shuffle(nl)
    m7 = {}
    for grp, cnt in ((K8, nl), (K6, [2 - x for x in nl]), (K6p, [2 - x for x in nl])):
        g = grp[:]
        if rng.random() < 0.6:
            rng.shuffle(g)
        pos = 0
        for q in range(7):
            for _ in range(cnt[q]):
                m7[g[pos]] = q; pos += 1
    kind = rng.random()
    if kind < 0.7:
        a = rng.randrange(7); b = rng.randrange(7)
        m7['p1'] = m7['p2'] = a; m7['q1'] = m7['q2'] = b; split = False
    else:
        a = rng.sample(range(7), 2)
        m7['p1'], m7['p2'] = a
        if rng.random() < 0.5:
            m7['q1'], m7['q2'] = a
        else:
            b = rng.randrange(7); m7['q1'] = m7['q2'] = b
        split = True
    m11 = None
    r = rng.random()
    if r < 0.35:
        cn = K8 + K6 + K6p
        vals = [R[k][3] for k in cn]
        rng.shuffle(vals)
        m11 = dict(zip(cn, vals))
    elif r < 0.5:
        m11 = {k: rng.randrange(11) for k in names}
    return dict(m7=m7, m11=m11), dict(nlist=sorted(nl, reverse=True), split=split)

def gen_five(rng):
    case = rng.choice(['alpha', 'beta', 'betap', 'gamma4', 'gamma6', 'deltane', 'deltaeq', 'deltaboth'])
    cl = [0, 1, 2, 3, 4]; rng.shuffle(cl)
    six1, six2, f1, f2, f3 = cl
    cn = K8 + K6 + K6p
    rng.shuffle(cn)
    m = {}
    def take(k):
        out = cn[:k]; del cn[:k]; return out
    if case == 'alpha':
        pl = {'p1': f1, 'p2': f1, 'q1': f1, 'q2': f1}; need = {six1: 6, six2: 6, f2: 4, f3: 4}
    elif case == 'beta':
        pl = {'p1': six1, 'p2': six1, 'q1': six1, 'q2': six1}; need = {six1: 2, six2: 6, f1: 4, f2: 4, f3: 4}
    elif case == 'betap':
        pl = {'p1': six1, 'p2': six1, 'q1': f1, 'q2': f1}; need = {six1: 4, six2: 6, f1: 2, f2: 4, f3: 4}
    elif case == 'gamma4':
        pl = {'p1': f1, 'p2': f1, 'q1': f2, 'q2': f2}; need = {six1: 6, six2: 6, f1: 2, f2: 2, f3: 4}
    elif case == 'gamma6':
        pl = {'p1': six1, 'p2': six1, 'q1': six2, 'q2': six2}; need = {six1: 4, six2: 4, f1: 4, f2: 4, f3: 4}
    elif case == 'deltane':
        x, y = rng.sample(cl, 2); z = rng.choice(cl)
        pl = {'p1': x, 'p2': y, 'q1': z, 'q2': z}
        need = {six1: 6, six2: 6, f1: 4, f2: 4, f3: 4}
        for k in pl: need[pl[k]] -= 1
    elif case == 'deltaeq':
        x, y = rng.sample(cl, 2)
        pl = {'p1': x, 'p2': y, 'q1': x, 'q2': y}
        need = {six1: 6, six2: 6, f1: 4, f2: 4, f3: 4}
        for k in pl: need[pl[k]] -= 1
    else:
        x, y = rng.sample(cl, 2); z, w = rng.sample(cl, 2)
        pl = {'p1': x, 'p2': y, 'q1': z, 'q2': w}
        need = {six1: 6, six2: 6, f1: 4, f2: 4, f3: 4}
        for k in pl: need[pl[k]] -= 1
    if min(need.values()) < 0:
        return None, None
    m25 = {}
    keep25 = rng.random() < 0.5
    for c, k in need.items():
        for nm in take(k):
            m25[nm] = c + 5 * (R[nm][1] // 5 if keep25 else rng.randrange(5))
    for nm, c in pl.items():
        m25[nm] = c + 5 * rng.randrange(5) if rng.random() < 0.3 else c
    m243 = None; tree = None
    if rng.random() < 0.5:
        tree = rng.choice([(8, 6, 6), (16, 2, 2), (10, 6, 4), (12, 4, 4), (14, 4, 2), (12, 6, 2), (8, 8, 4), (10, 8, 2)])
        cc = K8 + K6 + K6p
        rng.shuffle(cc)
        m243 = {}; pos = 0
        for t, size in enumerate(tree):
            pool = rng.sample(range(27), 3)
            for _ in range(size):
                m243[cc[pos]] = 3 * t + 9 * rng.choice(pool); pos += 1
    return dict(m25=m25, m243=m243), dict(case=case, tree=tree)

def gen_pairs(rng):
    m7 = {}; m11 = {}; m25 = {}; m243 = {}
    for pair, base in ((("p1", "p2"), 142), (("q1", "q2"), 236)):
        a7 = 4 if rng.random() < 0.6 else rng.randrange(7)
        a11 = 0 if rng.random() < 0.6 else rng.randrange(11)
        for j, nm in enumerate(pair):
            m7[nm] = a7 if (j == 0 or rng.random() < 0.8) else rng.randrange(7)
            m11[nm] = a11 if (j == 0 or rng.random() < 0.7) else rng.randrange(11)
            m25[nm] = 1 + 5 * (0 if rng.random() < 0.7 else rng.randrange(5))
            m243[nm] = base + 81 * (0 if rng.random() < 0.8 else rng.randrange(3))
    return dict(m7=m7, m11=m11, m25=m25, m243=m243), dict(pairs=[(m243[k], m25[k], m7[k], m11[k]) for k in ("p1", "p2", "q1", "q2")])

def classify5(els, n):
    # the case of the text for B one full group (6,6,4,4,4) at level 1 of 5; elements in the builder's order (P = 20, 21; P' = 22, 23)
    cls = {}
    for x in els: cls.setdefault(x % 5, []).append(x)
    sizes = sorted((len(v) for v in cls.values()), reverse=True)
    if sizes != [6, 6, 4, 4, 4]: return None
    P = [els[20] % 5, els[21] % 5]; Q = [els[22] % 5, els[23] % 5]
    if P[0] != P[1] or Q[0] != Q[1]:
        return 'delta=' if sorted(P) == sorted(Q) else 'delta!='
    sp, sq = len(cls[P[0]]), len(cls[Q[0]])
    if P[0] == Q[0]:
        return 'alpha' if sp == 4 else 'beta'
    if sp != sq: return 'betaprime'
    return 'gamma'

BOUND = {'alpha': 501954, 'beta': 500926, 'betaprime': 498850, 'gamma': 498850, 'delta!=': 498850, 'delta=': 500584}
SB = {'alpha': 7714, 'beta': 4366, 'betaprime': 514, 'gamma': 514, 'delta!=': 514, 'delta=': 2248}

def main():
    mode = sys.argv[1]; seed = int(sys.argv[2]); tmax = float(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time(); cnt = 0; fails = 0; best = {}
    while time.time() - t0 < tmax:
        if mode == 'pairs':
            spec, info = gen_pairs(rng)
        elif mode == 'sevenu':
            spec, info = gen_seven(rng)
            m11 = dict(spec['m11'] or {})
            for nm in ('p1', 'p2', 'q1', 'q2'):
                if rng.random() < 0.5: m11[nm] = rng.randrange(11)
            spec['m11'] = m11; info['m11pairs'] = [m11.get(k, 0) for k in ('p1', 'p2', 'q1', 'q2')]
        elif mode == 'seven':
            spec, info = gen_seven(rng)
        else:
            spec, info = gen_five(rng)
            if spec is None: continue
        els, n = build(**spec)
        o = analyse(els, n, deep=False)
        cnt += 1
        case = classify5(els, n)
        tot = o['out']; XW = o['XW']; S = o['S']; Np = o['Np']; W = o['W']; T = o['T']
        l7 = tuple(o['list7'][0]) if o['list7'] and len(o['list7']) == 1 else None
        fl = []
        if not o['cover_ok']: fl.append('cover')
        if T != 335920: fl.append('T')
        if W > 4 * XW: fl.append('W>4XW')
        if not o['W_opp']: fl.append('W_opp')
        if XW > 32872: fl.append('XW>32872')
        if Np > 30928: fl.append('Np')
        if case is None: fl.append('nocase')
        else:
            if tot > BOUND[case]: fl.append('TOTAL>case')
            if S > SB[case]: fl.append('S>case')
            if case != 'alpha' and tot >= 501954: fl.append('501954 outside alpha')
            if case == 'alpha' and tot == 501954 and XW != 31848: fl.append('501954 with XW != 31848')
            if case == 'alpha' and XW > 31850: fl.append('XW>31850')
        if tot > 501954: fl.append('TOTAL>501954')
        if tot == 501954 and not (els[20] == els[21] and els[22] == els[23]): fl.append('501954 with an unequal pair on Z_467775')
        if case == 'alpha' and XW > 31848:
            pc = (els[20] % 7 == els[21] % 7) and (els[22] % 7 == els[23] % 7)
            if not pc: fl.append('P7: pair not congruent mod 7')
            if tot > 501922: fl.append('X7: >501922')
            if l7 in ((6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2)) and tot > 501834: fl.append('X7b')
            if l7 == (4, 4, 4, 4, 4, 2, 2):
                if tot > 501450: fl.append('X7c total')
                if S > 7202: fl.append('X7c S')
                if o['S7'] != 0: fl.append('X7c S7')
                if els[20] % 7 == els[22] % 7: fl.append('X7c same class')
        if fl: fails += 1
        key = (case, XW > 31848, l7 if (case == 'alpha' and XW > 31848) else None)
        if key not in best or tot > best[key][0]:
            best[key] = (tot, T, S, W, Np, XW, els)
        print({'i': cnt, 'case': case, 'info': info, 'out': tot, 'T': T, 'S': S, 'W': W, 'Np': Np, 'XW': XW, 'S7': o['S7'], 'S5': o['S5'], 'list7': o['list7'], 'FAIL': fl, 'els': els if fl else None}, flush=True)
    for k in sorted(best, key=str):
        print('BEST', k, best[k], flush=True)
    print(f'RESULT: mode {mode} seed {seed}: {cnt} multisets counted over all 16777216 signings, {fails} with a failed assertion', flush=True)

main()
