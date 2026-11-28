"""Tests, on real signings, of the system-level statements: ShareA (vals_eq, fam_indepSets), ShareB (flat_count),
ShareC (transfer), ShareI (fam_flat, fam_pair), ShareQ (Psi_transfer) and the final theorem.  Exact integers.
usage: t_prob.py count | transfer | fam V | sys V trials cap seed"""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from share_lib import *

def st_of(masks, eps):
    """the state of each number at the signing eps (ShareAux.st): FlatPlus first, then FlatMinus, else none"""
    out = []
    for m in masks:
        b = eps & m
        out.append(1 if b == m else (-1 if b == 0 else 0))
    return tuple(out)

mode = sys.argv[1]
if mode == 'count':
    random.seed(1); c = 0; bad = 0
    for _ in range(400):
        n = random.randint(1, 10); k = random.randint(0, 4)
        elems = list(range(n)); random.shuffle(elems)
        sets = []; pos = 0
        for i in range(k):
            sz = random.randint(1, 3)
            if pos + sz > n: break
            sets.append(sum(1 << x for x in elems[pos:pos + sz])); pos += sz
        e = [random.choice((1, -1)) for _ in sets]
        cnt = sum(1 for eps in range(1 << n) if all(s == x for s, x in zip(st_of(sets, eps), e)))
        c += 1
        if cnt * 2 ** sum(popc(m) for m in sets) != 2 ** n: bad += 1
    print('flat_count:', c, 'random systems (up to 10 elements, up to 4 nonempty disjoint sets), failures:', bad)
    # the hypothesis "nonempty" is needed: an empty set has state some true only
    cnt = sum(1 for eps in range(4) if st_of([0], eps) == (-1,))
    print('  (an empty set prescribed "-": count', cnt, 'instead of 2^2: the hypothesis hn is needed)')

if mode == 'transfer':
    random.seed(2); c = 0; bad = 0; sizes = {}
    for _ in range(300):
        k = random.randint(1, 3); szs = [random.choice((0, 1, 2, 2, 3, 4)) for _ in range(k)]
        def system():
            n = sum(szs) + random.randint(0, 3)
            if n == 0: n = 1
            elems = list(range(n)); random.shuffle(elems); sets = []; pos = 0
            for sz in szs: sets.append(sum(1 << x for x in elems[pos:pos + sz])); pos += sz
            extra = [random.randrange(1 << n) for _ in range(2)]      # sets of numbers outside U: any
            return n, sets, extra
        n1, s1, x1 = system(); n2, s2, x2 = system()
        if n1 > 11 or n2 > 11: continue
        tbl = {}
        def phi(stU):
            if stU not in tbl: tbl[stU] = random.randint(0, 5)
            return tbl[stU]
        L = sum(phi(st_of(s1, eps)) for eps in range(1 << n1)) * 2 ** n2
        R = sum(phi(st_of(s2, eps)) for eps in range(1 << n2)) * 2 ** n1
        c += 1; bad += L != R
        for z in szs: sizes[z] = sizes.get(z, 0) + 1
    print('transfer:', c, 'random pairs of systems, random functions of the state on U, failures:', bad, '; set sizes used:', dict(sorted(sizes.items())))

def family(V):
    masks = []; pos = 0
    for p in V: masks.append(((1 << (p - 1)) - 1) << pos); pos += p - 1
    return pos, masks

