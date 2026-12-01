"""Role K23.  The description of the bad signings in the setting M for TWENTY-THREE elements (single structure at 3, 5
and 7), as a program that READS THE MULTISET (not the builder's plan), and builders of multisets.
predict(B, n): None if B is not in the setting M; otherwise boolean vectors over the signings with first sign + :
  W (Proposition M1);
  for each prime q of 11, 13, 17, 19, 23 with a live level, H[q] = the union over ALL subsets P of {3, 5, 7}, all signs e
    and all values s of the sets H_q(P; e; s) of Lemma H at the FIRST live level of q (the signings bad at q^(a_q) D(P));
  X = the two signings of Proposition X when B has one of its two configurations, else nothing;
  and, where the first live level of q has one full group with a single element, F[q] = the union of the admissible
    F_q(P; v, e) with P empty or a pair (the form of the twenty-one-element text), with the sizes by (q, P).
The functions first_split, single_structure, conj, digits_single, choose_elements are those of K21's setm21.py (read
and copied); everything else is written here."""
import random
import numpy as np
from itertools import product
import lib23, zq23
PR = (3, 5, 7); QS = (11, 13, 17, 19, 23)
def first_split(B, n, p):
    a = lib23.factor(n).get(p, 0)
    for j in range(1, a + 1):
        cl = lib23.classes(B, p ** j)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
    return None
def single_structure(B, n, p):
    fs = first_split(B, n, p)
    if fs is None: return None
    j, cl = fs
    if tuple(len(c) for c in cl) != (len(B) - p + 1,) + (1,) * (p - 1): return None
    return j, frozenset(c[0] for c in cl[1:])
def live_levels(B, n, q):
    """the live levels of q: (level, [(is_full, [subclasses])] for every group at that level)"""
    a = lib23.factor(n).get(q, 0); out = []
    for i in range(1, a + 1):
        groups = []; anyfull = False
        for g in lib23.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            full = len(sub) == q; anyfull |= full
            groups.append((full, sorted(sub.values(), key=lambda c: (-len(c), c))))
        if anyfull: out.append((i, groups))
    return out
def conj(m, conds):
    surv = None
    for items, target in conds:
        if len(items) == 0:
            if target != 0: return lib23.EMPTY
            continue
        if abs(target) > len(items) or (len(items) + target) % 2: return lib23.EMPTY
    for items, target in conds:
        if len(items) == 0: continue
        surv = lib23.where_form(m, list(items), [1] * len(items), target, surv)
        if surv.size == 0: return surv
    if surv is None: surv = np.arange(lib23.nsign(m), dtype=np.int64)
    return surv
def H_union(m, groups, Sp, sizes=None):
    """Lemma H: the union over P, e, s of {eps = e_p on S_p (p in P); sigma(C) = s_G [G full] + sum_(S_p in C) e_p p
    for every class C of the level}, over the P whose sets S_p are pairwise disjoint and lie each inside one class"""
    res = np.zeros(lib23.nsign(m), bool)
    subs = [(gi, si, set(c)) for gi, (full, ss) in enumerate(groups) for si, c in enumerate(ss)]
    fulls = [gi for gi, (full, ss) in enumerate(groups) if full]
    srange = []
    for gi in fulls:
        ss = groups[gi][1]
        if any(len(c) == 1 for c in ss): srange.append((1, -1))
        else:
            mx = max(len(c) for c in ss); srange.append(tuple(range(-mx, mx + 1)))
    for r in range(4):
        for P in [c for c in ((), (3,), (5,), (7,), (3, 5), (3, 7), (5, 7), (3, 5, 7)) if len(c) == r]:
            home = {}
            for p in P:
                hs = [(gi, si) for gi, si, c in subs if Sp[p] <= c]
                if hs: home[p] = hs[0]
            if len(home) < len(P): continue
            if any(Sp[p] & Sp[p2] for p in P for p2 in P if p < p2): continue
            cnt = 0
            for es in product((1, -1), repeat=len(P)):
                for sv in product(*srange):
                    sval = dict(zip(fulls, sv))
                    conds = [(sorted(Sp[p]), e * (p - 1)) for p, e in zip(P, es)]
                    for gi, (full, ss) in enumerate(groups):
                        for si, c in enumerate(ss):
                            conds.append((c, (sval[gi] if full else 0) + sum(e * p for p, e in zip(P, es) if home[p] == (gi, si))))
                    conds.sort(key=lambda c: -len(c[0]))
                    ix = conj(m, conds)
                    res[ix] = True; cnt += int(ix.size)
            if sizes is not None: sizes[P] = cnt       # signings with first sign +, summed over the sets
    return res
