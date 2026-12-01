# Referee t23a: multisets of twenty-three elements in the setting M, built to break Propositions M1, M2 of T23.
import sys, time, random, itertools
import numpy as np
from ex23 import MS
from pred23 import compare, single_structure

M = 23
ALL = list(range(M))
DEEP13 = False     # set by the second runner for its later runs of family e (the first run of family e had no such case)

def assign(q, kq, spec, rng):
    res = [0]*M
    def rec(node, level, base):
        if isinstance(node, tuple):
            ch = node[1]
            assert len(ch) <= q and level <= kq, (q, kq, level, len(ch))
            digs = rng.sample(range(q), len(ch))
            for c, dg in zip(ch, digs): rec(c, level+1, base + dg*q**(level-1))
        else:
            for b in node: res[b] = base
    rec(spec, 1, 0)
    return res

def depth(spec):
    if isinstance(spec, tuple): return 1 + max(depth(c) for c in spec[1])
    return 0

def rblocks(T, rng, maxb):
    nb = rng.randint(1, min(maxb, len(T)))
    T = list(T); rng.shuffle(T)
    cuts = sorted(rng.sample(range(1, len(T)), nb-1)) if nb > 1 else []
    return [T[i:j] for i, j in zip([0]+cuts, cuts+[len(T)])]

def p_spec(p, S, rng, level=1, split=False):
    T = [b for b in ALL if b not in S]
    node = T
    if split: node = ('s', rblocks(T, rng, p))
    g = ('s', [node] + [[s] for s in S])
    for _ in range(level-1): g = ('s', [g])
    return g

def units(rng, S, keep=0.7):
    used = set(); us = []
    for p in rng.sample([3, 5, 7], 3):
        if rng.random() < keep and not (set(S[p]) & used):
            us.append(sorted(S[p])); used |= set(S[p])
    for b in ALL:
        if b not in used: us.append([b])
    rng.shuffle(us)
    return us

def fill(us, sizes):
    pool = list(us); pieces = []
    for r in sizes:
        piece = []
        while len(piece) < r:
            j = next((j for j, u in enumerate(pool) if len(piece) + len(u) <= r), None)
            if j is None:
                u = pool.pop(0); need = r - len(piece); piece += u[:need]; pool.insert(0, u[need:])
            else:
                piece += pool.pop(j)
        pieces.append(piece)
    return pieces, pool

def q_standard(q, S, rng, force=None):
    """a standard level of q: returns spec (depth 1 or 2)"""
    if q == 23: return ('s', [[b] for b in ALL])
    kmin = max(1, 2*q - 23)
    k = rng.randint(kmin, q)
    t = q - k
    extra = 23 - k - 2*t
    R = 0
    if t == 0: R = extra
    elif extra >= 1 and rng.random() < 0.35: R = rng.randint(1, extra)
    sizes = [2]*t
    for _ in range(extra - R): sizes[rng.randrange(t)] += 1
    if force is not None: sizes, k, R = force
    pieces, pool = fill(units(rng, S), sizes)
    # singles: k of the remaining; the others outside
    rng.shuffle(pool)
    # take whole units for the outside first, so that an S_p can lie in a U-piece
    out = []; rest = []
    for u in pool:
        if len(out) + len(u) <= R and (len(u) > 1 or rng.random() < 0.7): out.append(u)
        else: rest.append(u)
    flat = [b for u in rest for b in u]
    need = R - sum(len(u) for u in out)
    outflat = [b for u in out for b in u] + flat[:need]
    singles = flat[need:]
    assert len(singles) == k, (len(singles), k)
    G = ('s', pieces + [[b] for b in singles])
    if R == 0:
        return G if rng.random() < 0.8 else ('s', [G])
    ub = rblocks(outflat, rng, 3)
    if rng.random() < 0.8: return ('s', [G, ('s', ub)])
    return ('s', [G] + [('s', [u]) for u in ub][:q-1]) if len(ub) < q else ('s', [G, ('s', ub)])

