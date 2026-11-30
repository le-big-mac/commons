# Referee's second look: pairs of classes bad at one common divisor, not both of sum 0, counted from the definition
# (cnt20c.badmask: exact), against Lemma P88' (752) and Lemma P106' (928) of the revised text, and against the
# numbers of the single cases of their proofs.
# usage: pairs2.py p88|p106 SEED SECONDS
import sys, time, random
import numpy as np
import cnt20c as C

BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
INF = 10 ** 6

def badvecs(A, n):
    return {d: C.badmask(A, d).reshape(-1) for d in C.divisors(n)}

def sumvec(m):
    h1 = m // 2; h2 = m - h1
    return (C.SG(h1).sum(1)[:, None] + C.SG(h2).sum(1)[None, :]).reshape(-1)

def info(A, n):
    bv = badvecs(A, n); s = sumvec(len(A))
    anybad = np.zeros(len(s), dtype=bool)
    for v in bv.values(): anybad |= v
    O = anybad & (s != 0)
    j, classes = C.split(A, n)
    sizes = tuple(len(c) for c in classes)
    return dict(bv=bv, s=s, O=O, nO=int(O.sum()), nbad=int(anybad.sum()), j=(INF if j is None else j), sizes=sizes, classes=classes)

def paircount(IC, IK):
    U = None
    for d in IC['bv']:
        M = np.outer(IC['bv'][d], IK['bv'][d])
        U = M if U is None else (U | M)
    both0 = np.outer(IC['s'] == 0, IK['s'] == 0)
    return int((U & ~both0).sum())

P88_LT = {(4, 2, 2): 752, (5, 3): 688, (6, 2): 632, (6, 1, 1): 560, (3, 3, 2): 484, (4, 3, 1): 420, (4, 4): 288, (7, 1): 0, (5, 2, 1): 0}
P106_GT = {(7, 3): 872, (4, 4, 2): 824, (5, 5): 808, (4, 3, 3): 808, (8, 2): 672, (5, 3, 2): 664, (6, 4): 544, (9, 1): 40, (8, 1, 1): 560, (7, 2, 1): 40, (6, 3, 1): 520, (5, 4, 1): 440}

def bound88(IC, IK):
    if IC['j'] > IK['j']: IC, IK = IK, IC
    if IC['j'] == INF: return 0, 'both unsplit'
    if IC['j'] < IK['j']: return P88_LT[IC['sizes']], 'j_C < j_K, C ' + str(IC['sizes'])
    if IC['nO'] and IK['nO']: return 448, 'j_C = j_K, both O not empty'
    return 560, 'j_C = j_K, one O empty'

def bound106(IC, IK, Cset, n):
    if IK['nO'] == 0: return 800, 'O_K empty'
    if IK['j'] <= IC['j']: return 928, 'O_K not empty, j_K <= j_C'
    if IC['sizes'] != (6, 2, 2): return P106_GT[IC['sizes']], 'j_K > j_C, C ' + str(IC['sizes'])
    C6 = [Cset[t] for t in IC['classes'][0]]
    I6 = info(C6, n)
    if I6['j'] > IK['j']: return 880, '(6,2,2), j_6 > j_K'
    if I6['j'] == IK['j']: return (784, '(6,2,2), j_6 = j_K, O(C_6) not empty') if I6['nO'] else (800, '(6,2,2), j_6 = j_K, O(C_6) empty')
    return (880, '(6,2,2), j_6 < j_K, O(C_6) not empty') if I6['nO'] else (800, '(6,2,2), j_6 < j_K, O(C_6) empty')

def splits_of(r, good):
    out = []
    for a in range(r, 0, -1):
        for b in range(min(a, r - a), 0, -1):
            c = r - a - b
            if c > b: continue
            p = (a, b) if c == 0 else (a, b, c)
            if good and r % 2 == 0 and not all(v % 2 == 0 for v in p): continue
            if good and r % 2 == 1 and not (len(p) == 3 and all(v % 2 for v in p)): continue
            out.append(p)
    return out

def tree(r, levels, rnd, pstay, good):
    if levels == 0: return [()] * r
    sp = splits_of(r, good and rnd.random() < 0.8) if r > 1 else []
    if not sp or rnd.random() < pstay:
        d = rnd.randrange(3)
        return [(d,) + t for t in tree(r, levels - 1, rnd, pstay, good)]
    parts = rnd.choice(sp); digs = rnd.sample(range(3), len(parts)); out = []
    for d, pr in zip(digs, parts):
        out += [(d,) + t for t in tree(pr, levels - 1, rnd, pstay, good)]
    return out

def build(r, k, m, rnd):
    q3 = 3 ** k
    digs = tree(r, k, rnd, rnd.choice([0.2, 0.4, 0.6]), rnd.random() < 0.85)
    a = [sum(d * 3 ** i for i, d in enumerate(dg)) for dg in digs]
    if m == 1: res = [0] * r
    else:
        u = rnd.random()
        if u < 0.45: res = [0] * r
        elif u < 0.7 and r % m == 0: res = [t % m for t in range(r)]
        else:
            pal = [rnd.randrange(m) for _ in range(rnd.choice([1, 2, 3]))]; res = [rnd.choice(pal) for _ in range(r)]
    rnd.shuffle(res)
    inv = pow(q3, -1, m) if m > 1 else 0
    return [(x + q3 * (((rr - x) * inv) % m)) % (q3 * m) if m > 1 else x for x, rr in zip(a, res)]

