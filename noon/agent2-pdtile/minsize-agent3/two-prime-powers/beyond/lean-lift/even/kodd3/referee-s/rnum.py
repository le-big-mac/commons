"""Referee's own recomputation of the case lists of Theorem 6 (text 2.4), written from the text's definitions.
usage: rnum.py list 5,7,11,13 [5,7,11,13,19 ...]   -> m(S_k) over all configurations, and the least over the non-perfect ones
       rnum.py group2                               -> the 66 cases for 23 added to S_6
Exact fractions throughout."""
import sys, itertools, time
from fractions import Fraction as Fr

def f(p): return Fr(1, 2 ** (p - 2))

def kfam_def(V):
    """K_fam from the definition: F random (p in F w.p. f_p), signs e_p uniform; expected number of different sums over odd T of F."""
    V = tuple(V); tot = Fr(0)
    for mask in range(1, 1 << len(V)):
        F = [V[i] for i in range(len(V)) if mask >> i & 1]
        pr = Fr(1)
        for i, p in enumerate(V): pr *= f(p) if mask >> i & 1 else 1 - f(p)
        cnt = 0
        for signs in itertools.product((1, -1), repeat=len(F)):
            sums = set()
            for tm in range(1, 1 << len(F)):
                if bin(tm).count("1") % 2 == 1:
                    sums.add(sum(signs[i] * F[i] for i in range(len(F)) if tm >> i & 1))
            cnt += len(sums)
        tot += pr * Fr(cnt, 2 ** len(F))
    return tot

_kf = {}
def kfam(V):
    """the same by: (1/2) E[number of subset sums of F; F nonempty] (proved equal by the referee; checked below on small sets)."""
    V = tuple(sorted(V))
    if V in _kf: return _kf[V]
    n = len(V); tot = Fr(0)
    # subset sums via dp over masks
    sumsets = [frozenset([0])] * (1 << n)
    for mask in range(1, 1 << n):
        low = mask & -mask; i = low.bit_length() - 1; rest = mask ^ low
        s = sumsets[rest]; sumsets[mask] = s | frozenset(x + V[i] for x in s)
    for mask in range(1, 1 << n):
        pr = Fr(1)
        for i, p in enumerate(V): pr *= f(p) if mask >> i & 1 else 1 - f(p)
        tot += pr * len(sumsets[mask])
    _kf[V] = tot / 2
    return _kf[V]

def w(U):
    if len(U) == 1: return f(U[0])
    if len(U) == 2: return f(U[0]) * f(U[1]) / 2
    pr = Fr(1)
    for p in U: pr *= f(p)
    return pr
_sq = {}
def SQset(S):
    """SQ(S) from the definition: 1/2 + sum over nonempty U of w(U)."""
    S = tuple(sorted(S))
    if S not in _sq:
        tot = Fr(1, 2)
        for k in range(1, len(S) + 1):
            for U in itertools.combinations(S, k): tot += w(U)
        _sq[S] = tot
    return _sq[S]

class Lister:
    def __init__(self, Sk):
        self.Sk = tuple(sorted(Sk)); self.n = len(self.Sk)
        self.memoU = {}
    def nbrs(self, q, verts, edges):
        return set(x for x in verts if x != q and frozenset((q, x)) in edges)
    def U(self, verts, edges):
        """verts: frozenset of primes >= 5 (3 is always present and isolated); edges: frozenset of frozenset pairs within verts."""
        key = (verts, edges)
        if key in self.memoU: return self.memoU[key]
        if not edges:
            val = kfam((3,) + tuple(sorted(verts)))
        else:
            val = None
            for q in verts:
                nb = self.nbrs(q, verts, edges)
                if not nb: continue
                R = verts - {q}; eR = frozenset(e for e in edges if q not in e)
                R0 = R - nb; eR0 = frozenset(e for e in eR if e <= R0)
                # lower bound for N(R0 + 3): the best edgeless subset I of R0 (with 3)
                low = None
                R0l = sorted(R0)
                for k in range(len(R0l) + 1):
                    for I in itertools.combinations(R0l, k):
                        if any(frozenset(pr) in eR0 for pr in itertools.combinations(I, 2)): continue
                        kv = kfam((3,) + I)
                        if low is None or kv > low: low = kv
                cand = self.U(R, eR) + self.U(R0 | {q}, eR0) - low
                if val is None or cand < val: val = cand
        self.memoU[key] = val
        return val
    def bound(self, types, edges):
        """max over S' of good primes of [SQ(S') - U(H[S']) + deficits]"""
        Sk = self.Sk
        good = [q for q in Sk if types[q] == "good"]
        best = None
        for k in range(len(good) + 1):
            for Sp in itertools.combinations(good, k):
                Sps = frozenset(Sp)
                ein = frozenset(e for e in edges if e <= Sps)
                tot = SQset(Sp) - self.U(Sps, ein)
                claimed = set()
                outside = [q for q in Sk if q not in Sps]
                for q in outside:
                    t = types[q]
                    if t == "ns":
                        pat = (q,); assert pat not in claimed; claimed.add(pat); tot += f(q) / 4
                    elif t == "3":
                        for x in Sk:
                            if x == q: continue
                            if x in Sps or (x not in Sps and x < q):
                                pat = tuple(sorted((q, x))); assert pat not in claimed; claimed.add(pat)
                                tot += f(q) * f(x) / 4
                    else:
                        nb = set(x for x in Sp if frozenset((q, x)) in edges)
                        for x in nb:
                            pat = tuple(sorted((q, x))); assert pat not in claimed; claimed.add(pat)
                            tot += f(q) * f(x) / 2
                        for x, y in itertools.combinations(Sp, 2):
                            if x in nb or y in nb:
                                pat = tuple(sorted((q, x, y))); assert pat not in claimed; claimed.add(pat)
                                tot += f(q) * f(x) * f(y)
                if best is None or tot > best[0]: best = (tot, Sp)
        return best
    def run(self):
        Sk = self.Sk; nconf = 0; least = None; least_nonperfect = None; ties = 0
        for tt in itertools.product(("good", "ns", "3"), repeat=self.n):
            types = dict(zip(Sk, tt))
            good = [q for q in Sk if types[q] == "good"]
            gp = [frozenset(pr) for pr in itertools.combinations(good, 2)]
            for em in range(1 << len(gp)):
                edges = frozenset(gp[i] for i in range(len(gp)) if em >> i & 1)
                nconf += 1
                b, Sp = self.bound(types, edges)
                perfect = (len(good) == self.n and em == 0)
                rec = (b, tt, sorted(tuple(sorted(e)) for e in edges), Sp)
                if least is None or b < least[0]: least = rec
                if not perfect and (least_nonperfect is None or b < least_nonperfect[0]): least_nonperfect = rec
        return nconf, least, least_nonperfect