def q_dead(q, rng):
    return ('s', rblocks(ALL, rng, 5))

def rand_S(rng, mode=None):
    if mode is None: mode = rng.choice(['disj', 'disj', 'disj', 'any'])
    if mode == 'disj':
        perm = rng.sample(ALL, 12)
        return {3: sorted(perm[:2]), 5: sorted(perm[2:6]), 7: sorted(perm[6:12])}
    return {3: sorted(rng.sample(ALL, 2)), 5: sorted(rng.sample(ALL, 4)), 7: sorted(rng.sample(ALL, 6))}

def build(specs, rng):
    k = {}; res = {}
    for p, sp in specs.items():
        k[p] = max(1, depth(sp))
        res[p] = assign(p, k[p], sp, rng)
    return MS(M, k, res)

def base_specs(S, rng, deep=0.15):
    sp = {}
    for p in (3, 5, 7):
        level = 2 if rng.random() < deep else 1
        split = rng.random() < deep
        sp[p] = p_spec(p, S[p], rng, level, split)
    return sp

# ---------- families ----------
def fam_random(rng):
    S = rand_S(rng)
    sp = base_specs(S, rng)
    for q in (11, 13, 17, 19, 23):
        r = rng.random()
        if q == 23:
            if r < 0.15: sp[q] = q_standard(q, S, rng)
            continue
        if r < 0.6: sp[q] = q_standard(q, S, rng)
        elif r < 0.7: sp[q] = q_dead(q, rng)
    return build(sp, rng), 'random'

def fam_top(rng):
    """near the top structures: big T-pieces holding the S_p"""
    S = rand_S(rng, 'disj')
    sp = base_specs(S, rng, 0.05)
    for q, sizes, k in ((11, [13], 10), (13, [11], 12), (17, [7], 16), (19, [5], 18)):
        if rng.random() < 0.75:
            if rng.random() < 0.5:
                sp[q] = q_standard(q, S, rng, force=(sizes, k, 0))
            else:
                sp[q] = q_standard(q, S, rng)
    if rng.random() < 0.3: sp[23] = q_standard(23, S, rng)
    return build(sp, rng), 'top'

def place_S3(rng, cands):
    """cands: list of candidate pairs (special positions); else random"""
    if cands and rng.random() < 0.6: return sorted(rng.choice(cands))
    return sorted(rng.sample(ALL, 2))