def build_forced(sizes, level, k, m, rnd):
    """elements of Z_(3^k m): common digits below `level`, the classes `sizes` split at `level`, trees above"""
    q3 = 3 ** k; out = []
    pre = [rnd.randrange(3) for _ in range(level - 1)]
    cd = rnd.sample(range(3), len(sizes))
    for t, sz in enumerate(sizes):
        digs = tree(sz, k - level, rnd, rnd.choice([0.2, 0.5, 0.8]), True)
        for dg in digs:
            full = pre + [cd[t]] + list(dg)
            out.append(sum(d * 3 ** i for i, d in enumerate(full)))
    r = len(out)
    if m == 1: res = [0] * r
    else:
        u = rnd.random()
        if u < 0.5: res = [0] * r
        elif u < 0.8 and r % m == 0: res = [t % m for t in range(r)]
        else:
            pal = [rnd.randrange(m) for _ in range(rnd.choice([1, 2]))]; res = [rnd.choice(pal) for _ in range(r)]
    inv = pow(q3, -1, m) if m > 1 else 0
    return [(x + q3 * (((rr - x) * inv) % m)) % (q3 * m) if m > 1 else x for x, rr in zip(out, res)]

def main():
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    rC, rK, LEM = (8, 8, 752) if kind == 'p88' else (10, 6, 928)
    MODS = [(3, 1), (4, 1), (5, 1), (3, 5), (4, 5), (3, 7), (2, 5), (2, 35)]
    # named pairs first
    if kind == 'p88':
        IC = info([0, 0, 0, 0, 1, 1, 2, 2], 9); IK = info([0, 0, 0, 0, 3, 3, 6, 6], 9)
        print('named pair on Z_9, [0,0,0,0,1,1,2,2] with [0,0,0,0,3,3,6,6]:', paircount(IC, IK), flush=True)
        IC = info([0, 0, 0, 0, 270, 270, 540, 783], 1215); IK = info([0, 0, 0, 0, 810, 1053, 648, 648], 1215)
        print('the second referee\'s pair on Z_1215:', paircount(IC, IK), flush=True)
    else:
        Cn = [0, 0, 9, 9, 18, 18, 1, 1, 2, 2]; Kn = [0, 0, 3, 3, 6, 6]
        IC = info(Cn, 27); IK = info(Kn, 27)
        print('named pair on Z_27, [0,0,9,9,18,18,1,1,2,2] with [0,0,3,3,6,6]:', paircount(IC, IK), bound106(IC, IK, Cn, 27), flush=True)
    cases = {}; fails = 0; counts = 0; best = (0, None)
    while time.time() - t0 < secs:
        k, m = rnd.choice(MODS); n = 3 ** k * m
        Cs = build(rC, k, m, rnd); Ks = build(rK, k, m, rnd)
        if rnd.random() < 0.6 and k >= 3:
            if kind == 'p88':
                sc = rnd.choice([(4, 2, 2), (4, 2, 2), (5, 3), (6, 2), (6, 1, 1), (3, 3, 2), (4, 3, 1), (4, 4)])
                sk = rnd.choice([(4, 2, 2), (4, 2, 2), (5, 3), (6, 2), (6, 1, 1), (3, 3, 2), (4, 3, 1)])
            else:
                sc = rnd.choice([(6, 2, 2)] * 6 + [(7, 3), (4, 4, 2), (5, 5), (4, 3, 3), (8, 2), (5, 3, 2), (6, 4), (8, 1, 1), (6, 3, 1), (5, 4, 1)])
                sk = rnd.choice([(2, 2, 2), (2, 2, 2), (4, 1, 1), (3, 3), (4, 2)])
            lc = rnd.randrange(1, k); lk = rnd.randrange(1, k)
            Cs = build_forced(sc, lc, k, m, rnd); Ks = build_forced(sk, lk, k, m, rnd)
        cur = None; stale = 0
        while stale < 25 and time.time() - t0 < secs:
            if cur is None: C2, K2 = Cs, Ks
            else:
                C2, K2 = list(Cs), list(Ks)
                tgt = C2 if rnd.random() < 0.6 else K2
                i = rnd.randrange(len(tgt)); u = rnd.random()
                if u < 0.45: tgt[i] = (tgt[i] + rnd.choice([1, 2]) * 3 ** rnd.randrange(k) * m) % n
                elif u < 0.8: tgt[i] = tgt[rnd.randrange(len(tgt))]
                else: tgt[i] = rnd.randrange(n)
            IC = info(C2, n); IK = info(K2, n); c = paircount(IC, IK); counts += 1
            b, name = bound88(IC, IK) if kind == 'p88' else bound106(IC, IK, C2, n)
            st = cases.setdefault(name, [b, 0, 0, None]); st[1] += 1
            if c > st[2]: st[2] = c; st[3] = (n, C2, K2)
            if c > b or c > LEM:
                fails += 1; print('FAILURE', name, 'bound', b, 'count', c, n, C2, K2, flush=True)
            if c > best[0]: best = (c, (n, C2, K2))
            if cur is None or c >= cur:
                stale = 0 if (cur is None or c > cur) else stale + 1
                Cs, Ks, cur = C2, K2, c
            else: stale += 1
    print('%s seed %d: %d pairs of classes counted in %d seconds; failures %d; the lemma\'s number %d; the largest count met %d at %s' % (kind, seed, counts, time.time() - t0, fails, LEM, best[0], best[1]))
    print('| case of the proof | its number | pairs of classes | largest count met |')
    for name in sorted(cases, key=lambda z: -cases[z][0]):
        b, cnt, mx, at = cases[name]; print('|', name, '|', b, '|', cnt, '|', mx, '|', at if mx == b or mx >= 0.9 * b else '')

main()
