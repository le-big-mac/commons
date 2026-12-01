"""R18b, twenty-two elements, first split (18,2,2): the pieces of a multiset and the sets of the text.
Exact: every signing, every divisor, by the counter exactn.py (another instance's; integer arithmetic only; read, not changed).
Order of the elements: C (eighteen) first, then P (two), then P' (two).  Bit i set = sign -1 on element i.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn

PC16 = np.array([bin(i).count('1') for i in range(1 << 16)], dtype=np.int8)


def popc(a):
    a = np.asarray(a, dtype=np.int64)
    return PC16[a & 0xFFFF].astype(np.int16) + PC16[(a >> 16) & 0xFFFF]


def ssum(idx, bits):
    """sum of the signs on the elements whose bit numbers are in bits, for the signings idx"""
    mask = 0
    for b in bits:
        mask |= 1 << b
    return len(bits) - 2 * popc(np.asarray(idx, dtype=np.int64) & mask)


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def split3(B, n):
    """(split level, list of classes as lists of positions, largest first); (None, [all]) if B does not split"""
    j = 1
    while n % 3 ** j == 0:
        cls = {}
        for i, b in enumerate(B):
            cls.setdefault(b % 3 ** j, []).append(i)
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda v: (-len(v), v))
        j += 1
    return None, [list(range(len(B)))]


def struct(B, n, p):
    """first level i of p at which B meets more than one class; (i, {residue: positions}) or (None, None)"""
    i = 1
    while n % p ** i == 0:
        cls = {}
        for k, b in enumerate(B):
            cls.setdefault(b % p ** i, []).append(k)
        if len(cls) > 1:
            return i, cls
        i += 1
    return None, None


def live_levels(B, n, p):
    """the live levels of p for B (some class modulo p^(i-1) meets p classes modulo p^i)"""
    out = []
    i = 1
    while n % p ** i == 0:
        grp = {}
        for b in B:
            grp.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in grp.values()):
            out.append(i)
        i += 1
    return out


def top_live(B, n, e):
    f = exactn.factor(e)
    return all(k in live_levels(B, n, p) for p, k in f.items())


def bool_of(N, idx):
    a = np.zeros(N, dtype=bool)
    a[idx] = True
    return a


def nprime_data(A, n):
    """for a multiset A: the divisors prime to 3, and bool arrays: F0, N' (bad at some e prime to 3, outside F0),
    E (bad at some e > 1 prime to 15, outside F0), P5[k] (bad at 5^k), sets by divisor"""
    m = len(A)
    N = 1 << m
    ds = [d for d in exactn.divisors(n) if d % 3]
    tot, first, bad, sets = exactn.count(A, n, want_sets=True, ds=ds)
    F0 = bool_of(N, sets[1])
    Np = bad & ~F0
    E = np.zeros(N, dtype=bool)
    P5 = {}
    for d, idx in sets.items():
        if d > 1 and d % 5:
            E[idx] = True
        if d > 1 and 5 ** vp(d, 5) == d:
            P5[vp(d, 5)] = bool_of(N, idx)
    E &= ~F0
    return dict(ds=ds, sets=sets, F0=F0, Np=Np, E=E, P5=P5, N=N)


def minimal_counts(dat, idx, only15=False):
    """for the signings idx (array of indices): the number of minimal members (under divisibility) of the set of the
    divisors > 1 prime to 3 (prime to 15 if only15) at which each is bad; and the list of (d, bool over idx) of minimality"""
    N = dat['N']
    ds = [d for d in dat['sets'] if d > 1 and (not only15 or d % 5)]
    memb = {d: bool_of(N, dat['sets'][d])[idx] for d in ds}
    cnt = np.zeros(len(idx), dtype=np.int16)
    mins = {}
    for d in ds:
        low = np.zeros(len(idx), dtype=bool)
        for g in ds:
            if g < d and d % g == 0:
                low |= memb[g]
        mn = memb[d] & ~low
        mins[d] = mn
        cnt += mn
    return cnt, mins


def z_of(C, n):
    """Z(C): the signings of C bad at some 3^j e (j >= 1, 3 not | e) and at no divisor of this e; returned as
    (Z bool array, dict j -> bool array of the members that have such a (j, e) with this j, sets by divisor, F0)"""
    m = len(C)
    N = 1 << m
    tot, first, bad, sets = exactn.count(C, n, want_sets=True)
    es = [d for d in exactn.divisors(n) if d % 3]
    low = {}
    for e in es:
        a = np.zeros(N, dtype=bool)
        for g in es:
            if e % g == 0 and g in sets:
                a[sets[g]] = True
        low[e] = a
    Z = np.zeros(N, dtype=bool)
    byj = {}
    for d, idx in sets.items():
        j = v3(d)
        if j == 0:
            continue
        e = d // 3 ** j
        a = bool_of(N, idx) & ~low[e]
        Z |= a
        byj[j] = byj.get(j, np.zeros(N, dtype=bool)) | a
    F0 = bool_of(N, sets[1])
    return Z, byj, sets, F0, bad


def pieces(B, n, deep=True):
    """B: 22 elements, C first (18), P (2), P' (2).  Returns a dict of numbers and sets."""
    m = len(B)
    assert m == 22
    N = 1 << m
    j0, parts = split3(B, n)
    assert j0 is not None and [len(p) for p in parts] == [18, 2, 2], (j0, [len(p) for p in parts])
    assert parts[0] == list(range(18)) and sorted(parts[1] + parts[2]) == [18, 19, 20, 21]
    tot, first, bad, sets = exactn.count(B, n, want_sets=True)
    F0 = bool_of(N, sets[1])
    Np = np.zeros(N, dtype=bool)
    E = np.zeros(N, dtype=bool)
    II = np.zeros(N, dtype=bool)
    III = np.zeros(N, dtype=bool)
    P5 = {}
    for d, idx in sets.items():
        if d % 3:
            if d > 1:
                Np[idx] = True
                if d % 5:
                    E[idx] = True
                if 5 ** vp(d, 5) == d:
                    P5[vp(d, 5)] = bool_of(N, idx)
        elif v3(d) == j0:
            II[idx] = True
        elif v3(d) > j0:
            III[idx] = True
        else:
            # Lemma T: bad at a divisor with a power of 3 below the split level is bad at a divisor prime to 3
            e = d // 3 ** v3(d)
            assert np.all(np.isin(idx, sets.get(e, np.zeros(0, dtype=np.int64)))), ('Lemma T', d)
    Np &= ~F0
    E &= ~F0
    ar = np.arange(N, dtype=np.int64)
    sC = ssum(ar, range(18))
    sP = ssum(ar, [18, 19])
    sP2 = ssum(ar, [20, 21])
    eq = (sC == sP) & (sP == sP2)
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    union = T | S | W | Np
    out = dict(j0=j0, n=n, B=list(B), BAD=int((bad & ~F0).sum()), total=int(tot), T=int(T.sum()), S1=int(Sp.sum()), S=int(S.sum()),
               W=int(W.sum()), NP=int(Np.sum()), E=int(E.sum()), III=int((III & ~F0).sum()),
               cover=bool(np.all(union[bad & ~F0])), first=first)
    out['disjoint'] = int(T.sum() + S.sum() + W.sum() + Np.sum()) == int(union.sum())
    Sidx = np.flatnonzero(S)
    Widx = np.flatnonzero(W)
    mask18 = (1 << 18) - 1
    wc = np.unique(Widx & mask18)
    out['XW'] = len(wc)
    out['_wc'] = wc
    out['_S'] = Sidx
    out['_Np'] = Np
    out['_E'] = E
    out['_F0'] = F0
    out['_P5'] = P5
    out['_sets'] = sets
    # tau and eta
    out['_sP_S'] = sP[Sidx]
    eta = (Sidx & mask18) | (((~(Sidx >> 18)) & 3) << 18)
    eta2 = (Sidx & mask18) | (((~(Sidx >> 20)) & 3) << 18)
    out['_eta'] = eta
    out['_eta2'] = eta2
    out['etaS'] = len(np.unique(eta))
    out['eta2S'] = len(np.unique(eta2))
    # every signing of S' has sigma(P) = sigma(P') (Proposition 1)
    out['tau_ok'] = bool(np.all(sP[Sp] == sP2[Sp]))
    return out