def fam_e(rng):
    """13 with a class of ten, eleven or twelve; 11 full on that class with one further element"""
    perm = rng.sample(ALL, M)
    kind = rng.choice(['11', '11', '10+2', '10+2', '10;1', '12', '9+3', '9+2+2'])
    if kind == '11': T = perm[:11]; rest = perm[11:]; g13 = ('s', [T] + [[b] for b in rest]); T2 = None; singles = rest
    elif kind == '10+2': T = perm[:10]; T2 = perm[10:12]; singles = perm[12:]; g13 = ('s', [T, T2] + [[b] for b in singles])
    elif kind == '10;1': T = perm[:10]; T2 = None; singles = perm[10:22]; g13 = ('s', [('s', [T] + [[b] for b in singles]), [perm[22]]])
    elif kind == '12': T = perm[:12]; T2 = None; singles = perm[12:]; g13 = ('s', [T] + [[b] for b in singles])
    elif kind == '9+3': T = perm[:9]; T2 = perm[9:12]; singles = perm[12:]; g13 = ('s', [T, T2] + [[b] for b in singles])
    else: T = perm[:9]; T2 = perm[9:11]; singles = perm[13:]; g13 = ('s', [T, T2, perm[11:13]] + [[b] for b in singles])
    b0 = singles[0]
    A = list(T) + [b0]
    others = [b for b in ALL if b not in A]
    # 11 on A: classes
    mode = rng.choice(['exact', 'exact', 'near', 'near', 'rand'])
    if len(A) >= 11:
        A2 = list(A); rng.shuffle(A2)
        if mode == 'exact':
            # the class of two (if any) is chosen below through S_3
            classes = None
        else:
            classes = [[a] for a in A2[:11]]
            for a in A2[11:]: classes[rng.randrange(11)].append(a)
    else:
        classes = [[a] for a in A] + [[] for _ in range(11 - len(A))]
    cands = []
    if kind in ('11',): cands = [tuple(rng.sample(T, 2)), (T[0], b0), (T[0], singles[1]), tuple(singles[1:3]), (b0, singles[1])]
    if kind in ('10+2', '9+3', '9+2+2'): cands = [tuple(T2[:2]), tuple(T2[:2]), (T2[0], T[0]), (T2[0], singles[1]), tuple(T[:2]), (T2[0], b0)]
    if kind in ('10;1', '12'): cands = [tuple(T[:2]), (T[0], b0), tuple(singles[1:3])]
    S3 = place_S3(rng, cands)
    if classes is None:
        if len(A) == 12:
            pair = S3 if set(S3) <= set(T) and rng.random() < 0.8 else rng.sample(A, 2)
            classes = [list(pair)] + [[a] for a in A if a not in pair]
        else:
            classes = [[a] for a in A]
    # the other elements: into the class of b0 (as (e1), (e2) want), or at random
    cb0 = next(c for c in classes if b0 in c) if any(b0 in c for c in classes) else classes[0]
    outside = []
    r = rng.random()
    for b in others:
        if mode == 'exact' or r < 0.5:
            if mode == 'exact' and kind == '10+2' and b in T2 and rng.random() < 0.15: classes[rng.randrange(len(classes))].append(b)
            else: cb0.append(b)
        elif r < 0.8: classes[rng.randrange(len(classes))].append(b)
        else:
            if rng.random() < 0.3: outside.append(b)
            else: classes[rng.randrange(len(classes))].append(b)
    classes = [c for c in classes if c]
    lvl = rng.choice([1, 1, 2])
    if outside:
        g11 = ('s', [('s', classes), outside])
    else:
        g11 = ('s', classes) if lvl == 1 else ('s', [('s', classes)])
    # sometimes one more split of the big class of 11 (a second live level, or a deeper partial split)
    S = {3: S3}
    rem = [b for b in ALL if b not in S3]
    if rng.random() < 0.7:
        pm = rng.sample(rem, 10); S[5] = sorted(pm[:4]); S[7] = sorted(pm[4:])
    else:
        S[5] = sorted(rng.sample(ALL, 4)); S[7] = sorted(rng.sample(ALL, 6))
    sp = base_specs(S, rng, 0.1)
    sp[11] = g11; sp[13] = g13
    if DEEP13 and kind != '10;1' and rng.random() < 0.3: sp[13] = ('s', [g13])      # the level of 13 at level 2
    if rng.random() < 0.15: sp[17] = q_standard(17, S, rng)
    if rng.random() < 0.15: sp[19] = q_standard(19, S, rng)
    return build(sp, rng), 'e:' + kind + ':' + mode

