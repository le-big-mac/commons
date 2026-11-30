# Referee's exact-count tests of Lemma C16 (sixteen elements, moduli prime to 3) with the counter rcount.py (from the definition).
# N_q(D) is formed as part 1 of the text defines it: signings bad at some e > 1 prime to 3 all of whose levels are live for D
# and whose largest prime is q.  All counts printed are numbers of signings of 65536 (half is held, counts doubled).
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import numpy as np
from rcount import bad_sets, signs, factor, divisors

M = 16
E = signs(M)
SUMS = E.sum(axis=1)
F0 = (SUMS == 0)

def level_info(D, p, amax):
    """for i = 1..amax: list of (sizes of the full group, R) over the full groups at level i (empty list: not live)"""
    out = {}
    for i in range(1, amax + 1):
        groups = {}
        for b in D:
            groups.setdefault(b % p ** (i - 1), []).append(b)
        fulls = []
        for g in groups.values():
            sub = {}
            for b in g:
                sub[b % p ** i] = sub.get(b % p ** i, 0) + 1
            if len(sub) == p:
                fulls.append((tuple(sorted(sub.values(), reverse=True)), len(D) - len(g)))
        out[i] = fulls
    return out

OK11 = {((6,) + (1,) * 10, 0), ((4, 3) + (1,) * 9, 0), ((4,) + (1,) * 10, 2), ((1,) * 11, 5)}
OK13 = {((4,) + (1,) * 12, 0)}
stats = {}
def bump(key, val):
    if val > stats.get(key, -1):
        stats[key] = val
fails = []
ncase = {}

def analyse(D, n, kind, check=True):
    f = factor(n)
    assert n % 3 != 0
    bs = bad_sets(D, n)
    info = {p: level_info(D, p, a) for p, a in f.items()}
    allbad = np.zeros(E.shape[0], dtype=bool)
    Nq = {q: np.zeros(E.shape[0], dtype=bool) for q in (5, 7, 11, 13, 17)}
    for e, v in bs.items():
        allbad |= v
        if e == 1:
            assert (v == F0).all()
            continue
        fe = factor(e)
        if all(info[p][a] for p, a in fe.items()):
            q = max(fe)
            if q in Nq:
                Nq[q] |= v
            elif v.any():
                fails.append(('live e with largest prime above 17 and a bad signing', kind, n, D, e))
    Np = allbad & ~F0
    union = np.zeros(E.shape[0], dtype=bool)
    for q in Nq:
        union |= Nq[q]
    c = {q: 2 * int((Nq[q] & ~F0).sum()) for q in Nq}
    call = {q: 2 * int(Nq[q].sum()) for q in Nq}
    res = dict(Np=2 * int(Np.sum()), out=c, all=call)
    # levels of 5 with a signing outside F_0 bad at the pure power
    lev5 = []
    if 5 in f:
        for i in range(1, f[5] + 1):
            k = 2 * int((bs[5 ** i] & ~F0).sum())
            if k:
                lev5.append((i, k))
    res['lev5'] = lev5
    ncase[kind] = ncase.get(kind, 0) + 1
    bump("N' (outside sum 0)", res['Np']); bump('N_5 outside sum 0', c[5]); bump('N_7 outside sum 0', c[7])
    bump('N_11', call[11]); bump('N_13', call[13]); bump('N_17', call[17])
    if 5 in f and f[5] >= 2:
        live5 = [i for i in info[5] if info[5][i]]
        if len(live5) >= 2:
            ncase['(two or more live levels of 5)'] = ncase.get('(two or more live levels of 5)', 0) + 1
            deeper = [k for i, k in lev5 if i > live5[0]]
            if deeper:
                ncase['(a signing outside sum 0 at a level of 5 deeper than the first live one)'] = ncase.get('(a signing outside sum 0 at a level of 5 deeper than the first live one)', 0) + 1
                bump('outside sum 0, bad at a power of 5 deeper than the first live level', max(deeper))
    if 7 in f:
        live7 = [i for i in info[7] if info[7][i]]
        if live7:
            fg = info[7][live7[0]]
            single = any(1 in s for s, R in fg)
            two = len(fg) >= 2
            if single and not two:
                bump('N_7 outside sum 0, one full group of 7 with a single element', c[7])
            else:
                bump('N_7 outside sum 0, two full groups of 7 or one without a single element', c[7])
    if check:
        bad = []
        if (Np & ~union).any(): bad.append("N' not inside the union of the N_q")
        if c[5] > 128: bad.append('N_5 outside sum 0 above 128')
        if c[7] > 70: bad.append('N_7 outside sum 0 above 70')
        if call[11] > 8: bad.append('N_11 above 8')
        if call[13] > 2: bad.append('N_13 above 2')
        if call[17] > 0: bad.append('N_17 not empty')
        if len(lev5) > 1: bad.append('two levels of 5 with a signing outside sum 0')
        if call[11] > 0:
            st = [x for i in info[11] for x in info[11][i]]
            if not (len(st) == 1 and st[0] in OK11): bad.append('N_11 not empty at a structure outside the list: %r' % (st,))
        if call[13] > 0:
            st = [x for i in info[13] for x in info[13][i]]
            if not (len(st) == 1 and st[0] in OK13): bad.append('N_13 not empty at a structure outside the list: %r' % (st,))
        for b in bad:
            fails.append((b, kind, n, list(D), res))
    return res, bs, info

