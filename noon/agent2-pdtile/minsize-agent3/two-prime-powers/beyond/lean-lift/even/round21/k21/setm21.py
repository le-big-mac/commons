"""Role K21.  The description of the bad signings in the setting M (twenty-one elements with the single structure at
3, 5 and 7), as a program that READS THE MULTISET (not the builder's plan), and builders of multisets.
predict(B, n): None if B is not in the setting M; otherwise a dict with boolean vectors over the signings with first
sign + : W (Proposition M1) and, for each prime q >= 11 with a live level, the union of the admissible F_q(P; v, e)
at the FIRST live level of q (Proposition M2).  The plan of the program is that of the nineteen-element text's
setm19.py (read); written again here on the index tables of lib21, with: the first live level and the number of live
levels of q (11 can have two at twenty-one), any number >= 1 of single elements of the full group, and builders that
reach every structure of zq21.structures, U-pieces of one element, and a second live level of 11."""
import random
import numpy as np
from itertools import product
import lib21, zq21
PR = (3, 5, 7); QS = (11, 13, 17, 19)
def first_split(B, n, p):
    a = lib21.factor(n).get(p, 0)
    for j in range(1, a + 1):
        cl = lib21.classes(B, p ** j)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
    return None
def single_structure(B, n, p):
    """(level, S_p) if B has the single structure at p, else None"""
    fs = first_split(B, n, p)
    if fs is None: return None
    j, cl = fs
    if tuple(len(c) for c in cl) != (len(B) - p + 1,) + (1,) * (p - 1): return None
    return j, frozenset(c[0] for c in cl[1:])
def live_levels(B, n, q):
    """the live levels of q, each with its full groups as (group, dict subclass -> elements)"""
    a = lib21.factor(n).get(q, 0); out = []
    for i in range(1, a + 1):
        fulls = []
        for g in lib21.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((g, sub))
        if fulls: out.append((i, fulls))
    return out
def first_live(B, n, q):
    """(level, single elements of the full group, its larger subclasses, the occupied subclasses of the elements
    outside it, number of live levels) for the first live level of q, or None"""
    ll = live_levels(B, n, q); m = len(B)
    if not ll: return None
    i, fulls = ll[0]
    assert len(fulls) == 1                      # two full groups need 2q > 21 elements
    g, sub = fulls[0]
    S = [c[0] for c in sub.values() if len(c) == 1]; Ts = [c for c in sub.values() if len(c) >= 2]
    assert len(S) >= 1
    outp = {}
    for t in range(m):
        if t not in g: outp.setdefault(B[t] % q ** i, []).append(t)
    return i, S, Ts, list(outp.values()), len(ll)
def conj(m, conds):
    """indices (first sign +) at which every (items, target) of conds holds: the signs on items add up to target"""
    surv = None
    for items, target in conds:
        if len(items) == 0:
            if target != 0: return lib21.EMPTY
            continue
        surv = lib21.where_form(m, list(items), [1] * len(items), target, surv)
        if surv.size == 0: return surv
    if surv is None: surv = np.arange(lib21.nsign(m), dtype=np.int64)
    return surv
def events_q(m, S, Ts, Us, Sp, sizes=None):
    """the union of the admissible F_q(P; v, e) as a boolean vector; Sp: dict p -> frozenset.  sizes[P] = (|F_q(P)|
    over all signings as the sum of the sizes of its sets, the pieces of the two primes)"""
    res = np.zeros(lib21.nsign(m), bool)
    pieces = [(t, 1) for t in Ts] + [(u, 0) for u in Us]
    Sset = set(S)
    def home(p):
        if Sp[p] & Sset: return None
        for j, (pc, isT) in enumerate(pieces):
            if Sp[p] <= set(pc): return j
        return None
    homes = {p: home(p) for p in Sp}
    Ps = [()]
    for P in ((3, 5), (3, 7), (5, 7)):
        if all(homes[p] is not None for p in P) and not (Sp[P[0]] & Sp[P[1]]): Ps.append(P)
    for P in Ps:
        cntP = 0
        for v in (1, -1):
            for es in product((1, -1), repeat=len(P)):
                conds = [(S, v * len(S))] + [(sorted(Sp[p]), e * (p - 1)) for p, e in zip(P, es)]
                for j, (pc, isT) in enumerate(pieces):
                    conds.append((pc, v * isT + sum(e * p for p, e in zip(P, es) if homes[p] == j)))
                ix = conj(m, conds)
                res[ix] = True; cntP += int(ix.size)
        if sizes is not None: sizes[P] = (2 * cntP, {p: homes[p] for p in P})
    return res