def fam_f(rng):
    """11 with a first live level that is not standard (the four ways), and near them; S_3 in every position"""
    perm = rng.sample(ALL, M)
    way = rng.choice(['A', 'B', 'B', 'C', 'D', 'D', 'B2', 'D2', 'Dn'])
    cands = []
    if way == 'A':
        g = ('s', [('s', [[b] for b in perm[:11]]), ('s', [[b] for b in perm[11:22]]), [perm[22]]])
        cands = [(perm[0], perm[1]), (perm[0], perm[11]), (perm[0], perm[22])]
    elif way == 'B':
        g = ('s', [('s', [perm[:2]] + [[b] for b in perm[2:12]]), ('s', [[b] for b in perm[12:]])])
        cands = [(perm[0], perm[1])]*3 + [(perm[0], perm[2]), (perm[2], perm[3]), (perm[0], perm[12]), (perm[12], perm[13]), (perm[2], perm[12])]
    elif way == 'B2':   # near B: (3,1^10) and (1^10) not full; or (2,1^10) with (2,1^9)
        if rng.random() < 0.5:
            g = ('s', [('s', [perm[:3]] + [[b] for b in perm[3:13]]), ('s', [[b] for b in perm[13:]])])
            cands = [(perm[0], perm[1]), (perm[0], perm[3]), (perm[13], perm[14])]
        else:
            g = ('s', [('s', [perm[:2]] + [[b] for b in perm[2:12]]), ('s', [perm[12:14]] + [[b] for b in perm[14:]])])
            cands = [(perm[0], perm[1]), (perm[12], perm[13]), (perm[0], perm[12])]
    elif way == 'C':
        g = ('s', [('s', [perm[2*i:2*i+2] for i in range(11)]), [perm[22]]])
        cands = [(perm[0], perm[1]), (perm[0], perm[2]), (perm[0], perm[22])]
    elif way == 'D':
        g = ('s', [perm[:3]] + [perm[3+2*i:5+2*i] for i in range(10)])
        if rng.random() < 0.3: g = ('s', [g])
        cands = [(perm[0], perm[1])]*3 + [(perm[0], perm[3]), (perm[3], perm[4]), (perm[3], perm[5])]
    elif way == 'D2':   # (3,2^10) with the classes split once more at the next level (not live there)
        blocks = [perm[:3]] + [perm[3+2*i:5+2*i] for i in range(10)]
        blocks = [('s', [[x] for x in bl]) if rng.random() < 0.5 else bl for bl in blocks]
        g = ('s', blocks)
        cands = [(perm[0], perm[1])]*3 + [(perm[0], perm[3]), (perm[3], perm[4])]
    else:               # near D: (4,2^9,1) standard, (3,3,2^8,1) standard
        if rng.random() < 0.5: g = ('s', [perm[:4]] + [perm[4+2*i:6+2*i] for i in range(9)] + [[perm[22]]])
        else: g = ('s', [perm[:3], perm[3:6]] + [perm[6+2*i:8+2*i] for i in range(8)] + [[perm[22]]])
        cands = [(perm[0], perm[1]), (perm[0], perm[22]), (perm[6], perm[7])]
    S3 = place_S3(rng, cands)
    S = {3: S3}
    rem = [b for b in ALL if b not in S3]
    if rng.random() < 0.7:
        pm = rng.sample(rem, 10); S[5] = sorted(pm[:4]); S[7] = sorted(pm[4:])
    else:
        S[5] = sorted(rng.sample(ALL, 4)); S[7] = sorted(rng.sample(ALL, 6))
    sp = base_specs(S, rng, 0.1)
    sp[11] = g
    for q in (13, 17, 19):
        if rng.random() < 0.25: sp[q] = q_standard(q, S, rng)
    if rng.random() < 0.1: sp[23] = q_standard(23, S, rng)
    B = build(sp, rng)
    if rng.random() < 0.3: B.k[11] += 1      # one more level of 11 in the modulus, not live
    return B, 'f:' + way

