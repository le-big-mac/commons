"""R20h: Lemma SP and the frame on multisets of twenty-four elements with first split (20,2,2), counted exactly over
all signings (cnt24.bad_sets: N22's counter, the sets of the signings bad at each divisor, half of the signings).
For B = C + P + P' (twenty, two, two elements; the classes modulo 3^(j_0)) the program forms F_0, N'(B), II, III,
T, S', S, W, and for A = C + P and A' = C + P' the sets N'(A), A(A), Pure_i(A), Exc(A) (all minimal divisors), and
ASSERTS, for every multiset (a failed assertion stops the run with the multiset printed):
 frame   |T| = 335920; the cover; sigma(P) = sigma(P') on S'; eta(S) in N'(A), eta bad at e whenever eps is bad at
         3^(j_0) e; eta at most two-to-one; a value taken twice lies in Exc(A) and has tau = 0 (the same for A');
         |S| <= |N'(A)| + |Exc(A)|                                              [the hypothesis (H): not a statement of mine]
 Q       for eps in S bad at 3^(j_0) e: P and P' are congruent as multisets modulo e            [Lemma Q]
 SP-I    if B lies in one class modulo 5^(i-1) and P, P' are not congruent modulo 5^i: eta(S) in A(A), eta one-to-one
         on S, |S| <= |A(A)| <= 514 (and the same for A')                                       [Lemma SP (I)]
 SP-II   if P u P' lies inside one class c_a modulo 5^i: no signing of S_1 has tau = 0; |S_1| <= Q(s, a);
         |S minus S_1| <= |N'(A) minus Pure| + |Exc(A) minus Pure|; if B is heavy: |S| <= Q(s, a) + rest(s_A);
         if A has one of the six lists: eta one-to-one on S                                     [Lemma SP (II)]
 U22     |N'(A)| + |Exc(A)| <= U22's number of the list of A, 5174 if A is not heavy (not mine; the count is there)
 N24     |N'(B)| <= N24's number of the list, 17440 if B is not heavy (not mine)
 total   Bad minus F_0 <= the number of Theorem 1 for the list and the placement; 493054 if B is not heavy
usage: sptest.py FAMILY SEED COUNT [SECONDS]"""
import sys, time
import numpy as np
import cnt24
from lib20h import *
PC = np.array([bin(x).count('1') for x in range(4096)], dtype=np.int64)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def crt(res, mods):
    x = 0; M = 1
    for r, m in zip(res, mods):
        while x % m != r % m: x += M
        M *= m
    return x
def lvl5(B, n):
    """the level i of 5 at which B parts (B in one class modulo 5^(i-1), more than one modulo 5^i), or None"""
    i = 1
    while n % 5 ** i == 0:
        if len(set(b % 5 ** i for b in B)) > 1: return i
        i += 1
    return None
def sizes(X, q):
    c = {}
    for x in X: c[x % q] = c.get(x % q, 0) + 1
    return c
def heavy_list(X, n):
    i = lvl5(X, n)
    if i is None: return None, i
    c = sizes(X, 5 ** i)
    if len(c) == 5 and all(v % 2 == 0 for v in c.values()): return tuple(sorted(c.values(), reverse=True)), i
    return None, i