def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n

def partitions_upto(n, k, hi=None):
    hi = n if hi is None else hi
    if n == 0:
        yield ()
        return
    if k == 0:
        return
    for a in range(min(hi, n), 0, -1):
        for rest in partitions_upto(n - a, k - 1, a):
            yield (a,) + rest

def show(tag, D, n):
    res, bs, info = analyse(D, n, tag)
    per = {}
    for d, v in bs.items():
        if v.any():
            per[d] = (2 * int(v.sum()), 2 * int((v & ~F0).sum()), sorted(set(int(abs(s)) for s in SUMS[v])))
    print(tag, list(D), 'on Z_%d' % n)
    print('   bad at d: (signings, outside sum 0, |sums|):', per)
    print('   live structures:', {p: {i: x for i, x in info[p].items() if x} for p in info})
    print("   N' =", res['Np'], ' N_q outside sum 0:', res['out'], ' levels of 5 with a signing outside sum 0:', res['lev5'])
    sys.stdout.flush()
    return res

T0 = time.time()
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
budget = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0

# ---- A. exhaustive by sizes on a prime modulus (bad at p depends on the sizes of the classes only) ----
for p in (5, 7, 11, 13, 17):
    for part in partitions_upto(M, p):
        D = [r for r, k in enumerate(part) for _ in range(k)]
        analyse(D, p, 'A: all partitions of sixteen into classes modulo the prime %d' % p)

