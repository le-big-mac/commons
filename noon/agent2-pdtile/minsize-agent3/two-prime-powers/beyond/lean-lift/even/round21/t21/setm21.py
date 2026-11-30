"""Role T21 (the nineteen-element text's setm19.py, copied; lib21 for lib19, zq21 for zq19, and twenty-one for the default number of elements).  The description of the bad signings in the setting M (nineteen elements with the single structure at
3, 5 and 7), as a program that reads the multiset (not the builder's plan), and builders of multisets.
predict(B, n): None if B is not in the setting M; otherwise a dict with the boolean vectors (signings with first
sign +) of the events of Propositions M1 and M2:  W (bad at a divisor built from 3, 5, 7)  and, for each prime
q >= 11 with a live level, the union of the F_q(P; v, e)."""
import random
import numpy as np
from itertools import product
import lib21 as lib19
def first_split(B, n, p):
    """(level, classes as lists of indices, largest first) at the first level at which B meets more than one class
    modulo a power of p; None if it never does"""
    a = lib19.factor(n).get(p, 0)
    for j in range(1, a + 1):
        cl = lib19.classes(B, p ** j)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
    return None
def single_structure(B, n, p):
    """the set S_p if B has the single structure at p (one class of 19 - p + 1 elements and p - 1 single elements at
    the first level at which it splits), else None"""
    fs = first_split(B, n, p)
    if fs is None: return None
    j, cl = fs
    if tuple(len(c) for c in cl) != (len(B) - p + 1,) + (1,) * (p - 1): return None
    return frozenset(c[0] for c in cl[1:])
def live_level(B, n, q):
    """for q >= 11: (level, single elements of the full group, its larger subclasses, the occupied subclasses of the
    elements outside it) for the live level of q, or None"""
    a = lib19.factor(n).get(q, 0); m = len(B)
    for i in range(1, a + 1):
        fulls = []
        groups = lib19.classes(B, q ** (i - 1))
        for g in groups.values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((g, sub))
        if fulls:
            assert len(fulls) == 1
            g, sub = fulls[0]
            S = [c[0] for c in sub.values() if len(c) == 1]; Ts = [c for c in sub.values() if len(c) >= 2]
            out = {}
            for t in range(m):
                if t not in g: out.setdefault(B[t] % q ** i, []).append(t)
            Us = list(out.values())
            return i, S, Ts, Us
    return None
def events_q(A, S, Ts, Us, Sp, sizes=None):
    """the union of the F_q(P; v, e) as a boolean vector over the rows of A; Sp: dict p -> frozenset (the primes of
    3, 5, 7 at which the multiset has the single structure)"""
    res = np.zeros(A.shape[0], bool)
    if any(len(u) == 1 for u in Us): return res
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
        if all(p in Sp and homes[p] is not None for p in P) and not (Sp[P[0]] & Sp[P[1]]): Ps.append(P)
    for P in Ps:
        cntP = 0
        for v in (1, -1):
            for es in product((1, -1), repeat=len(P)):
                ok = np.ones(A.shape[0], bool)
                for s in S: ok &= A[:, s] == v
                for p, e in zip(P, es):
                    for s in Sp[p]: ok &= A[:, s] == e
                for j, (pc, isT) in enumerate(pieces):
                    target = v * isT + sum(e * p for p, e in zip(P, es) if homes[p] == j)
                    ok &= A[:, pc].sum(axis=1) == target
                res |= ok; cntP += int(ok.sum())
        if sizes is not None: sizes[P] = (2 * cntP, {p: homes[p] for p in P})     # |F_q(P)| over all signings, and the pieces
    return res
def predict(B, n):
    m = len(B); assert m % 2 == 1
    Sp = {p: single_structure(B, n, p) for p in (3, 5, 7)}
    if any(s is None for s in Sp.values()): return None
    A = lib19.signs(m); tot = A.sum(axis=1)
    out = {'S': Sp}
    W = np.zeros(A.shape[0], bool); parts = {}
    for p in (3, 5, 7):
        for e in (1, -1):
            ok = tot == e * p
            for s in Sp[p]: ok &= A[:, s] == e
            parts[(p, e)] = ok; W |= ok
    disjoint = not (Sp[3] & Sp[5] or Sp[3] & Sp[7] or Sp[5] & Sp[7])
    E357 = np.zeros(A.shape[0], bool)
    if disjoint:
        for es in product((1, -1), repeat=3):
            ok = tot == 3 * es[0] + 5 * es[1] + 7 * es[2]
            for p, e in zip((3, 5, 7), es):
                for s in Sp[p]: ok &= A[:, s] == e
            E357 |= ok
    out['W1'] = W.copy(); out['E357'] = E357; out['W'] = W | E357; out['disjoint'] = disjoint
    out['Z'] = {}; out['live'] = {}
    for q in (11, 13, 17, 19):
        ll = live_level(B, n, q)
        if ll is None: out['Z'][q] = np.zeros(A.shape[0], bool); continue
        i, S, Ts, Us = ll; out['live'][q] = (i, S, Ts, Us)
        out.setdefault('sizes', {})[q] = {}
        out['Z'][q] = events_q(A, S, Ts, Us, Sp, out['sizes'][q])
    allb = out['W'].copy()
    for q in out['Z']: allb |= out['Z'][q]
    out['all'] = allb
    return out