def side(X, n3, i, IX, JX, tau, bs, Is, Js, j0, tag, out):
    """X = A or A': its sets, and the clauses of the frame for eta = (IX, JX)"""
    bsX = cnt24.bad_sets(X, n3); F0X = bsX[1]; ds = [d for d in sorted(bsX) if d > 1]
    NpX = np.zeros_like(F0X); AX = np.zeros_like(F0X)
    for d in ds:
        NpX |= bsX[d]
        if d % 5: AX |= bsX[d]
    NpX &= ~F0X; AX &= ~F0X
    PureX = bsX[5 ** i] if i else np.zeros_like(F0X)
    ii, jj = np.nonzero(NpX)
    badm = np.array([bsX[d][ii, jj] for d in ds])            # divisors x members of N'(X)
    nmin = np.zeros(len(ii), dtype=np.int64)
    for a, d in enumerate(ds):
        lower = np.zeros(len(ii), dtype=bool)
        for b, d2 in enumerate(ds):
            if d2 < d and d % d2 == 0: lower |= badm[b]
        nmin += badm[a] & ~lower
    assert (nmin >= 1).all()
    ExcX = np.zeros_like(F0X); ExcX[ii[nmin >= 2], jj[nmin >= 2]] = True
    # the frame
    assert NpX[IX, JX].all(), 'frame: eta(S) not in N\'(%s)' % tag
    for d in sorted(bs):
        if v3(d) == j0:
            e = d // 3 ** j0; mask = bs[d][Is, Js]
            assert bsX[e][IX, JX][mask].all(), 'frame: eta not bad at e = %d (%s)' % (e, tag)
    key = IX.astype(np.int64) * 4096 + JX; u, cnt = np.unique(key, return_counts=True)
    assert (cnt <= 2).all(), 'frame: three signings with one eta (%s)' % tag
    dbl = np.isin(key, u[cnt == 2])
    assert ExcX[IX[dbl], JX[dbl]].all(), 'frame: a value taken twice outside Exc (%s)' % tag
    assert (tau[dbl] == 0).all(), 'frame: a value taken twice with tau != 0 (%s)' % tag
    nS = 2 * len(IX); nNp = 2 * int(NpX.sum()); nExc = 2 * int(ExcX.sum())
    assert nS <= nNp + nExc
    lX, iX = heavy_list(X, n3)
    if lX is not None: assert nNp + nExc <= U22[lX], ('U22', tag, lX, nNp, nExc)
    else: assert nNp + nExc <= NH22, ('U22 not heavy', tag, nNp, nExc)
    out.update({'Np' + tag: nNp, 'Exc' + tag: nExc, 'A' + tag: 2 * int(AX.sum()), 'dbl' + tag: 2 * int(dbl.sum()), 'list' + tag: lX,
                'ExcNotPure' + tag: 2 * int((ExcX & ~PureX).sum()), 'NpNotPure' + tag: 2 * int((NpX & ~PureX).sum())})
    return NpX, AX, PureX, ExcX, dbl