def predict(B, n):
    m = len(B); assert m % 2 == 1
    ss = {p: single_structure(B, n, p) for p in PR}
    if any(s is None for s in ss.values()): return None
    Sp = {p: ss[p][1] for p in PR}; lev = {p: ss[p][0] for p in PR}
    N = lib21.nsign(m); allel = list(range(m))
    out = {'S': Sp, 'lev': lev}
    W = np.zeros(N, bool); esz = {}
    for p in PR:
        c = 0
        for e in (1, -1):
            ix = conj(m, [(sorted(Sp[p]), e * (p - 1)), (allel, e * p)])
            W[ix] = True; c += ix.size
        esz[p] = 2 * c
    disjoint = not (Sp[3] & Sp[5] or Sp[3] & Sp[7] or Sp[5] & Sp[7])
    E357 = np.zeros(N, bool)
    if disjoint:
        for es in product((1, -1), repeat=3):
            ix = conj(m, [(sorted(Sp[p]), e * (p - 1)) for p, e in zip(PR, es)] + [(allel, 3 * es[0] + 5 * es[1] + 7 * es[2])])
            E357[ix] = True
    out['esz'] = esz; out['E357'] = E357; out['W'] = W | E357; out['disjoint'] = disjoint
    out['Wparts_disjoint'] = (int(W.sum()) * 2 == sum(esz.values())) and not (W & E357).any()
    out['Z'] = {}; out['live'] = {}; out['sizes'] = {}
    for q in QS:
        fl = first_live(B, n, q)
        if fl is None: out['Z'][q] = np.zeros(N, bool); continue
        i, S, Ts, Us, nlive = fl; out['live'][q] = fl
        out['sizes'][q] = {}
        out['Z'][q] = events_q(m, S, Ts, Us, Sp, out['sizes'][q])
    allb = out['W'].copy()
    for q in out['Z']: allb |= out['Z'][q]
    out['all'] = allb
    return out
# ------------------------------------------------------------------ builders
def digits_single(rng, m, p, a, S, level):
    """residues modulo p^a with the single structure at `level`: the elements of S alone in their classes"""
    base = rng.randrange(p ** (level - 1)) if level > 1 else 0
    digs = rng.sample(range(p), len(S) + 1)
    Sl = list(S); res = []
    for t in range(m):
        d = digs[1 + Sl.index(t)] if t in S else digs[0]
        r = base + d * p ** (level - 1)
        for l in range(level, a): r += rng.randrange(p) * p ** l
        res.append(r)
    return res
def digits_q(rng, m, q, a, pieces_T, pieces_U, singles, level, deep=False):
    """residues modulo q^a: at `level` (1 or 2) one full group with the single elements `singles` and the subclasses
    pieces_T (lists of elements); the elements of pieces_U outside it (level 2 only), each list one class modulo q^2
    (two lists may fall into one class by chance: the test reads the multiset).  deep: at the next level the first
    T-piece, if it has exactly q elements, takes q different digits (a second live level)."""
    res = [0] * m
    assert len(pieces_T) + len(singles) == q
    digs = rng.sample(range(q), q); j = 0
    if level == 1:
        assert not pieces_U
        for T in pieces_T:
            for x in T: res[x] = digs[j]
            j += 1
        for x in singles: res[x] = digs[j]; j += 1
    else:
        assert a >= 2
        d1 = rng.sample(range(q), 3)
        for T in pieces_T:
            for x in T: res[x] = d1[0] + q * digs[j]
            j += 1
        for x in singles: res[x] = d1[0] + q * digs[j]; j += 1
        for U in pieces_U:
            c = rng.choice(d1[1:]); dg = rng.randrange(q)
            for x in U: res[x] = c + q * dg
    for l in range(level, a):
        if deep and l == level and pieces_T and len(pieces_T[0]) == q:
            perm = rng.sample(range(q), q)
            for x, dg in zip(pieces_T[0], perm): res[x] += dg * q ** l
            for x in range(m):
                if x not in pieces_T[0]: res[x] += rng.randrange(q) * q ** l
        else:
            for x in range(m): res[x] += rng.randrange(q) * q ** l
    return res
