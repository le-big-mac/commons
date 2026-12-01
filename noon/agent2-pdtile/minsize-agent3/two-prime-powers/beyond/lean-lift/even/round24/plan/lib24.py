"""Plan for twenty-four elements: exact sets of bad signings for multisets of PAIRS of equal elements, on the rows
t in {-1, 0, 1}^K (a pair's two signs add up to 2 t_k; a row with z zeros stands for 2^z signings).
The criterion is exactn.forms_at (the counter of section 37's reader of the numbers; integer forms whose common zeros
are the signings bad at d); for a pair of equal elements the two signs have one coefficient.  Here every form is
evaluated on every row that is still alive (integers; no hash, no prime): exact.
usage: import lib24"""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn

def rows(K):
    t = np.zeros((3 ** K, K), dtype=np.int8)
    for i in range(K): t[:, i] = (np.arange(3 ** K) // 3 ** i) % 3 - 1
    return t

_cache = {}
def rows_w(K):
    if K not in _cache:
        t = rows(K); _cache[K] = (t, (2 ** (t == 0).sum(axis=1)).astype(np.int64))
    return _cache[K]

def bad_sets(pairs, n, ds=None):
    """dict d -> boolean array over the 3^K rows: bad at d.  pairs: K residues, each standing for two equal elements."""
    K = len(pairs); B = [x for x in pairs for _ in (0, 1)]
    T, w = rows_w(K)
    out = {}
    for d in (exactn.divisors(n) if ds is None else ds):
        F = np.array(exactn.forms_at(B, d), dtype=np.int64)
        if F.size == 0:
            out[d] = np.ones(3 ** K, dtype=bool); continue
        assert (F[:, 0::2] == F[:, 1::2]).all()
        A = F[:, 0::2].astype(np.int16)
        alive = np.arange(3 ** K)
        for f in A:
            nz = np.flatnonzero(f)
            v = T[alive][:, nz].astype(np.int16) @ f[nz]
            alive = alive[v == 0]
            if len(alive) == 0: break
        m = np.zeros(3 ** K, dtype=bool); m[alive] = True
        out[d] = m
    return out

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

def count(pairs, n):
    """(total, first-bad-at dict) exactly"""
    K = len(pairs); T, w = rows_w(K); sets = bad_sets(pairs, n)
    seen = np.zeros(3 ** K, dtype=bool); first = {}
    for d in sorted(sets):
        new = sets[d] & ~seen
        c = int(w[new].sum())
        if c: first[d] = c
        seen |= sets[d]
    return int(w[seen].sum()), first

def classes(B, q):
    c = {}
    for x in B: c[x % q] = c.get(x % q, 0) + 1
    return sorted(c.values(), reverse=True)

def tree3(B, n):
    out = []
    def rec(items, lev, depth):
        k = lev
        while n % 3 ** k == 0:          # only the powers of 3 that divide the modulus are levels
            cls = {}
            for x in items: cls.setdefault(x % 3 ** k, []).append(x)
            if len(cls) > 1:
                out.append('  ' * depth + 'modulo 3^%d: sizes %s' % (k, sorted((len(v) for v in cls.values()), reverse=True)))
                for r in sorted(cls, key=lambda r: -len(cls[r])):
                    if len(set(cls[r])) > 1: rec(cls[r], k + 1, depth + 1)
                return
            k += 1
    rec(B, 1, 0)
    return out

def pieces(pairs, n, verbose=True, label=''):
    """the pieces T, S', S, W, N' of R16a's cover for a multiset of pairs; returns a dict of numbers"""
    K = len(pairs); T_, w = rows_w(K); B = [x for x in pairs for _ in (0, 1)]
    sets = bad_sets(pairs, n)
    N = 3 ** K
    j0 = 1
    while len(set(x % 3 ** j0 for x in pairs)) == 1: j0 += 1
    cls = {}
    for i, x in enumerate(pairs): cls.setdefault(x % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    F0 = sets[1]
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    first = {}; seen = np.zeros(N, dtype=bool)
    for d in sorted(sets):
        s = sets[d]; bad |= s
        new = s & ~seen; c = int(w[new].sum())
        if c: first[d] = c
        seen |= s
        if d % 3: Np |= s
        elif v3(d) == j0: II |= s
        elif v3(d) > j0: III |= s
        else: assert not s.any() or True
    Np &= ~F0
    sg = [2 * T_[:, p].astype(np.int16).sum(axis=1) for p in parts]
    eq = np.ones(N, dtype=bool)
    for s in sg[1:]: eq &= (s == sg[0])
    Tset = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np & ~Tset & ~S
    W0 = III & ~F0 & ~Np
    c = lambda a: int(w[a].sum())
    res = dict(total=c(bad), F0=c(F0), T=c(Tset), Sp=c(Sp), S=c(S), W=c(W), W0=c(W0), Np=c(Np), IIIF=c(III & ~F0), split=[2 * len(p) for p in parts], j0=j0, first=first,
               overlapTW=c(Tset & W0), overlapSW=c(S & W0))
    if verbose:
        print('%sZ_%d, %d pairs at %s' % (label, n, K, sorted(pairs)))
        for line in tree3(B, n): print('   3-tree: ' + line)
        for q in (5, 25, 7, 49, 11, 13):
            if n % q == 0: print('   classes modulo %d: %s' % (q, classes(B, q)))
        print('   bad signings: %d of %d; first bad at: %s' % (res['total'], 4 ** K, ', '.join('%d: %d' % kv for kv in sorted(first.items()))))
        print('   split level %d, 3-split %s' % (j0, res['split']))
        print('   |T| = %d, |S\'| = %d, |S| = |S\' minus N\'| = %d, |III minus F_0| = %d, |W| = |III minus (F_0 u N\')| = %d (overlap with T: %d, with S: %d), |N\'| = %d' % (res['T'], res['Sp'], res['S'], res['IIIF'], res['W0'], res['overlapTW'], res['overlapSW'], res['Np']))
        print('   |T| + |S| + |W| + |N\'| = %d; Bad minus F_0 has %d' % (res['T'] + res['S'] + res['W0'] + res['Np'], res['total'] - res['F0']))
        byd = {}; seen = np.zeros(N, dtype=bool)
        for d in sorted(sets):
            if d % 3 == 0 and v3(d) == j0:
                new = sets[d] & S & ~seen
                if new.any(): byd[d] = c(new)
                seen |= new
        print('   S by least divisor of the split level: %s' % byd)
        byd = {}; seen = np.zeros(N, dtype=bool)
        for d in sorted(sets):
            if d % 3:
                new = sets[d] & Np & ~seen
                if new.any(): byd[d] = c(new)
                seen |= new
        print('   N\' by least divisor prime to 3: %s' % byd)
    return res, parts

def large_class(pairs, n, parts, j0, verbose=True):
    """for the first split (m, 2, 2) (pairs: one large class and two pairs): the class C, its Z(C), N'(C), and A = C u P"""
    K = len(pairs)
    Cp = [pairs[i] for i in parts[0]]; small = [pairs[i] for p in parts[1:] for i in p]
    r = Cp[0] % 3 ** j0
    Cs = [(x - r) // 3 ** j0 for x in Cp]; nC = n // 3 ** j0
    T_, w = rows_w(len(Cs)); setsC = bad_sets(Cs, nC)
    NC = 3 ** len(Cs)
    F0 = setsC[1]; Npc = np.zeros(NC, dtype=bool); B3 = np.zeros(NC, dtype=bool); first = {}; seen = np.zeros(NC, dtype=bool)
    for d in sorted(setsC):
        s = setsC[d]
        new = s & ~seen; cnt = int(w[new].sum())
        if cnt: first[d] = cnt
        seen |= s
        if d % 3: Npc |= s
        else: B3 |= s
    Npc &= ~F0
    c = lambda a: int(w[a].sum())
    out = dict(badC=c(seen), OC=c(seen & ~F0), NpC=c(Npc), ZC=c(B3 & ~F0 & ~Npc), B3=c(B3 & ~F0), firstC=first)
    if verbose:
        print('   the class C of %d elements, divided by 3^%d, on Z_%d: pairs at %s' % (2 * len(Cs), j0, nC, sorted(Cs)))
        for line in tree3([x for x in Cs for _ in (0, 1)], nC): print('      3-tree of C: ' + line)
        for q in (5, 25, 7, 49, 11, 13):
            if n % q == 0:
                print('      classes of C modulo %d: %s; small classes modulo %d: %s' % (q, classes([x for x in Cp for _ in (0, 1)], q), q, [x % q for x in small]))
        print('      C: %d bad, %d outside F_0(C); first bad at: %s' % (out['badC'], out['OC'], ', '.join('%d: %d' % kv for kv in sorted(first.items()))))
        print('      C: |N\'(C)| = %d; bad at a divisor divisible by 3, outside F_0(C): %d; of them outside N\'(C) (the set Z(C) as I read it): %d' % (out['NpC'], out['B3'], out['ZC']))
    # A = C u P for each small class of one pair
    for p in parts[1:]:
        if len(p) != 1: continue
        A = Cp + [pairs[p[0]]]
        ds = [d for d in exactn.divisors(n) if d % 3]
        TA, wA = rows_w(len(A)); setsA = bad_sets(A, n, ds)
        NA = 3 ** len(A); F0A = setsA[1]; NpA = np.zeros(NA, dtype=bool); firstA = {}; seenA = np.zeros(NA, dtype=bool)
        for d in sorted(setsA):
            new = setsA[d] & ~seenA; cnt = int(wA[new].sum())
            if cnt: firstA[d] = cnt
            seenA |= setsA[d]
            NpA |= setsA[d]
        NpA &= ~F0A
        eqP = TA[:, -1] != 0
        if verbose:
            print('      A = C u {pair at %d}: classes modulo 5: %s, modulo 7: %s; |N\'(A)| = %d, of them with equal signs on the pair: %d; first bad at: %s' % (pairs[p[0]], classes([x for x in A for _ in (0, 1)], 5), classes([x for x in A for _ in (0, 1)], 7), int(wA[NpA].sum()), int(wA[NpA & eqP].sum()), ', '.join('%d: %d' % kv for kv in sorted(firstA.items()))))
        out.setdefault('NpA', []).append(int(wA[NpA].sum()))
    return out