def analyse(C, P, Pp, n, label=''):
    B = list(C) + list(P) + list(Pp)
    assert len(C) == 20 and len(P) == 2 and len(Pp) == 2 and n % 2 == 1
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    assert n % 3 ** j0 == 0
    cl = lambda X: set(b % 3 ** j0 for b in X)
    assert len(cl(C)) == 1 and len(cl(P)) == 1 and len(cl(Pp)) == 1 and len(cl(C) | cl(P) | cl(Pp)) == 3, 'not the 3-split (20,2,2)'
    n3 = n
    while n3 % 3 == 0: n3 //= 3
    bs = cnt24.bad_sets(B, n); F0 = bs[1]
    Np = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0); low = np.zeros_like(F0); allbad = np.zeros_like(F0)
    for d in bs:
        allbad |= bs[d]
        if d == 1: continue
        if d % 3: Np |= bs[d]
        elif v3(d) == j0: II |= bs[d]
        elif v3(d) > j0: III |= bs[d]
        else: low |= bs[d]
    Np &= ~F0
    assert not (low & ~F0 & ~Np).any()                         # Lemma T below the split level
    I = np.arange(2048); J = np.arange(4096)
    sC = (12 - 2 * PC[I])[:, None] + (8 - 2 * PC[J & 0xFF])[None, :]
    sP = 2 - 2 * PC[(J >> 8) & 3]; sPp = 2 - 2 * PC[(J >> 10) & 3]
    eq = (sC == sP[None, :]) & (sP == sPp)[None, :]
    Tset = II & ~F0 & eq; Sp = II & ~F0 & ~eq; S = Sp & ~Np; W = III & ~F0 & ~Np
    out = {'label': label, 'n': n, 'j0': j0, 'T': 2 * int(Tset.sum()), 'Sp': 2 * int(Sp.sum()), 'S': 2 * int(S.sum()), 'W': 2 * int(W.sum()),
           'NpB': 2 * int(Np.sum()), 'total': 2 * int((allbad & ~F0).sum()), 'bad': 2 * int(allbad.sum())}
    assert out['T'] == T, 'frame: |T|'
    assert not (allbad & ~F0 & ~Np & ~Tset & ~S & ~W).any(), 'frame: the cover'
    assert not (Sp & (sP != sPp)[None, :]).any(), 'frame: sigma(P) != sigma(P\') on S\''
    assert not (bs[3 ** j0] & S).any()
    Is, Js = np.nonzero(S); tau = sP[Js]
    # Lemma Q
    nq = 0
    for d in sorted(bs):
        if v3(d) == j0 and bs[d][Is, Js].any():
            e = d // 3 ** j0; nq += 1
            assert sorted(p % e for p in P) == sorted(q % e for q in Pp), 'Q fails at e = %d' % e
    out['Qdivs'] = nq
    lB, i = heavy_list(B, n); out['listB'] = lB; out['i'] = i
    IA = Is & 0x3FF; JA = ((Is >> 10) & 1) | (((Js & 0x3FF) ^ 0x300) << 1)
    IA2 = Is & 0x3FF; JA2 = ((Is >> 10) & 1) | ((Js & 0xFF) << 1) | ((((Js >> 10) & 3) ^ 3) << 9)
    NpA, AA, PureA, ExcA, dblA = side(list(C) + list(P), n3, i, IA, JA, tau, bs, Is, Js, j0, 'A', out)
    NpA2, AA2, PureA2, ExcA2, dblA2 = side(list(C) + list(Pp), n3, i, IA2, JA2, tau, bs, Is, Js, j0, 'A2', out)
    out['placement'] = 'no level of 5'; kind = None; sa = None
    if i is not None:
        q = 5 ** i; rP = sorted(p % q for p in P); rPp = sorted(x % q for x in Pp); cB = sizes(B, q)
        one_group = len(set(b % (q // 5) for b in B)) == 1
        assert one_group
        if rP != rPp:
            kind = 'noncong'
            out['placement'] = 'not congruent modulo 5^i: P in classes of %s, P\' in classes of %s' % ([cB[r] for r in rP], [cB[r] for r in rPp])
            # Lemma SP (I)
            assert AA[IA, JA].all() and AA2[IA2, JA2].all(), 'SP-I: eta(S) not in A(A)'
            assert not dblA.any() and not dblA2.any(), 'SP-I: eta not one-to-one'
            assert out['S'] <= min(out['AA'], out['AA2']) <= A22, 'SP-I: |S| > |A(A)|'
            out['S1'] = 2 * int(PureA[IA, JA].sum()); assert out['S1'] == 0
        elif rP[0] == rP[1]:
            kind = 'in'; sa = cB[rP[0]]; a_res = rP[0]
            out['placement'] = 'P u P\' is a class of four' if sa == 4 else 'both pairs inside one class of %d' % sa
            # Lemma SP (II)
            s_list = [cB[a_res]] + [v for r, v in sorted(cB.items()) if r != a_res]
            while len(s_list) < 5: s_list.append(0)
            qq = Q(s_list, 0); out['Q'] = qq
            for PureX, IX, JX, dbl, tag in ((PureA, IA, JA, dblA, 'A'), (PureA2, IA2, JA2, dblA2, 'A2')):
                s1 = PureX[IX, JX]
                assert (tau[s1] != 0).all(), 'SP-II: tau = 0 in S_1'
                n1 = 2 * int(s1.sum()); out['S1' + tag] = n1
                assert n1 <= qq, 'SP-II: |S_1| > Q'
                assert out['S'] - n1 <= out['NpNotPure' + tag] + out['ExcNotPure' + tag], 'SP-II: the rest'
                if lB is not None:
                    lX = out['list' + tag]; assert lX == less(lB, lB.index(sa), 2)
                    assert out['S'] <= qq + REST[lX], 'SP-II: |S| > Q + rest'
                    if lX in SIX22: assert not dbl.any(), 'SP-II: eta not one-to-one under one of the six lists'
            out['S1'] = out['S1A']
        else:
            kind = 'same'; out['placement'] = 'both pairs split in the same two classes (of %s)' % [cB[r] for r in rP]
            out['S1'] = 2 * int(PureA[IA, JA].sum())
    if lB is not None:
        assert out['NpB'] <= N24[lB], 'N24 (b)'
        if not (lB == (6,6,4,4,4) and kind == 'in' and sa == 4):
            sb, tb = bound(lB, kind, sa); out['boundS'] = sb; out['boundTotal'] = tb
            assert out['S'] <= sb, 'Theorem 1: |S|'
            assert out['total'] <= tb, 'Theorem 1: the total'
    else:
        assert out['NpB'] <= NH24, 'H24 6'
        assert out['total'] <= NOTHEAVY, 'Theorem 2'
        out['boundTotal'] = NOTHEAVY
    return out
def show(o):
    keys = ['listB', 'placement', 'S', 'S1', 'Q', 'boundS', 'AA', 'NpA', 'ExcA', 'dblA', 'listA', 'AA2', 'NpA2', 'ExcA2', 'dblA2', 'listA2', 'W', 'NpB', 'total', 'boundTotal', 'Qdivs']
    return '%s Z_%d: ' % (o['label'], o['n']) + '; '.join('%s %s' % (k, str(o[k]).replace(' ', '')) for k in keys if k in o)
# ---------------------------------------------------------------- builders
def build(rng, n, l, kind, sa=None, sb=None, seven='rand', split=None, sub25=None, three='plain'):
    """a multiset of the row on Z_n (n = 3^a 5^b 7 [11]) that is one full group l modulo 5 (l: five sizes, any order
    is drawn), with the pairs placed by kind:
     ('in', sa): both pairs inside a class of sa;  ('two', sa, sb): P inside a class of sa, P' inside another of sb;
     ('onesplit', sa): P inside a class of sa, P' with its elements in two other-or-same classes (random);
     ('splitdiff',): both pairs split, not in the same two classes;  ('same',): both pairs split in the same two classes.
    seven: 'rand' (random residues modulo 7), 'full' (B one full group (4,4,4,4,4,2,2) modulo 7 with P u P' one class of
    four, when the placement allows the pairs' residues modulo 7 to be equal), 'eq' (P, P' congruent modulo 7, C random),
    'pairs' (C in ten pairs of equal residues modulo 7)."""
    cls = list(rng.permutation(5)); szs = dict(zip(cls, l))          # residue modulo 5 -> size
    def pick(size, avoid=()):
        c = [r for r in cls if szs[r] == size and r not in avoid]
        return int(c[rng.integers(len(c))]) if c else None
    if kind == 'in':
        a = pick(sa); r5P = [a, a]; r5Pp = [a, a]
    elif kind == 'two':
        a = pick(sa); b = pick(sb, (a,)); r5P = [a, a]; r5Pp = [b, b]
    elif kind == 'onesplit':
        a = pick(sa); r5P = [a, a]
        while True:
            x, y = [int(v) for v in rng.choice(5, 2, replace=False)]
            cnt = {r: 0 for r in cls}; cnt[a] += 2; cnt[x] += 1; cnt[y] += 1
            if all(cnt[r] <= szs[r] for r in cls): break
        r5Pp = [x, y]
    elif kind == 'splitdiff':
        while True:
            x, y = [int(v) for v in rng.choice(5, 2, replace=False)]; z, w = [int(v) for v in rng.choice(5, 2, replace=False)]
            cnt = {r: 0 for r in cls}
            for v in (x, y, z, w): cnt[v] += 1
            if sorted((x, y)) != sorted((z, w)) and all(cnt[r] <= szs[r] for r in cls): break
        r5P = [x, y]; r5Pp = [z, w]
    elif kind == 'same':
        x, y = [int(v) for v in rng.choice(5, 2, replace=False)]; r5P = [x, y]; r5Pp = [x, y]
    else: raise ValueError(kind)
    left = dict(szs)
    for v in r5P + r5Pp: left[v] -= 1
    assert all(v >= 0 for v in left.values())
    r5C = [r for r in cls for _ in range(left[r])]; assert len(r5C) == 20
    # residues modulo 7
    if seven == 'full':
        s7 = list(rng.permutation(7)); r7P = [int(s7[0])] * 2; r7Pp = [int(s7[0])] * 2
        r7C = [int(s7[k]) for k in (1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6)]
        r7C = [r7C[k] for k in rng.permutation(20)]
    elif seven == 'eq':
        r7P = [int(v) for v in rng.integers(0, 7, 2)]; r7Pp = list(r7P) if rng.random() < 0.7 else [r7P[1], r7P[0]]
        r7C = [int(v) for v in rng.integers(0, 7, 20)]
    elif seven == 'pairs':
        r7P = [int(rng.integers(7))] * 2; r7Pp = list(r7P)
        r7C = [int(v) for v in rng.integers(0, 7, 10) for _ in (0, 1)]; r7C = [r7C[k] for k in rng.permutation(20)]
    else:
        r7P = [int(v) for v in rng.integers(0, 7, 2)]; r7Pp = [int(v) for v in rng.integers(0, 7, 2)]; r7C = [int(v) for v in rng.integers(0, 7, 20)]
    mods = []; resC = [[] for _ in range(20)]; resP = [[], []]; resPp = [[], []]
    p3 = 1
    while n % (p3 * 3) == 0: p3 *= 3
    mods.append(p3)
    for k in range(20): resC[k].append(3 * int(rng.integers(p3 // 3)) if three == 'plain' else 0)
    for k in range(2):
        resP[k].append(1 + 3 * (int(rng.integers(p3 // 3)) if three == 'plain' else 0)); resPp[k].append(2 + 3 * (int(rng.integers(p3 // 3)) if three == 'plain' else 0))
    if three == 'eqpairs' or (three == 'plain' and rng.random() < 0.5):        # the two elements of each pair congruent modulo the power of 3
        resP[1][-1] = resP[0][-1]; resPp[1][-1] = resPp[0][-1]
    p5 = 5
    while n % (p5 * 5) == 0: p5 *= 5
    mods.append(p5)
    def r25(r, how):
        if p5 == 5: return r
        return r + 5 * int(how)
    if p5 == 5:
        for k in range(20): resC[k].append(r5C[k])
        for k in range(2): resP[k].append(r5P[k]); resPp[k].append(r5Pp[k])
    else:
        # modulo 25: sub25 = None: random upper digits; 'ten': inside every class modulo 5 the elements of A = C + P go two and two to
        # the five subclasses as long as they last (a class of ten of A is (2,2,2,2,2) modulo 25), and P' gets the digits of P
        if sub25 == 'ten':
            dig = {}; resA = [(r5C[k], ('C', k)) for k in range(20)] + [(r5P[k], ('P', k)) for k in range(2)]
            byc = {}
            for r, who in resA: byc.setdefault(r, []).append(who)
            for r, lst in byc.items():
                # P's elements first so that they share a subclass when they lie in one class
                lst = sorted(lst, key=lambda w: w[0] != 'P'); start = int(rng.integers(5))
                for pos, who in enumerate(lst): dig[who] = (start + pos // 2) % 5
            for k in range(20): resC[k].append(r5C[k] + 5 * dig[('C', k)])
            for k in range(2): resP[k].append(r5P[k] + 5 * dig[('P', k)])
            for k in range(2): resPp[k].append(r5Pp[k] + 5 * (dig[('P', k)] if r5Pp[k] == r5P[k] else int(rng.integers(5))))
        else:
            for k in range(20): resC[k].append(r5C[k] + 5 * int(rng.integers(5)))
            for k in range(2): resP[k].append(r5P[k] + 5 * int(rng.integers(5))); resPp[k].append(r5Pp[k] + 5 * int(rng.integers(5)))
    if n % 7 == 0:
        mods.append(7)
        for k in range(20): resC[k].append(r7C[k])
        for k in range(2): resP[k].append(r7P[k]); resPp[k].append(r7Pp[k])
    if n % 11 == 0:
        mods.append(11)
        # (4, 2^10) modulo 11 with P u P' the class of four when seven == 'full'; else random
        if seven == 'full':
            s11 = list(rng.permutation(11)); r11C = [int(s11[1 + k // 2]) for k in range(20)]; r11C = [r11C[k] for k in rng.permutation(20)]
            for k in range(20): resC[k].append(r11C[k])
            for k in range(2): resP[k].append(int(s11[0])); resPp[k].append(int(s11[0]))
        else:
            for k in range(20): resC[k].append(int(rng.integers(11)))
            for k in range(2): resP[k].append(int(rng.integers(11))); resPp[k].append(int(rng.integers(11)))
    M = 1
    for m in mods: M *= m
    assert M == n, (mods, n)
    C = [crt(r, mods) for r in resC]; P = [crt(r, mods) for r in resP]; Pp = [crt(r, mods) for r in resPp]
    return C, P, Pp
if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3]); limit = float(sys.argv[4]) if len(sys.argv) > 4 else 780.0
    rng = np.random.default_rng(seed); t0 = time.time(); done = 0
    print('family %s, seed %d' % (fam, seed), flush=True)
    jobs = []
    if fam == 'in':            # both pairs inside one class, every list and class size, 7 full and 7 at random
        for l in HEAVY24:
            for sa in sorted(set(l), reverse=True):
                if sa >= 4:
                    for seven in ('full', 'eq'): jobs.append((105, l, 'in', dict(sa=sa, seven=seven)))
    elif fam == 'noncong':     # the pairs not congruent modulo 5: two classes (a class of two among them), one split, split in different classes
        for l in HEAVY24:
            ss = sorted(set(l), reverse=True)
            pairs = [(x, y) for x in ss for y in ss if (x != y or l.count(x) > 1)]
            x, y = pairs[int(rng.integers(len(pairs)))]; jobs.append((105, l, 'two', dict(sa=x, sb=y, seven='full')))
            if 2 in l:
                x = ss[int(rng.integers(len(ss) - 1))] if len(ss) > 1 else 2
                if x != 2 or l.count(2) > 1: jobs.append((105, l, 'two', dict(sa=x, sb=2, seven='full')))
            jobs.append((105, l, 'onesplit', dict(sa=ss[int(rng.integers(len(ss)))], seven='full')))
            jobs.append((105, l, 'splitdiff', dict(seven='full')))
    elif fam == 'same':        # both pairs split in the same two classes
        for l in HEAVY24:
            for seven in ('full', 'eq'): jobs.append((105, l, 'same', dict(seven=seven)))
    elif fam == 'ten':         # modulo 25: the classes of A two and two in the subclasses (a class of ten is (2,2,2,2,2)); both pairs inside one class
        for l in HEAVY24:
            for sa in sorted(set(l), reverse=True):
                if sa >= 4 and max(less(l, l.index(sa), 2)) >= 10: jobs.append((525, l, 'in', dict(sa=sa, seven='full', sub25='ten', three='eqpairs')))
    elif fam == 'nine':        # 9 in the modulus, so that W is not empty: the placements of Theorem 1 with the least room
        for l, kind, kw in (((8,4,4,4,4), 'in', dict(sa=4)), ((10,4,4,4,2), 'in', dict(sa=4)), ((6,6,6,4,2), 'in', dict(sa=4)), ((8,6,4,4,2), 'in', dict(sa=4)),
                            ((8,4,4,4,4), 'in', dict(sa=8)), ((8,4,4,4,4), 'same', {}), ((6,6,4,4,4), 'same', {}), ((6,6,4,4,4), 'in', dict(sa=6))):
            kw = dict(kw); kw['seven'] = 'full'; jobs.append((315, l, kind, kw))
    elif fam == 'eleven':      # 11 in the modulus
        for l, kind, kw in (((8,4,4,4,4), 'in', dict(sa=4)), ((8,4,4,4,4), 'in', dict(sa=8)), ((10,4,4,4,2), 'in', dict(sa=10)), ((6,6,6,4,2), 'two', dict(sa=6, sb=6)),
                            ((8,6,4,4,2), 'same', {})):
            kw = dict(kw); kw['seven'] = 'full'; jobs.append((1155, l, kind, kw))
    else: raise SystemExit('unknown family')
    kinds = {}
    while done < count and time.time() - t0 < limit:
        n, l, kind, kw = jobs[done % len(jobs)]
        C, P, Pp = build(rng, n, l, kind, **kw)
        try:
            o = analyse(C, P, Pp, n, label='%s-%d-%d' % (fam, seed, done))
        except AssertionError as ex:
            print('FAIL %s: C = %s, P = %s, P\' = %s on Z_%d (%s, %s, %s)' % (ex, C, P, Pp, n, l, kind, kw), flush=True); raise
        print(show(o) + '; seven %s; C = %s, P = %s, P\' = %s' % (kw.get('seven'), C, P, Pp), flush=True)
        kinds[(n, l, o['placement'].split(':')[0])] = kinds.get((n, l, o['placement'].split(':')[0]), 0) + 1
        done += 1
    print('multisets counted: %d (each over all 16777216 signings); failed assertions: 0; %.0f s' % (done, time.time() - t0))