def events_q(m, S, Ts, Us, Sp, sizes):
    """the union of the admissible F_q(P; v, e), P empty or a pair (the form of K21); sizes[P] = (the sum of the sizes
    of its sets over all signings, the pieces of the two primes)"""
    res = np.zeros(lib23.nsign(m), bool)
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
        sizes[P] = (2 * cntP, {p: homes[p] for p in P})
    return res
def shape(lv):
    """(sizes of the subclasses of the full groups, sizes of the other occupied classes) of a level"""
    return (sorted([tuple(len(c) for c in ss) for full, ss in lv[1] if full], reverse=True), sorted([len(c) for full, ss in lv[1] if not full for c in ss], reverse=True))
def one_full(lv):
    """(S, Ts, Us) if the level has exactly one full group, else None"""
    fulls = [ss for full, ss in lv[1] if full]
    if len(fulls) != 1: return None
    S = [c[0] for c in fulls[0] if len(c) == 1]; Ts = [c for c in fulls[0] if len(c) >= 2]
    Us = [c for full, ss in lv[1] if not full for c in ss]
    return S, Ts, Us
def config_X(m, L, Sp):
    """Proposition X, read from the multiset: (name, the set N on which the two signings have the sign -v) or None"""
    if 11 not in L or 13 not in L: return None
    o11 = one_full(L[11]); o13 = one_full(L[13])
    if o11 is None or o13 is None: return None
    S11, T11, U11 = o11; S13, T13, U13 = o13
    if U11 or U13: return None
    S3 = set(Sp[3])
    t11 = sorted(map(sorted, T11)); t13 = sorted(map(sorted, T13))
    # Xi_1: 13 at ((10,2,1^11); 0) with the pair S_3; 11 at ((13,1^10); 0) with T_11 = S^13 u S_3
    if sorted(map(len, T13)) == [2, 10] and sorted(S3) in t13 and len(T11) == 1 and set(T11[0]) == set(S13) | S3:
        return 'Xi1', sorted(set(range(m)) - set(S13))
    # Xi_2: 13 at ((11,1^12); 0) with S_3 in T_13; 11 at ((12,2,1^9); 0) with the two classes S^13 and S_3
    if len(T13) == 1 and len(T13[0]) == 11 and S3 <= set(T13[0]) and t11 == sorted([sorted(S13), sorted(S3)]):
        return 'Xi2', sorted(set(T13[0]) - S3)
    return None
def predict(B, n):
    m = len(B); assert m % 2 == 1
    ss = {p: single_structure(B, n, p) for p in PR}
    if any(s is None for s in ss.values()): return None
    Sp = {p: ss[p][1] for p in PR}; lev = {p: ss[p][0] for p in PR}
    N = lib23.nsign(m); allel = list(range(m))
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
    out['H'] = {}; out['live'] = {}; out['nlive'] = {}; out['Hsizes'] = {}; out['F'] = {}; out['Fsizes'] = {}
    for q in QS:
        ll = live_levels(B, n, q)
        if not ll: out['H'][q] = np.zeros(N, bool); continue
        out['live'][q] = ll[0]; out['nlive'][q] = len(ll)
        out['Hsizes'][q] = {}
        out['H'][q] = H_union(m, ll[0][1], Sp, out['Hsizes'][q])
        of = one_full(ll[0])
        if of is not None and of[0]:
            out['Fsizes'][q] = {}
            out['F'][q] = events_q(m, of[0], of[1], of[2], Sp, out['Fsizes'][q])
    X = np.zeros(N, bool); cx = config_X(m, out['live'], Sp); out['configX'] = cx
    if cx is not None:
        neg = cx[1]
        # the signing with -v exactly on neg, in the half "first sign +": v = -1 if 0 is in neg, else +1
        negs = neg if 0 not in neg else sorted(set(range(m)) - set(neg))
        idx = sum(1 << (j - 1) for j in negs)
        X[idx] = True
    out['X'] = X
    allb = out['W'] | X
    for q in out['H']: allb |= out['H'][q]
    out['all'] = allb
    return out