def fam_two(rng):
    """11 with two live levels; first level standard"""
    perm = rng.sample(ALL, M)
    S = rand_S(rng)
    kind = rng.choice(['13', '12', '11+2', '11;2', '12;1'])
    if kind == '13':
        T = perm[:13]; inner = rng.choice([[3]+[1]*10, [2, 2]+[1]*9])
        g = None; singles = perm[13:]; outside = []
    elif kind == '12':
        T = perm[:12]; inner = [2]+[1]*10; singles = perm[13:]; outside = []; extra = perm[12:13]
    elif kind == '11+2':
        T = perm[:11]; inner = [1]*11; singles = perm[13:]; outside = []
    elif kind == '11;2':
        T = perm[:11]; inner = [1]*11; singles = perm[11:21]; outside = perm[21:]
    else:
        T = perm[:12]; inner = [2]+[1]*10; singles = perm[12:22]; outside = perm[22:]
    it = iter(T); ch = [[next(it) for _ in range(s)] for s in inner]
    Tn = ('s', ch)
    if kind == '13': g = ('s', [Tn] + [[b] for b in singles])
    elif kind == '12': g = ('s', [Tn, extra + [singles[0]]] + [[b] for b in singles[1:]])
    elif kind == '11+2': g = ('s', [Tn, perm[11:13]] + [[b] for b in singles])
    else: g = ('s', [('s', [T] + [[b] for b in singles]), outside])
    if kind in ('11;2', '12;1'):
        # live level 2 for the group, and the class T splits fully at level 3
        g = ('s', [('s', [Tn] + [[b] for b in singles]), outside])
    sp = base_specs(S, rng, 0.1)
    sp[11] = g
    for q in (13, 17):
        if rng.random() < 0.3: sp[q] = q_standard(q, S, rng)
    return build(sp, rng), 'two:' + kind

FAMS = {'random': fam_random, 'top': fam_top, 'e': fam_e, 'f': fam_f, 'two': fam_two}

def main():
    fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3]); maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    rng = random.Random(seed*1000003 + hash(fam) % 1 + sum(map(ord, fam)))
    t0 = time.time()
    n = 0; nf = 0; kinds = {}; notes = {}; infos = {}; best = 0; nonlive_above = 0; skipped = 0
    zne = {q: 0 for q in (11, 13, 17, 19, 23)}; xne = 0; ndisj = 0; ntwo = 0
    while time.time() - t0 < limit and n < maxn:
        try:
            B, kind = FAMS[fam](rng)
        except AssertionError as ex:
            skipped += 1; continue
        if any(single_structure(B, p) is None for p in (3, 5, 7)):
            skipped += 1; continue
        nd = 1
        for p, k in B.k.items(): nd *= k+1
        if nd > 3000: skipped += 1; continue
        D, X, fails = compare(B)
        n += 1
        kinds[kind] = kinds.get(kind, 0) + 1
        for x in D['notes']: notes[x] = notes.get(x, 0) + 1
        for q, s in D['info'].items():
            key = '%d %s' % (q, s.split(' level')[0] if s.startswith('not') else s.split(' ')[0])
            infos[key] = infos.get(key, 0) + 1
        for q in zne:
            if len(X['Z'][q]): zne[q] += 1
        if D['disj']: ndisj += 1
        if len(B.live_levels(11)) == 2: ntwo += 1
        if 13 in D.get('X', {}) and len(D['X'][13]): xne += 1
        nonlive_above += 1 if X['nonlive_above'] else 0
        nb = len(X['Bad'])
        best = max(best, nb)
        if nb > 947100:
            print('MORE THAN 947100:', nb, B.integers()); sys.stdout.flush()
        if fails:
            nf += 1
            print('FAILURE', kind, B.integers(), 'S', D['S'], 'levels', D['lev'], 'info', D['info'], fails); sys.stdout.flush()
    print('family', fam, 'seed', seed, 'multisets counted', n, 'skipped (not built)', skipped, 'failures', nf)
    print('  by kind', dict(sorted(kinds.items())))
    print('  situations met (predicted)', notes, '; structures', dict(sorted(infos.items())))
    print('  exact Z_q nonempty in', zne, 'multisets; S_3, S_5, S_7 pairwise disjoint in', ndisj, '; two live levels of 11 in', ntwo)
    print('  multisets with a nonempty exact set at a divisor whose exponent of some q >= 11 is NOT live and above a_q:', nonlive_above)
    print('  largest exact count', best, '; seconds %.0f' % (time.time() - t0))

if __name__ == '__main__':
    main()