# ------------------------------------------------------------------ builders
def digits_single(rng, m, p, a, S, level):
    """residues modulo p^a with the single structure at `level`: the elements of S alone in their classes"""
    base = rng.randrange(p ** (level - 1)) if level > 1 else 0
    digs = rng.sample(range(p), len(S) + 1)
    res = []
    Sl = list(S)
    for t in range(m):
        d = digs[1 + Sl.index(t)] if t in S else digs[0]
        r = base + d * p ** (level - 1)
        for l in range(level, a): r += rng.randrange(p) * p ** l
        res.append(r)
    return res
def digits_q(rng, m, q, a, order, plan):
    """residues modulo q^a (a = 1 or 2) by a plan: plan = (level, k, Ts, Us) -- at `level` a group of k single
    elements and subclasses of the sizes Ts, the remaining elements outside it in subclasses of the sizes Us; the
    elements are taken in the given order: first the Ts, then the Us, then the single elements"""
    level, k, Ts, Us = plan
    res = [0] * m; pos = 0
    if level == 1:
        assert not Us
        digs = rng.sample(range(q), len(Ts) + k); j = 0
        for t in Ts:
            for x in order[pos:pos + t]: res[x] = digs[j]
            pos += t; j += 1
        for x in order[pos:]: res[x] = digs[j]; j += 1
        if a == 2:
            for x in range(m): res[x] += q * rng.randrange(q)
        return res
    assert a == 2
    d1 = rng.sample(range(q), 3)                      # the group, and up to two other classes modulo q
    digs = rng.sample(range(q), len(Ts) + k); j = 0
    for t in Ts:
        for x in order[pos:pos + t]: res[x] = d1[0] + q * digs[j]
        pos += t; j += 1
    for u in Us:
        c = rng.choice(d1[1:]); dg = rng.randrange(q)
        for x in order[pos:pos + u]: res[x] = c + q * dg
        pos += u
    for x in order[pos:]: res[x] = d1[0] + q * digs[j]; j += 1
    return res
def random_plan(rng, m, q, a):
    """a random plan for the prime q >= 11"""
    from zq21 import parts_min2
    if rng.random() < 0.3 and m - q + 1 >= 2: return (1, q - 1, (m - q + 1,), ())      # the single structure of q
    level = 2 if (a == 2 and rng.random() < 0.4) else 1
    for _ in range(1000):
        r = rng.choice([0, 1, 1, 1, 2, 2, 3]) ; k = q - r
        if k < 1 or k + 2 * r > m: continue
        if level == 1:
            tsum = m - k
            cands = [p for p in parts_min2(tsum) if len(p) == r] if r else ([()] if tsum == 0 else [])
            if not cands: continue
            return (1, k, rng.choice(cands), ())
        tsum = rng.randint(2 * r, m - k) if r else 0
        cands = [p for p in parts_min2(tsum) if len(p) == r] if r else [()]
        if not cands: continue
        R = m - k - tsum
        if R == 0: us = ()
        else:
            cu = list(parts_min2(R)) if rng.random() < 0.85 else [(R,)] if R == 1 else [(1,) + p for p in parts_min2(R - 1)] or [(R,)]
            if not cu: continue
            us = rng.choice(cu)
        return (2, k, rng.choice(cands), us)
    return (1, q - 1, (m - q + 1,), ()) if m - q + 1 >= 2 else (1, q, (), ())
def build(rng, exps, disjoint=True, bias=0.6, plans=None, m=21):
    """a multiset of nineteen elements in the setting M on n = prod p^exps[p]; returns (B, n)"""
    els = list(range(m)); rng.shuffle(els)
    if disjoint: S3, S5, S7 = set(els[0:2]), set(els[2:6]), set(els[6:12])
    else:
        S3 = set(rng.sample(range(m), 2)); S5 = set(rng.sample(range(m), 4)); S7 = set(rng.sample(range(m), 6))
    mods = []; cols = []
    for p, S in ((3, S3), (5, S5), (7, S7)):
        a = exps[p]; mods.append(p ** a); cols.append(digits_single(rng, m, p, a, S, rng.randint(1, a)))
    for q in (11, 13, 17, 19):
        a = exps.get(q, 0)
        if not a: continue
        plan = plans[q] if plans and q in plans else random_plan(rng, m, q, a)
        if rng.random() < bias:
            front = rng.choice([list(S3) + list(S5), list(S3) + list(S5), list(S3) + list(S5), list(S3) + list(S7), list(S5) + list(S7), list(S3), list(S5), list(S3) + list(S5) + list(S7)])
            front = list(dict.fromkeys(front)); rng.shuffle(front); rest = [x for x in range(m) if x not in front]; rng.shuffle(rest); order = front + rest
        else:
            order = list(range(m)); rng.shuffle(order)
        mods.append(q ** a); cols.append(digits_q(rng, m, q, a, order, plan))
    n = 1
    for x in mods: n *= x
    B = [lib19.crt([c[t] for c in cols], mods) for t in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B], n