# ------------------------------------------------------------------ builders
def digits_single(rng, m, p, a, S, level):
    base = rng.randrange(p ** (level - 1)) if level > 1 else 0
    digs = rng.sample(range(p), len(S) + 1)
    Sl = list(S); res = []
    for t in range(m):
        d = digs[1 + Sl.index(t)] if t in S else digs[0]
        r = base + d * p ** (level - 1)
        for l in range(level, a): r += rng.randrange(p) * p ** l
        res.append(r)
    return res
def digits_groups(rng, m, q, a, level, groups, deep=False):
    """residues modulo q^a: the groups (lists of subclasses, each a list of elements) are different classes modulo
    q^(level-1), the subclasses of a group different classes modulo q^level in it; the further digits are random;
    deep: a subclass of at least q elements takes q different digits at the next level (a later live level)"""
    assert level <= a and (len(groups) == 1 or level >= 2) and len(groups) < q
    res = [0] * m
    bases = rng.sample(range(q ** (level - 1)), len(groups))
    seen = set()
    for g, base in zip(groups, bases):
        assert len(g) <= q
        digs = rng.sample(range(q), len(g))
        for c, dg in zip(g, digs):
            for x in c:
                assert x not in seen; seen.add(x)
                res[x] = base + dg * q ** (level - 1)
    assert len(seen) == m
    for l in range(level, a):
        big = [c for g in groups for c in g if len(c) >= q] if (deep and l == level) else []
        fixed = {}
        if big:
            perm = rng.sample(range(q), q)
            for x, dg in zip(rng.sample(big[0], q), perm): fixed[x] = dg
        for x in range(m): res[x] += fixed.get(x, rng.randrange(q)) * q ** l
    return res
def choose_elements(rng, m, sizes_T, sizes_U, k, Ssets, want, prefer=None):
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
def std_groups(rng, q, pT, pU, singles):
    """one full group (the single elements and the T-pieces) and the U-pieces in one or two further groups"""
    groups = [[[s] for s in singles] + [list(t) for t in pT]]
    if pU:
        if len(pU) >= 2 and rng.random() < 0.4:
            h = rng.randrange(1, len(pU)); groups += [[list(u) for u in pU[:h]], [list(u) for u in pU[h:]]]
        else: groups.append([list(u) for u in pU])
    return groups
def random_structure(rng, q, m, allow_U):
    st = [s for s in zq23.structures(q, m) if allow_U or not s[2]]
    r = rng.random()
    if q in (11, 13) and r < 0.08: st = [s for s in st if s[0] <= 3] or st
    elif r < 0.25: st = [s for s in st if len(s[1]) <= 1] or st
    elif r < 0.5: st = [s for s in st if len(s[1]) <= 3] or st
    k, Ts, Us = rng.choice(st)
    if allow_U and rng.random() < 0.08:
        if Us and Us[-1] >= 3: Us = Us[:-1] + (Us[-1] - 1, 1)
    return k, Ts, Us
def pick_S(rng, m, disjoint):
    els = list(range(m)); rng.shuffle(els)
    if disjoint: return els[0:2], els[2:6], els[6:12]
    while True:
        S3 = rng.sample(range(m), 2); base = rng.sample(range(m), 8)
        S5 = rng.sample(base, 4) if rng.random() < 0.5 else rng.sample(range(m), 4)
        S7 = rng.sample(base, 6) if rng.random() < 0.5 else rng.sample(range(m), 6)
        if set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7): return S3, S5, S7
def assemble(rng, m, exps, Ss, qplans):
    """qplans: q -> (level, groups, deep); a prime q with exps[q] > 0 and no plan gets residues in few classes"""
    mods = []; cols = []
    for p, S in zip(PR, Ss):
        a = exps[p]; mods.append(p ** a); cols.append(digits_single(rng, m, p, a, set(S), rng.randint(1, a)))
    for q in QS:
        a = exps.get(q, 0)
        if not a: continue
        if q in qplans:
            level, groups, deep = qplans[q]
            cols.append(digits_groups(rng, m, q, a, level, groups, deep))
        else:
            pool = rng.sample(range(q ** a), rng.choice([1, 2, 3, q - 1])); cols.append([rng.choice(pool) for _ in range(m)])
        mods.append(q ** a)
    n = 1
    for x in mods: n *= x
    B = [lib23.crt([c[t] for c in cols], mods) for t in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B], n
