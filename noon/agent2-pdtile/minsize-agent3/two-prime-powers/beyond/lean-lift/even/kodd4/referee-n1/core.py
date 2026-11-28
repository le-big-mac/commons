"""core.py -- referee's own code, written from the definitions in the text (not from its programs).
Vertices 0..n-1 are the primes in increasing order; sets are bitmasks."""
import itertools, functools
from fractions import Fraction as Fr

def popc(x): return bin(x).count("1")
def bits(m):
    out = []; v = 0
    while m:
        if m & 1: out.append(v)
        m >>= 1; v += 1
    return out
def f(p): return Fr(1, 2 ** (p - 2))
def submasks(F):
    res = []; s = F
    while True:
        res.append(s)
        if s == 0: break
        s = (s - 1) & F
    res.reverse(); return res            # increasing
def indep_table(n, adj):
    ind = [True] * (1 << n)
    for m in range(1, 1 << n):
        ind[m] = not any(adj[v] & m for v in bits(m))
    return ind
def lexcmp(U, V):
    """U before V iff the smallest member of the symmetric difference lies in U"""
    d = U ^ V
    if d == 0: return 0
    low = d & -d
    return -1 if (U & low) else 1
def maximal_sets(n, adj, ind):
    return [m for m in range(1 << n) if ind[m] and all((adj[v] & m) for v in range(n) if not (m >> v) & 1)]
def lex_order(mx): return sorted(mx, key=functools.cmp_to_key(lexcmp))
def bad_YM(n, adj, ind, Y, M):
    """1 for (B1), 2 for (B2), 0 otherwise"""
    if not ind[Y]: return 1
    for w in range(n):
        if (Y >> w) & 1: continue
        ys = [y for y in bits(M) if y > w]
        if len(ys) >= 2 and any((adj[w] >> y) & 1 for y in ys): return 2
    return 0
def zcount(wts, M):
    """number of sign choices on M with sum 0, up to the common sign"""
    b = bits(M)
    if not b: return 0
    c = 0
    for e in itertools.product((1, -1), repeat=len(b) - 1):
        if wts[b[0]] + sum(s * wts[v] for s, v in zip(e, b[1:])) == 0: c += 1
    return c
def weights(n, fw, adj, ind):
    Wall = Wind = W3 = Fr(0)
    for T in range(1 << n):
        if popc(T) & 1:
            w = Fr(1)
            for v in bits(T): w *= fw[v]
            Wall += w
            if ind[T]: Wind += w
            elif popc(T) == 3: W3 += w
    return Wall, Wind, W3
def X_formula(n, wts, fw, adj, ind, zc=None):
    """(1/2) sum of f(Y) z(M) over the bad (Y, M); returns (X, part of kind B1, part of kind B2)"""
    x1 = x2 = Fr(0)
    fY = {}
    for Y in range(1 << n):
        w = Fr(1)
        for v in bits(Y): w *= fw[v]
        fY[Y] = w
    for M in range(1 << n):
        if popc(M) < 4 or popc(M) & 1: continue
        z = zc[M] if zc is not None else zcount(wts, M)
        if not z: continue
        rest = ((1 << n) - 1) & ~M
        for C in submasks(rest):
            Y = M | C
            t = bad_YM(n, adj, ind, Y, M)
            if t == 1: x1 += fY[Y] * z
            elif t == 2: x2 += fY[Y] * z
    return (x1 + x2) / 2, x1 / 2, x2 / 2
def analyse(n, wts, adj, fw=None, mx=None):
    """Lemma 3 signing by signing for the order mx (default lex) of the maximal independent sets.
    With fw: also the family's expectations Loss, LB, E[number of bad pairs]."""
    ind = indep_table(n, adj)
    if mx is None: mx = lex_order(maximal_sets(n, adj, ind))
    k = len(mx)
    res = dict(fail=0, ncoin=0, nsign=0, needB2=0, worst=None, k=k, maxlhs=0)
    ELoss = ELB = EX = Fr(0)
    for F in range(1 << n):
        bF = bits(F); m = len(bF)
        subs = submasks(F)
        odd = [s for s in subs if popc(s) & 1]
        if fw is not None:
            pF = Fr(1)
            for v in range(n): pF *= (fw[v] / 2) if (F >> v) & 1 else (1 - fw[v])
        for sv in range(1 << m):
            val = {bF[i]: (wts[bF[i]] if (sv >> i) & 1 else -wts[bF[i]]) for i in range(m)}
            sig = {0: 0}
            for s in subs[1:]:
                low = s & -s
                sig[s] = sig[s ^ low] + val[low.bit_length() - 1]
            groups = {}
            for T in odd: groups.setdefault(sig[T], []).append(T)
            res['nsign'] += 1
            lossall = len(odd) - len(groups)
            if lossall == 0: continue          # no two odd flat sets coincide: every loss is 0, no pair
            res['ncoin'] += 1
            lam = 0
            for j in range(k):
                U = mx[j]
                A = [T for T in odd if T & ~U == 0]
                Bf = [T for T in A if any(T & ~mx[i] == 0 for i in range(j))]
                lam += (len(A) - len({sig[T] for T in A})) - (len(Bf) - len({sig[T] for T in Bf}))
            lhs = lossall - lam
            nb1 = nb2 = 0
            for g in groups.values():
                for a in range(len(g)):
                    for b in range(a + 1, len(g)):
                        t = bad_YM(n, adj, ind, g[a] | g[b], g[a] ^ g[b])
                        if t == 1: nb1 += 1
                        elif t == 2: nb2 += 1
            if lhs > nb1 + nb2:
                res['fail'] += 1
                if res['worst'] is None: res['worst'] = (F, sv, lhs, nb1, nb2)
            if lhs > nb1: res['needB2'] += 1
            if lhs > res['maxlhs']: res['maxlhs'] = lhs
            if fw is not None:
                ELoss += pF * lossall; ELB += pF * lam; EX += pF * (nb1 + nb2)
    res.update(Loss=ELoss, LB=ELB, EX=EX, ind=ind, mx=mx)
    return res
