"""Tests of the graph-level and state-level statements (files ShareGreedy, ShareLex, ShareValsUp, ShareInside,
ShareOutside) and, with the product weights of the family, of ShareFamSum and ShareFamIneq.
usage: t_graph.py 3,5,7,9 [loops] [random K seed]     every graph on V (or K random graphs), every state."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from share_lib import *

V = [int(x) for x in sys.argv[1].split(',')]; n = len(V); N = 1 << n
loops = 'loops' in sys.argv
weights = all(p % 2 == 1 and p >= 3 for p in V)
if 'random' in sys.argv:
    K = int(sys.argv[sys.argv.index('random') + 1]); random.seed(int(sys.argv[sys.argv.index('random') + 2]))
    def graphs():
        pairs = list(itertools.combinations(range(n), 2))
        for _ in range(K):
            nb = [0] * n; pr = random.random()
            for (i, j) in pairs:
                if random.random() < pr: nb[i] |= 1 << j; nb[j] |= 1 << i
            yield 0, nb
else:
    def graphs(): return all_graphs(n, loops)
states = list(itertools.product((1, -1, 0), repeat=n))
svs = [(s, svtable(V, s), oddflat_sets(n, s), state_weight(V, s) if weights else None) for s in states]
relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
fail = {}
def chk(name, ok, *info):
    if not ok:
        fail[name] = fail.get(name, 0) + 1
        if fail[name] <= 3: print('FAIL', name, V, info)
cnt = {k: 0 for k in ('graphs', 'spec', 'first', 'two_greedy', 'states', 'S2_equal', 'S3_equal', 'badpairs>0')}
worst = Fr(0)
for code, nb in graphs():
    g = G(V, nb); cnt['graphs'] += 1
    # ShareGreedy
    for T in range(N):
        gt = g.g[T]
        chk('greedy_subset_left', T & ~gt == 0, code, T)
        for w in range(n):
            if T >> w & 1: continue
            rhs = all(not (nb[w] >> u & 1) for u in bits(gt) if (T >> u & 1) or u < w)
            chk('greedy_spec', bool(gt >> w & 1) == rhs, code, T, w); cnt['spec'] += 1
        if g.indep[T]:
            chk('greedy_indep', g.indep[gt], code, T)
            chk('greedy_mem_mis', gt in g.old, code, T)
    for U in g.mis: chk('greedy_eq_self_of_mis', g.g[U] == U, code, U)
    # ShareLex
    for U in g.mis:
        for T in g.sub[U]:
            if g.g[T] != U:
                chk('greedy_first', lexLT(g.g[T], U), code, T, U); cnt['first'] += 1
    for T in range(N):
        for T2 in range(N):
            if g.indep[T | T2] and g.g[T] != g.g[T2] and (T2 & ~g.g[T]) and (T & ~g.g[T2]):
                chk('two_greedy_bad', g.bad2(T | T2, T ^ T2), code, T, T2); cnt['two_greedy'] += 1
    # state level
    EPsi = Fr(0); Evals = Fr(0); Ebad = Fr(0); Enon = Fr(0)
    for s, sv, of, w in (svs if 'nostates' not in sys.argv else []):
        cnt['states'] += 1
        vi = {sv[T] for T in of if g.indep[T]}
        va = {sv[T] for T in of}
        non = sum(1 for T in of if not g.indep[T])
        ofset = set(of)
        Psi = 0
        for U in g.mis:
            a = {sv[T] for T in g.sub[U] if T in ofset}
            b = {sv[T] for T in g.old[U] if T in ofset}
            Psi += len(a - b)
        byv = {}
        for T in of: byv.setdefault(sv[T], []).append(T)
        bin_ = bout = 0
        for grp in byv.values():
            if len(grp) < 2: continue
            for T in grp:
                for T2 in grp:
                    if T != T2 and g.bad(T | T2, T ^ T2):
                        if g.indep[T] and g.indep[T2]: bin_ += 1
                        else: bout += 1
        # inside_pair_bad (file G): new sets of two different maximal independent sets with the same value
        newv = {}
        for U in g.mis:
            b = {sv[T] for T in g.old[U] if T in ofset}
            for T in g.sub[U]:
                if T in ofset and sv[T] not in b: newv.setdefault(sv[T], []).append((U, T))
        for lst in newv.values():
            for (U, T) in lst:
                for (U2, T2) in lst:
                    if U != U2:
                        cnt['inside_pair'] = cnt.get('inside_pair', 0) + 1
                        chk('inside_pair_bad', T != T2 and g.bad(T | T2, T ^ T2) and g.indep[T] and g.indep[T2], code, s, U, T, U2, T2)
        chk('S1 svals_indep_card_le_Psi', len(vi) <= Psi, code, s)
        chk('S2 two_Psi_le', 2 * Psi <= 2 * len(vi) + bin_, code, s)
        chk('S3 nonindep_le', 2 * len(vi) + 2 * non <= 2 * len(va) + bout, code, s)
        if 2 * Psi == 2 * len(vi) + bin_: cnt['S2_equal'] += 1
        if 2 * len(vi) + 2 * non == 2 * len(va) + bout: cnt['S3_equal'] += 1
        if bin_ + bout: cnt['badpairs>0'] += 1
        if weights:
            EPsi += w * Psi; Evals += w * len(va); Ebad += w * (bin_ + bout); Enon += w * non
    if weights and 'nostates' not in sys.argv:
        Wnon = sum(g.wtS[T] for T in range(N) if popc(T) & 1 and not g.indep[T])
        Xp = Fr(0)
        for T in range(N):
            if not popc(T) & 1: continue
            for T2 in range(N):
                if T2 != T and popc(T2) & 1 and g.bad(T | T2, T ^ T2):
                    Xp += g.wtS[T | T2] * relM[T ^ T2] / 2 ** popc(T ^ T2)
        chk('fam_sum_nonindep (product law)', Enon == Wnon, code)
        chk('fam_sum_bad (product law)', Ebad == Xp, code)
        chk('fam_Psi_le (product law)', EPsi <= Evals, code, EPsi, Evals)
        chk('E[bad pairs] <= 2 E[non-independent odd flat]', Ebad <= 2 * Enon, code)
        if Enon > 0: worst = max(worst, Ebad / (2 * Enon))
print(V, 'loops' if loops else '', ' '.join(sys.argv[2:]), '|', cnt, '| failures:', fail if fail else 'none',
      '| largest E[bad]/(2 E[non]):', float(worst) if weights else 'no weights (V not odd >= 3)')
