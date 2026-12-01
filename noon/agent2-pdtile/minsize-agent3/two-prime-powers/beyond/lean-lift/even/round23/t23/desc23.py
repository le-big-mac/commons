"""Role T23.  The description of the bad signings of twenty-three elements in the setting M (the single structure at 3,
at 5 and at 7), as a program that READS THE MULTISET: Propositions M1 and M2 of the text.  Written for this text; the
plan follows the twenty-one-element text's setm21.py (function events_q there), with what is new at twenty-three:
  the prime 23 (the two signings with twenty-three equal signs);
  the prime 11 with two full groups at its first live level, or with a full group without a single element (the sets X11);
  the prime 13 with a piece on which 11 is live (the sets X13).
predict(B, n) returns None outside the setting M; otherwise boolean vectors over the signings with first sign +."""
import numpy as np
from itertools import product
import lib23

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
    return frozenset(c[0] for c in cl[1:])
def live_levels(B, n, q):
    """list of (level, list of full groups); a full group is (elements, dict residue -> elements)"""
    a = lib23.factor(n).get(q, 0); out = []
    for i in range(1, a + 1):
        fulls = []
        for g in lib23.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((g, sub))
        if fulls: out.append((i, fulls))
    return out
def col(A, s, v): return A[:, s] == v
def sig(A, plus, m=23):
    """the boolean vector of the one signing (up to the common sign) that is constant on `plus` and the opposite elsewhere"""
    ok = np.ones(A.shape[0], bool); v0 = 1 if 0 in plus else -1
    for t in range(m): ok &= A[:, t] == (v0 if t in plus else -v0)
    return ok
def events_q(A, q, S, Ts, Us, Sp, info):
    """the union of the admissible F_q(P; v, e), P empty or a pair"""
    res = np.zeros(A.shape[0], bool)
    if any(len(u) == 1 for u in Us): return res
    pieces = [(t, 1) for t in Ts] + [(u, 0) for u in Us]; Sset = set(S)
    def home(p):
        if Sp[p] & Sset: return None
        for j, (pc, isT) in enumerate(pieces):
            if Sp[p] <= set(pc): return j
        return None
    homes = {p: home(p) for p in Sp}
    Ps = [()]
    for P in ((3, 5), (3, 7), (5, 7)):
        if all(homes[p] is not None for p in P) and not (Sp[P[0]] & Sp[P[1]]): Ps.append(P)
    psum = [A[:, pc].sum(axis=1, dtype=np.int16) for pc, isT in pieces]
    for P in Ps:
        cnt = 0
        for v in (1, -1):
            okv = np.ones(A.shape[0], bool)
            for s in S: okv &= A[:, s] == v
            for es in product((1, -1), repeat=len(P)):
                ok = okv.copy()
                for p, e in zip(P, es):
                    for s in Sp[p]: ok &= A[:, s] == e
                for j, (pc, isT) in enumerate(pieces):
                    ok &= psum[j] == v * isT + sum(e * p for p, e in zip(P, es) if homes[p] == j)
                res |= ok; cnt += int(ok.sum())
        info[P] = 2 * cnt
    return res