def Kfam(n, wts, fw):
    """N of the family, from the family's law"""
    tot = Fr(0)
    for F in range(1 << n):
        bF = bits(F); m = len(bF)
        subs = submasks(F); odd = [s for s in subs if popc(s) & 1]
        pF = Fr(1)
        for v in range(n): pF *= (fw[v] / 2) if (F >> v) & 1 else (1 - fw[v])
        for sv in range(1 << m):
            val = {bF[i]: (wts[bF[i]] if (sv >> i) & 1 else -wts[bF[i]]) for i in range(m)}
            tot += pF * len({sum(val[v] for v in bits(T)) for T in odd})
    return tot
def classes_of(n, A):
    """A: list of sets of element labels; returns {pattern mask: number of elements}"""
    pat = {}
    for v in range(n):
        for x in A[v]: pat[x] = pat.get(x, 0) | (1 << v)
    cl = {}
    for x, S in pat.items(): cl[S] = cl.get(S, 0) + 1
    return cl
def exactN(n, wts, classes):
    """N of a system given by its classes of elements (pattern of primes -> number of elements).
    The law of (flat set, signs) by a pass over the classes: a class is all +, all -, or mixed."""
    adj = [0] * n
    for S in classes:
        for v in bits(S): adj[v] |= S & ~(1 << v)
    ind = indep_table(n, adj)
    tot = sum(classes.values())
    dist = {0: 1}
    for S, m in classes.items():
        bs = bits(S); new = {}; mixed = (1 << m) - 2
        for st, wgt in dist.items():
            for sgn in (1, 2):
                st2 = st
                for v in bs:
                    cur = (st >> (2 * v)) & 3
                    nv = sgn if cur in (0, sgn) else 3
                    st2 = (st2 & ~(3 << (2 * v))) | (nv << (2 * v))
                new[st2] = new.get(st2, 0) + wgt
            if mixed:
                st2 = st
                for v in bs: st2 |= (3 << (2 * v))
                new[st2] = new.get(st2, 0) + wgt * mixed
        dist = new
    N = 0
    for st, wgt in dist.items():
        F = 0; val = {}
        for v in range(n):
            c = (st >> (2 * v)) & 3
            assert c != 0
            if c == 1: F |= 1 << v; val[v] = wts[v]
            elif c == 2: F |= 1 << v; val[v] = -wts[v]
        vals = set()
        for T in submasks(F):
            if popc(T) & 1 and ind[T]: vals.add(sum(val[v] for v in bits(T)))
        N += wgt * len(vals)
    return Fr(N, 1 << tot), adj
def bruteN(n, wts, A):
    """N straight from the definition: every signing of the elements"""
    els = sorted(set().union(*A)); E = len(els); pos = {x: i for i, x in enumerate(els)}
    Am = [sum(1 << pos[x] for x in A[v]) for v in range(n)]
    comp = [[(Am[a] & Am[b]) == 0 for b in range(n)] for a in range(n)]
    tot = 0
    for sg in range(1 << E):
        flat = {}
        for v in range(n):
            t = sg & Am[v]
            if t == Am[v]: flat[v] = 1
            elif t == 0: flat[v] = -1
        fl = sorted(flat); vals = set()
        for r in range(1, len(fl) + 1, 2):
            for T in itertools.combinations(fl, r):
                if all(comp[a][b] for a, b in itertools.combinations(T, 2)):
                    vals.add(sum(flat[v] * wts[v] for v in T))
        tot += len(vals)
    return Fr(tot, 1 << E)