if mode == 'fam':
    V = [int(x) for x in sys.argv[2].split(',')]; n = len(V); N = 1 << n
    c, masks = family(V); cnt = {}
    for eps in range(1 << c):
        s = st_of(masks, eps); cnt[s] = cnt.get(s, 0) + 1
    okw = all(Fr(cnt.get(s, 0), 2 ** c) == state_weight(V, s) for s in itertools.product((1, -1, 0), repeat=n))
    print('family on', V, ':', c, 'elements,', 1 << c, 'signings; the law of the state is the product law:', okw)
    relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
    g = G(V, [0] * n); bad1 = bad2 = 0; c1 = c2 = 0; pos = 0
    svc = {s: svtable(V, s) for s in cnt}
    for T in range(N):
        flat = sum(k for s, k in cnt.items() if all(s[i] != 0 for i in bits(T)))
        c1 += 1; bad1 += Fr(flat) != 2 ** c * g.wtS[T]
        for T2 in range(N):
            Y = T | T2
            both = sum(k for s, k in cnt.items() if all(s[i] != 0 for i in bits(Y)) and svc[s][T] == svc[s][T2])
            c2 += 1; bad2 += Fr(both) != 2 ** c * g.wtS[Y] * relM[T ^ T2] / 2 ** popc(T ^ T2)
            if both and T != T2: pos += 1
    print('  fam_flat:', c1, 'sets T, failures:', bad1, '; fam_pair:', c2, 'pairs (T, T\'), failures:', bad2,
          '; pairs of different sets with a positive count:', pos)

if mode == 'sys':
    V = [int(x) for x in sys.argv[2].split(',')]; trials = int(sys.argv[3]); cap = int(sys.argv[4]); random.seed(int(sys.argv[5]))
    n = len(V); N = 1 << n; c, fmasks = family(V)
    states = list(itertools.product((1, -1, 0), repeat=n)); svc = {s: svtable(V, s) for s in states}
    ofc = {s: oddflat_sets(n, s) for s in states}
    wts = {s: state_weight(V, s) for s in states}
    Kfam = sum(wts[s] * len({svc[s][T] for T in ofc[s]}) for s in states)     # count V famA / 2^c, by the product law
    done = 0; f_vals = f_S1 = f_tr = f_main = 0; eqm = 0; gap = None
    while done < trials:
        m = random.randint(max(p - 1 for p in V), cap)
        A = [set(random.sample(range(m), p - 1)) for p in V]
        used = sorted(set().union(*A)); ren = {x: i for i, x in enumerate(used)}
        masks = [sum(1 << ren[x] for x in a) for a in A]; m = len(used)
        nb = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and masks[i] & masks[j]: nb[i] |= 1 << j
        if not any(nb): continue
        g = G(V, nb); done += 1
        cntS = {}; count = 0; sumPsi = 0
        for eps in range(1 << m):
            s = st_of(masks, eps); cntS[s] = cntS.get(s, 0) + 1
        def Psi(s):
            ofs = set(ofc[s]); sv = svc[s]
            return sum(len({sv[T] for T in g.sub[U] if T in ofs} - {sv[T] for T in g.old[U] if T in ofs}) for U in g.mis)
        for s, k in cntS.items():
            sv = svc[s]
            # vals by the fixed definitions: admissible = odd, all flat, sets pairwise disjoint; value = sum of +-p
            vals = set()
            for T in range(N):
                if popc(T) & 1 and all(s[i] != 0 for i in bits(T)) and \
                   all(masks[i] & masks[j] == 0 for i in bits(T) for j in bits(T) if i != j):
                    vals.add(sum(V[i] if s[i] == 1 else -V[i] for i in bits(T)))
            vi = {sv[T] for T in ofc[s] if g.indep[T]}
            f_vals += vals != vi
            P = Psi(s); f_S1 += len(vi) > P
            count += k * len(vals); sumPsi += k * P
        famPsi = sum(wts[s] * Psi(s) for s in states)                # (sum over the family's signings) / 2^c
        f_tr += Fr(sumPsi, 2 ** m) != famPsi
        f_main += Fr(count, 2 ** m) > Kfam
        eqm += Fr(count, 2 ** m) == Kfam
        d = Kfam - Fr(count, 2 ** m)
        if gap is None or d < gap: gap = d
    print('systems on', V, 'with a shared element:', done, '; vals_eq failures:', f_vals, '; S1 failures:', f_S1,
          '; Psi_transfer failures:', f_tr, '; above the family:', f_main, '; equal to the family:', eqm, '; least gap:', gap)