def predict(B, n):
    m = len(B); assert m == 23
    Sp = {p: single_structure(B, n, p) for p in (3, 5, 7)}
    if any(s is None for s in Sp.values()): return None
    A = lib23.signs(m); tot = A.sum(axis=1, dtype=np.int16)
    out = {'S': Sp, 'Z': {}, 'X': {}, 'info': {}, 'struct': {}}
    W = np.zeros(A.shape[0], bool)
    for p in (3, 5, 7):
        for e in (1, -1):
            ok = tot == e * p
            for s in Sp[p]: ok &= A[:, s] == e
            W |= ok
    disjoint = not (Sp[3] & Sp[5] or Sp[3] & Sp[7] or Sp[5] & Sp[7])
    E357 = np.zeros(A.shape[0], bool)
    if disjoint:
        for es in product((1, -1), repeat=3):
            ok = tot == 3 * es[0] + 5 * es[1] + 7 * es[2]
            for p, e in zip((3, 5, 7), es):
                for s in Sp[p]: ok &= A[:, s] == e
            E357 |= ok
    out['W'] = W | E357; out['E357'] = E357; out['disjoint'] = disjoint
    primes = [q for q in lib23.factor(n) if q >= 11]
    for q in primes:
        out['Z'][q] = np.zeros(A.shape[0], bool); out['X'][q] = np.zeros(A.shape[0], bool)
        ll = live_levels(B, n, q)
        if not ll: continue
        i, fulls = ll[0]                                   # the first live level
        if len(fulls) == 1 and any(len(c) == 1 for c in fulls[0][1].values()):
            g, sub = fulls[0]
            S = [c[0] for c in sub.values() if len(c) == 1]; Ts = [c for c in sub.values() if len(c) >= 2]
            o = {}
            for t in range(m):
                if t not in g: o.setdefault(B[t] % q ** i, []).append(t)
            Us = list(o.values())
            out['struct'][q] = (len(S), tuple(sorted((len(t) for t in Ts), reverse=True)), tuple(sorted((len(u) for u in Us), reverse=True)))
            out['info'][q] = {}
            if q == 23:
                out['Z'][q] = sig(A, set(range(m)))        # (1^23): the signings with twenty-three equal signs
            else:
                out['Z'][q] = events_q(A, q, S, Ts, Us, Sp, out['info'][q])
            if q == 13 and not Us:                         # X13: a piece of 13 on which 11 is live
                sz = sorted(len(t) for t in Ts)
                if sz == [11] or (sz == [2, 10] and any(set(t) == set(Sp[3]) for t in Ts)):
                    big = [t for t in Ts if len(t) >= 10][0]
                    one = set(S) | (set(Sp[3]) if sz == [11] else set())     # the elements that must share a class modulo 11^b
                    rest = [t for t in big if t not in Sp[3]] if sz == [11] else list(big)
                    okS3 = set(Sp[3]) <= set(big) if sz == [11] else True
                    for b in range(1, lib23.factor(n).get(11, 0) + 1):
                        if not okS3: break
                        if len(lib23.classes(B, 11 ** (b - 1))) != 1: continue
                        cl = lib23.classes(B, 11 ** b)
                        cls = sorted((sorted(c) for c in cl.values()), key=len)
                        if sz == [11]:
                            # classes: S^13 (twelve), S_3 (two), nine single elements
                            want = sorted([sorted(S), sorted(Sp[3])] + [[t] for t in rest], key=len)
                            plus = set(S) | set(Sp[3])
                        else:
                            # classes: S^13 with S_3 (thirteen), ten single elements
                            want = sorted([sorted(set(S) | set(Sp[3]))] + [[t] for t in rest], key=len)
                            plus = set(S)
                        if sorted(map(tuple, cls)) == sorted(map(tuple, want)):
                            out['X'][q] |= sig(A, plus)
        elif q == 11:
            out['struct'][q] = ('special', tuple(tuple(sorted((len(c) for c in sub.values()), reverse=True)) for g, sub in fulls))
            ingroups = set(t for g, sub in fulls for t in g)
            if len(ingroups) == m and len(fulls) == 2:
                # two full groups (2,1^10) and (1^11): if the pair is S_3: -v1 on S_3, v1 on the rest of its group, v2 on the other group
                for g, sub in fulls:
                    pair = [c for c in sub.values() if len(c) == 2]
                    if pair and set(pair[0]) == set(Sp[3]):
                        other = [g2 for g2, s2 in fulls if g2 is not g][0]
                        out['X'][q] |= sig(A, set(Sp[3]))                    # v2 = v1
                        out['X'][q] |= sig(A, set(Sp[3]) | set(other))       # v2 = -v1
            elif len(ingroups) == m and len(fulls) == 1:
                # (3,2^10): if S_3 lies in the class of three
                g, sub = fulls[0]
                tri = [c for c in sub.values() if len(c) == 3][0]; pairs = [c for c in sub.values() if len(c) == 2]
                if set(Sp[3]) <= set(tri):
                    ok = np.zeros(A.shape[0], bool)
                    for e in (1, -1):
                        o1 = np.ones(A.shape[0], bool)
                        for t in tri: o1 &= A[:, t] == e
                        for pc in pairs: o1 &= A[:, pc[0]] != A[:, pc[1]]
                        ok |= o1
                    out['X'][q] |= ok
                    out['X'][q] |= sig(A, set(Sp[3]))
    allb = out['W'].copy()
    for q in primes: allb |= out['Z'][q]; allb |= out['X'][q]
    out['all'] = allb
    return out
def crt_build(cols):
    """cols: dict modulus -> list of residues (one for each element); returns (B, n)"""
    mods = list(cols); n = 1
    for x in mods: n *= x
    m = len(cols[mods[0]])
    return [lib23.crt([cols[x][t] for x in mods], mods) for t in range(m)], n