# ---- B. named multisets ----
print('== named ==')
show('B1 (the other text\'s example for E_5)', [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 25)
show('B2 (two full groups (1^5), one class of six)', [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 2, 2, 2, 2], 25)
show('B3 ((4,4,4,2,2) at 5)', [0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2, 5)
show('B4 ((6,4,2,2,2) at 5)', [0] * 6 + [1] * 4 + [2] * 2 + [3] * 2 + [4] * 2, 5)
show('B5 ((8,2,2,2,2) at 5)', [0] * 8 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2, 5)
# (10,1^6) at 7 with ((7,1,1,1,1);0) at 5 on T u {b_0}
D = [crt((0, r5), (7, 5)) for r5 in (0, 0, 0, 0, 0, 0, 1, 2, 3, 4)] + [crt((r7, 0), (7, 5)) for r7 in range(1, 7)]
show('B6 ((10,1^6);0) at 7, eleven with ((7,1,1,1,1);0) at 5', D, 35)
# (7,4,1^5) at 7: T_7 and singles congruent mod 5, T_4 u {b_0} five classes mod 5
D = [crt((0, 0), (7, 5))] * 7 + [crt((1, r5), (7, 5)) for r5 in (1, 2, 3, 4)] + [crt((r7, 0), (7, 5)) for r7 in range(2, 7)]
show('B7 ((7,4,1^5);0) at 7', D, 35)
show('B8 ((4,2^6);0) at 7', [0] * 4 + [r for r in range(1, 7) for _ in range(2)], 7)
show('B9 ((2^7);2) at level 2 of 7', [7 * r for r in range(7) for _ in range(2)] + [1, 1], 49)
D = [crt((0, r5), (7, 5)) for r5 in (0, 1, 2)] + [crt((1, r5), (7, 5)) for r5 in (0, 1, 2)] + [crt((r7, r5), (7, 5)) for r7 in range(2, 7) for r5 in (3, 4)]
show('B10 ((3,3,2^5);0) at 7 with five classes of 5 on each three and pair', D, 35)
D = [crt((0, r5), (7, 5)) for r5 in (0, 1, 2)] + [crt((r7, r5), (7, 5)) for r7 in range(1, 7) for r5 in (3, 4)] + [crt((0, 0), (7, 5)) + 0]
show('B11 ((4,2^6);0) at 7 with residues of 5 as for (3,2^6)', D, 35)
# 136: (4,4,4,2,2) at 5 and (4,2^6) at 7 on Z_35 and on Z_385
r5 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2
r7 = [0] * 4 + [r for r in range(1, 7) for _ in range(2)]
show('B12 ((4,4,4,2,2) at 5, (4,2^6) at 7, aligned)', [crt((a, b), (5, 7)) for a, b in zip(r5, r7)], 35)
r7b = [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 0, 4, 5, 6, 0]
show('B13 ((4,4,4,2,2) at 5, (4,2^6) at 7, crossed)', [crt((a, b), (5, 7)) for a, b in zip(r5, r7b)], 35)
show('B14 (the same as B12 on Z_385, residue 0 modulo 11)', [crt((a, b, 0), (5, 7, 11)) for a, b in zip(r5, r7)], 385)
# (6,1^10) at 11 with the seven T u {b_0}: ((3,1,1,1,1);0) at 5 and seven singles at 7
D = [crt((0, r5_, r7_), (11, 5, 7)) for r5_, r7_ in ((0, 0), (0, 1), (1, 2), (2, 3), (3, 4), (4, 5))] + [crt((r11, 0, 6), (11, 5, 7)) for r11 in range(1, 11)]
show('B15 ((6,1^10);0) at 11, seven with ((3,1,1,1,1);0) at 5 and (1^7) at 7', D, 385)
D = [crt((0, 0), (13, 5)), crt((0, 1), (13, 5)), crt((0, 2), (13, 5)), crt((0, 3), (13, 5))] + [crt((r13, 4), (13, 5)) for r13 in range(1, 13)]
show('B16 ((4,1^12);0) at 13, five classes of 5 on the four and one single', D, 65)
print('named: failures so far', len(fails)); sys.stdout.flush()

# ---- C. random trees ----
def rand_res(q_p, a, m):
    """residues modulo p^a of m elements from a random clustered tree"""
    p = q_p
    out = [0] * m
    for lev in range(a):
        k = rng.choice((1, 1, 2, 3, p, p, rng.randrange(1, p + 1)))
        digs = rng.sample(range(p), k)
        w = [rng.choice((1, 1, 2, 5, 12)) for _ in digs]
        if rng.random() < 0.5:
            # digit depends on the class so far
            cls = {}
            for j in range(m):
                key = out[j]
                if key not in cls:
                    kk = rng.choice((1, 2, p, rng.randrange(1, p + 1)))
                    dd = rng.sample(range(p), kk)
                    cls[key] = (dd, [rng.choice((1, 1, 2, 6)) for _ in dd])
                dd, ww = cls[key]
                out[j] += p ** lev * rng.choices(dd, ww)[0]
        else:
            for j in range(m):
                out[j] += p ** lev * rng.choices(digs, w)[0]
    return out

MODS_C = [(25,), (125,), (5, 7), (25, 7), (5, 49), (5, 11), (5, 13), (5, 7, 11), (5, 7, 13), (5, 11, 13), (5, 7, 11, 13), (5, 17), (5, 7, 17), (25, 11), (25, 13)]
def pp(q):
    f = factor(q); p = list(f)[0]; return p, f[p]
tC = time.time()
while time.time() - tC < budget:
    mods = rng.choice(MODS_C)
    cols = [rand_res(*pp(q), M) for q in mods]
    n = 1
    for q in mods: n *= q
    D = [crt([c[j] for c in cols], mods) for j in range(M)]
    analyse(D, n, 'C: random trees')

# ---- D. built structures ----
S5 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (12, 1, 1, 1, 1), (10, 3, 1, 1, 1), (5, 5, 2, 2, 2), (7, 6, 1, 1, 1), (11, 2, 1, 1, 1), (16,), (10, 6), (4, 4, 2, 2, 2, 2), (13, 1, 1, 1), (9, 4, 1, 1, 1), (8, 5, 1, 1, 1), (3, 10, 1, 1, 1)]
S7 = [(10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (5, 4, 3, 1, 1, 1, 1), (6, 3, 3, 1, 1, 1, 1), (4, 3, 3, 3, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2, 1), (8, 1, 1, 1, 1, 1, 1, 2), (1, 1, 1, 1, 1, 1, 1, 9), (16,), (9, 2, 1, 1, 1, 1, 1), (4, 4, 4, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1, 2)]
S11 = [(6,) + (1,) * 10, (4, 3) + (1,) * 9, (5, 2) + (1,) * 9, (16,), (4, 2) + (1,) * 10, (3, 3, 2) + (1,) * 8, (1,) * 11 + (5,), (5,) + (1,) * 10 + (1,)]
S13 = [(4,) + (1,) * 12, (3, 2) + (1,) * 11, (16,), (2, 2, 2) + (1,) * 10, (3,) + (1,) * 12 + (1,)]
SS = {5: S5, 7: S7, 11: S11, 13: S13}
def built_col(p, a, order):
    """residues modulo p^a: a structure of the list at level a (levels below not split), or, for a parts list longer than p, the surplus part in another group"""
    st = rng.choice(SS[p])
    res = [0] * M
    pos = 0
    for t, k in enumerate(st):
        for _ in range(k):
            j = order[pos]; pos += 1
            if t < p:
                res[j] = t * p ** (a - 1)
            else:
                # outside the group: another class modulo p^(a-1) when a >= 2, else put with class t-p (spoils the structure)
                res[j] = (1 + (t - p) * p ** (a - 1)) % p ** a if a >= 2 else (t - p)
    return res
MODS_D = [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 11), (5, 13), (5, 7, 13), (5, 7, 11, 13), (25, 49), (25, 11), (5, 7, 11, 13), (5, 7)]
def built():
    mods = rng.choice(MODS_D)
    base = list(range(M)); rng.shuffle(base)
    cols = []
    for q in mods:
        p, a = pp(q)
        r = rng.random()
        if r < 0.4:
            order = base[:]
        elif r < 0.6:
            order = base[::-1]
        elif r < 0.8:
            k = rng.randrange(M); order = base[k:] + base[:k]
        else:
            order = base[:]; rng.shuffle(order)
        cols.append(built_col(p, a, order))
    n = 1
    for q in mods: n *= q
    return [crt([c[j] for c in cols], mods) for j in range(M)], n, mods
tD = time.time()
while time.time() - tD < budget:
    D, n, mods = built()
    analyse(D, n, 'D: built structures')

# ---- S. two short climbs: for N_7 outside sum 0 above 70, and for N' above 136 ----
def climb(obj, tag, seconds):
    t1 = time.time(); best_all = -1; best_D = None; starts = 0; evals = 0
    while time.time() - t1 < seconds:
        D, n, mods = built()
        starts += 1
        res, _, _ = analyse(D, n, 'S: climbs (%s)' % tag); evals += 1
        cur = obj(res)
        cols = [[b % q for b in D] for q in mods]
        stall = 0
        while stall < 40 and time.time() - t1 < seconds:
            j = rng.randrange(M); t = rng.randrange(len(mods)); old = cols[t][j]
            if rng.random() < 0.6:
                cols[t][j] = cols[t][rng.randrange(M)]
            else:
                cols[t][j] = rng.randrange(mods[t])
            D2 = [crt([c[i] for c in cols], mods) for i in range(M)]
            res2, _, _ = analyse(D2, n, 'S: climbs (%s)' % tag); evals += 1
            v = obj(res2)
            if v > cur:
                cur = v; stall = 0
            elif v == cur:
                stall += 1
            else:
                cols[t][j] = old; stall += 1
        if cur > best_all:
            best_all = cur; best_D = ([crt([c[i] for c in cols], mods) for i in range(M)], n)
    print('climb for', tag, ': starts', starts, ' exact counts', evals, ' best', best_all, best_D); sys.stdout.flush()
climb(lambda r: r['out'][7], 'N_7 outside sum 0', budget)
climb(lambda r: r['Np'], "N' outside sum 0", budget)

print('== cases by kind ==')
for k in sorted(ncase):
    print('  ', k, ':', ncase[k])
print('== largest values met ==')
for k in sorted(stats):
    print('  ', k, ':', stats[k])
print('== failures:', len(fails), '==')
for x in fails[:20]:
    print('  ', x)
print('seconds', round(time.time() - T0, 1))
