# Referee's reader of the setting M and of the predicted sets, written from the text's definitions (part 1 of K21).
# Everything is READ from the multiset (the builder's plan is not used).
import itertools
import numpy as np
import cnt


def classes(B, idx, mod):
    cl = {}
    for i in idx:
        cl.setdefault(B[i] % mod, []).append(i)
    return cl


def single_structure(B, n, p):
    """(i_p, S_p, T_p) or None: the first level at which B meets more than one class modulo p^i has one class of at
    least two elements and p - 1 classes of exactly one element."""
    i = 1
    allidx = range(len(B))
    while n % p ** i == 0:
        cl = classes(B, allidx, p ** i)
        if len(cl) > 1:
            sizes = sorted(len(v) for v in cl.values())
            if len(cl) == p and sizes[:-1] == [1] * (p - 1) and sizes[-1] >= 2:
                S = sorted(v[0] for v in cl.values() if len(v) == 1)
                T = sorted(max(cl.values(), key=len))
                return i, S, T
            return None
        i += 1
    return None


def live_levels(B, n, q):
    """list of (level, list of full groups) for the live levels of q"""
    out = []
    i = 1
    allidx = range(len(B))
    while n % q ** i == 0:
        full = []
        for g in classes(B, allidx, q ** (i - 1)).values():
            sub = classes(B, g, q ** i)
            if len(sub) == q:
                full.append((g, sub))
        if full:
            out.append((i, full))
        i += 1
    return out


class Setting:
    def __init__(self, B, n):
        self.B, self.n = B, n
        self.ok = True
        self.S, self.T, self.lev = {}, {}, {}
        for p in (3, 5, 7):
            r = single_structure(B, n, p)
            if r is None:
                self.ok = False
                return
            self.lev[p], self.S[p], self.T[p] = r
        self.disjoint = all(not set(self.S[a]) & set(self.S[b]) for a, b in ((3, 5), (3, 7), (5, 7)))
        self.q = {}
        for q in (11, 13, 17, 19):
            ll = live_levels(B, n, q)
            if not ll:
                self.q[q] = None
                continue
            a, full = ll[0]
            assert len(full) == 1, "Lemma A (A2): one full group"
            g, sub = full[0]
            singles = sorted(v[0] for v in sub.values() if len(v) == 1)
            assert len(singles) >= 2 * q - 21 and len(singles) >= 1, "Lemma A (A2): single elements"
            tp = [sorted(v) for v in sub.values() if len(v) >= 2]
            outside = [i for i in range(len(B)) if i not in set(g)]
            up = [sorted(v) for v in classes(B, outside, q ** a).values()]
            self.q[q] = dict(a=a, G=sorted(g), singles=singles, T=tp, U=up, levels=[l for l, _ in ll],
                             sizes=tuple(sorted((len(v) for v in sub.values()), reverse=True)),
                             usizes=tuple(sorted((len(u) for u in up), reverse=True)))
            if q == 11:
                assert len(ll) <= 2, "Lemma A (A1)"
                if len(ll) == 2:
                    assert self.q[q]["sizes"] == (11,) + (1,) * 10 and not outside, "Lemma A (A3): the structure"
            else:
                assert len(ll) <= 1, "Lemma A (A1)"
        for q in (23, 29, 31):
            assert not live_levels(B, n, q), "Lemma A (A1): no live level of a prime >= 23"

    def struct(self, q):
        d = self.q[q]
        return None if d is None else (d["sizes"], d["usizes"])

    def admissible(self, q, P):
        d = self.q[q]
        pieces = d["T"] + d["U"]
        for a, b in itertools.combinations(P, 2):
            if set(self.S[a]) & set(self.S[b]):
                return False
        for p in P:
            if set(self.S[p]) & set(d["singles"]):
                return False
            if not any(set(self.S[p]) <= set(pc) for pc in pieces):
                return False
        return True


def col_sum(sg, idx):
    if len(idx) == 0:
        return np.zeros(sg.N, dtype=np.float32)
    return sg.M[:, list(idx)].sum(axis=1)


def predicted_W(sg, st):
    total = sg.M.sum(axis=1)
    parts = {}
    for p in (3, 5, 7):
        s = col_sum(sg, st.S[p])
        m = np.zeros(sg.N, dtype=bool)
        for e in (1, -1):
            m |= (s == e * len(st.S[p])) & (total == e * p)
        parts[p] = m
    m = np.zeros(sg.N, dtype=bool)
    if st.disjoint:
        s3, s5, s7 = (col_sum(sg, st.S[p]) for p in (3, 5, 7))
        for e3, e5, e7 in itertools.product((1, -1), repeat=3):
            m |= (s3 == 2 * e3) & (s5 == 4 * e5) & (s7 == 6 * e7) & (total == 3 * e3 + 5 * e5 + 7 * e7)
    parts[357] = m
    return parts


def predicted_Z(sg, st, q):
    """dictionary P -> mask of the union over v, e of F_q(P; v, e), for every ADMISSIBLE P (all eight subsets tried)"""
    d = st.q[q]
    out = {}
    if d is None:
        return out
    ssum = col_sum(sg, d["singles"])
    psum = [(pc, col_sum(sg, pc), True) for pc in d["T"]] + [(pc, col_sum(sg, pc), False) for pc in d["U"]]
    for r in range(4):
        for P in itertools.combinations((3, 5, 7), r):
            if not st.admissible(q, P):
                continue
            sp = {p: col_sum(sg, st.S[p]) for p in P}
            m = np.zeros(sg.N, dtype=bool)
            for v in (1, -1):
                for e in itertools.product((1, -1), repeat=r):
                    ee = dict(zip(P, e))
                    mm = ssum == v * len(d["singles"])
                    for p in P:
                        mm &= sp[p] == ee[p] * len(st.S[p])
                    for pc, s, isT in psum:
                        target = (v if isT else 0) + sum(ee[p] * p for p in P if set(st.S[p]) <= set(pc))
                        mm &= s == target
                    m |= mm
            out[P] = m
    return out


def exact_sets(sg, B, n):
    """bad set by divisor; then W (primes among 3, 5, 7), Z_q (largest prime q, all levels live), the rest"""
    ds = [d for d in cnt.divisors(n) if d > 1]
    live = {}
    for p in cnt.factor(n):
        live[p] = set(l for l, _ in live_levels(B, n, p))
    W = np.zeros(sg.N, dtype=bool)
    Z = {q: np.zeros(sg.N, dtype=bool) for q in (11, 13, 17, 19)}
    rest = np.zeros(sg.N, dtype=bool)
    per = {}
    later11 = 0
    for d in ds:
        s = cnt.bad_at(sg, [b % d for b in B], d)
        if not len(s):
            continue
        per[d] = s
        f = cnt.factor(d)
        big = max(f)
        if big <= 7:
            W[s] = True
        elif big <= 19 and all(e in live[p] for p, e in f.items()):
            Z[big][s] = True
        else:
            rest[s] = True
        if 11 in f and len(live[11]) == 2 and f[11] == max(live[11]):
            later11 += len(s)
    return W, Z, rest, per, later11