def G(S): return SQset(S) - kfam((3,) + tuple(S))

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "check":
        for V in [(3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 11, 13), (3, 5, 7, 11, 13), (5, 7, 11), (3, 7, 11, 13, 17), (3, 5, 11, 13, 19)]:
            a, b = kfam_def(V), kfam(V)
            print(V, "K_fam by definition", a, "by sigma", b, "equal:", a == b)
        for S in [(5,), (5, 7), (5, 7, 11), (5, 11, 13), (5, 7, 11, 13), (5, 7, 11, 13, 19), (5, 7, 11, 13, 17, 19), (5, 7, 11, 13, 17, 19, 23)]:
            g = G(S); print("G", S, "=", g, "=", float(g))
    elif mode == "list":
        for a in sys.argv[2:]:
            Sk = tuple(int(x) for x in a.split(",")); t0 = time.time()
            L = Lister(Sk); nconf, least, lnp = L.run(); g = G(Sk)
            print("S_k =", Sk, ":", nconf, "configurations (%.0f s)" % (time.time() - t0))
            print("   least bound m =", least[0], "=", float(least[0]), "at types", least[1], "edges", least[2], "S' =", least[3])
            print("   G(S_k) =", g, "; m == G:", least[0] == g)
            print("   least over the non-perfect configurations =", lnp[0], "=", float(lnp[0]), "at types", lnp[1], "edges", lnp[2], "S' =", lnp[3], flush=True)
    elif mode == "group2":
        S6 = (5, 7, 11, 13, 17, 19); S7 = S6 + (23,); q = 23
        g6, g7 = G(S6), G(S7)
        print("G(S_6) =", g6, float(g6)); print("G(S_7) =", g7, float(g7), "numerator*2^83:", g7 * 2 ** 83)
        L = Lister(S7)
        cases = {}
        cases["ns"] = L.bound({**{p: "good" for p in S6}, 23: "ns"}, frozenset())[0]
        cases["3"] = L.bound({**{p: "good" for p in S6}, 23: "3"}, frozenset())[0]
        allgood = {p: "good" for p in S7}
        for k in range(0, 7):
            for N in itertools.combinations(S6, k):
                edges = frozenset(frozenset((q, x)) for x in N)
                cases["good, nb %s" % (N,)] = L.bound(allgood, edges)[0]      # the max over ALL S' (a superset of the text's two choices)
        lo = min(cases.values())
        print("group 2:", len(cases), "cases; least", lo, float(lo), "at", [k for k, v in cases.items() if v == lo], "; below G(S_7):", [k for k, v in cases.items() if v < g7])
        # the text's two choices only (S' = S_6 with the deficits of 23; S' = S_7 with the star bound)
        V = (3,) + S7; worst = None
        for k in range(1, 7):
            for N in itertools.combinations(S6, k):
                A = g6 + sum(f(q) * f(x) / 2 for x in N) + sum(f(q) * f(x) * f(y) for x, y in itertools.combinations(S6, 2) if x in N or y in N)
                star = kfam([p for p in V if p != q]) + kfam([p for p in V if p not in N]) - kfam([p for p in V if p not in N and p != q])
                B = SQset(S7) - star; v = max(A, B)
                if worst is None or v < worst[0]: worst = (v, N, A, B)
        print("text's two choices: least over the 63 neighbour sets:", float(worst[0]), "at", worst[1], "A =", float(worst[2]), "B =", float(worst[3]), "; minus G(S_7):", float(worst[0] - g7))