def choose_elements(rng, m, sizes_T, sizes_U, k, Ssets, want, prefer=None):
    """distribute the m elements over the pieces of the given sizes and k single elements; want: for each of the
    sets in Ssets a piece index (T-pieces first) or None; a wanted set goes into its piece whole if there is room;
    prefer: elements that are taken first when the pieces are filled up"""
    sizes = list(sizes_T) + list(sizes_U); cont = [[] for _ in sizes]; used = set()
    for S, j in zip(Ssets, want):
        if j is None or j >= len(sizes): continue
        new = [x for x in S if x not in used]
        if any(x in used for x in S) and not all(x in cont[j] or x not in used for x in S): continue
        if len(cont[j]) + len(new) > sizes[j]: continue
        cont[j] += new; used |= set(new)
    rest = [x for x in range(m) if x not in used]; rng.shuffle(rest)
    if prefer is not None: rest = [x for x in rest if x in prefer] + [x for x in rest if x not in prefer]
    for j in range(len(sizes)):
        need = sizes[j] - len(cont[j]); cont[j] += rest[:need]; rest = rest[need:]
    assert len(rest) == k
    return cont[:len(sizes_T)], cont[len(sizes_T):], rest
def random_structure(rng, q, m, allow_U):
    st = [s for s in zq21.structures(q, m) if allow_U or not s[2]]
    r = rng.random()
    if q == 11 and r < 0.08: st = [s for s in st if s[0] <= 2] or st        # one or two single elements in the full group of 11
    elif r < 0.25: st = [s for s in st if len(s[1]) <= 1] or st
    elif r < 0.5: st = [s for s in st if len(s[1]) <= 3] or st
    k, Ts, Us = rng.choice(st)
    if allow_U and rng.random() < 0.08:                 # a U-piece of one element
        if Us and Us[-1] >= 3: Us = Us[:-1] + (Us[-1] - 1, 1)
    return k, Ts, Us
def build(rng, exps, disjoint=True, plans=None, m=21, wantp=0.6):
    """a multiset of m elements in the setting M on n = prod p^exps[p]; plans: q -> (level, k, Ts, Us, want, deep) or
    (level, k, Ts, Us, want, deep, 'avoid11') with want a triple of piece indices or None for S_3, S_5, S_7; with
    'avoid11' the pieces of q are filled up first with elements outside the first T-piece of 11; returns (B, n)"""
    T11 = None
    els = list(range(m)); rng.shuffle(els)
    if disjoint: S3, S5, S7 = els[0:2], els[2:6], els[6:12]
    else:
        while True:
            S3 = rng.sample(range(m), 2)
            base = rng.sample(range(m), 8)
            S5 = rng.sample(base, 4) if rng.random() < 0.5 else rng.sample(range(m), 4)
            S7 = rng.sample(base, 6) if rng.random() < 0.5 else rng.sample(range(m), 6)
            if set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7): break
    mods = []; cols = []
    for p, S in ((3, S3), (5, S5), (7, S7)):
        a = exps[p]; mods.append(p ** a); cols.append(digits_single(rng, m, p, a, set(S), rng.randint(1, a)))
    for q in QS:
        a = exps.get(q, 0)
        if not a: continue
        prefer = None
        if plans and q in plans:
            level, k, Ts, Us, want, deep = plans[q][:6]
            if len(plans[q]) > 6 and T11 is not None: prefer = set(range(m)) - set(T11)
        else:
            level = 2 if (a >= 2 and rng.random() < 0.5) else 1
            k, Ts, Us = random_structure(rng, q, m, level == 2)
            npc = len(Ts) + len(Us)
            want = tuple(rng.randrange(npc) if (npc and rng.random() < wantp) else None for _ in range(3))
            if npc and rng.random() < 0.5: j0 = rng.randrange(npc); want = tuple(j0 if rng.random() < 0.8 else w for w in want)
            deep = rng.random() < 0.5
        sizes_T = list(Ts); sizes_U = list(Us)
        pT, pU, singles = choose_elements(rng, m, sizes_T, sizes_U, k, (S3, S5, S7), want, prefer)
        if q == 11 and pT: T11 = pT[0]
        mods.append(q ** a); cols.append(digits_q(rng, m, q, a, pT, pU, singles, level, deep))
    n = 1
    for x in mods: n *= x
    B = [lib21.crt([c[t] for c in cols], mods) for t in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B], n
