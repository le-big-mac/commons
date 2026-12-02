# Referee's analysis of one multiset: exact sets by divisor (refcount.py), the 5-tree, and the clauses of
# Statements 1, 2, 3, 4, 4b of the text H24, each ASSERTED (a failure raises Refuted with the multiset).
import numpy as np
from math import comb
from refcount import bad_sets, union, sign_matrix, divisors
from refstruct import tool1, Z, EXC_M, C5_KEYS, case_of, eplus_parts

class Refuted(Exception):
    pass

def need(cond, what, B, n, extra=None):
    if not cond:
        raise Refuted('%s ; n = %d ; B = %s ; %s' % (what, n, list(B), extra))

def v5(n):
    k = 0
    while n % 5 == 0:
        n //= 5; k += 1
    return k

def level_groups(B, k):
    """groups at level k of the 5-tree: class modulo 5^(k-1) -> {class modulo 5^k -> element indices}"""
    gr = {}
    for idx, b in enumerate(B):
        gr.setdefault(b % 5 ** (k - 1), {}).setdefault(b % 5 ** k, []).append(idx)
    return gr

def structure(gr):
    full = sorted((tuple(sorted((len(c) for c in g.values()), reverse=True)) for g in gr.values() if len(g) == 5), reverse=True)
    outside = tuple(sorted((len(c) for g in gr.values() if len(g) < 5 for c in g.values()), reverse=True))
    ng = sum(1 for g in gr.values() if len(g) < 5)
    return tuple(full), outside, ng

def setdiff(a, b):
    return np.setdiff1d(a, b, assume_unique=True)

def subset(a, b):
    return len(setdiff(a, b)) == 0

def analyse(B, n):
    """Counts everything and asserts the clauses of the case of B.  Returns a dict of what was found."""
    B = list(B)
    bs = bad_sets(B, n)
    a5 = v5(n)
    Np = union(*[bs[d][0] for d in bs])
    A = union(*[bs[d][0] for d in bs if d % 5])
    pure = {k: bs[5 ** k][0] for k in range(1, a5 + 1)}
    mixed = {k: union(*[bs[d][0] for d in bs if v5(d) == k and d != 5 ** k]) for k in range(1, a5 + 1)}
    atlev = {k: union(*[bs[d][0] for d in bs if v5(d) == k]) for k in range(1, a5 + 1)}
    tot_all = {k: sum(bs[d][1] for d in bs if v5(d) == k) for k in range(1, a5 + 1)}   # F_0 included
    gr = {k: level_groups(B, k) for k in range(1, a5 + 1)}
    st = {k: structure(gr[k]) for k in range(1, a5 + 1)}
    live = {k: len(st[k][0]) > 0 for k in range(1, a5 + 1)}
    info = {'N': len(Np), 'A': len(A)}
    for k in range(1, a5 + 1):
        # Tool 1's number is exact (the text's definition of P(S)); a check of my counter against my formula too
        need(len(pure[k]) == tool1(st[k][0], st[k][1]), 'Tool 1 not exact at level %d: %d against %d' % (k, len(pure[k]), tool1(st[k][0], st[k][1])), B, n)
        if not live[k]:
            need(len(pure[k]) == 0, 'pure signing at a level that is not live', B, n)
    for k in range(1, a5 + 1):                 # Statement 1 as such, at EVERY level k (the referee's second version)
        cls_k = [c for g in gr[k].values() for c in g.values()]
        if len(gr[k]) <= 4:
            need(all(not live[kk] for kk in range(1, k)), 'Statement 1 (a) at level %d' % k, B, n)
        if any(len(c) == 1 for c in cls_k):
            need(all(tot_all[kk] == 0 for kk in range(k + 1, a5 + 1)), 'Statement 1 (b) at level %d' % k, B, n)
        if all(len(c) % 2 == 0 for c in cls_k) and all(len(pure[kk]) == 0 for kk in range(1, k)):
            need(all(not live[kk] for kk in range(1, k)), 'Statement 1 (c) at level %d' % k, B, n)
    lows = [k for k in range(1, a5 + 1) if len(pure[k])]
    if not lows:
        info['case'] = 'no5'
        return info
    i = lows[0]
    full, outside, ng = st[i]
    case = case_of(full, outside, ng)
    info.update(case=case, i=i, st=st[i], P=len(pure[i]))
    P = len(pure[i])
    Tpp = setdiff(mixed[i], pure[i])                       # T''(B, i)
    info['Tpp'] = len(Tpp)
    classes_i = [c for g in gr[i].values() for c in g.values()]
    S = None
    def sums_on(idxs, cls):
        M = sign_matrix(idxs)
        return M[:, cls].sum(1)
    if case in ('M', 'O24'):
        # Statement 2 (alpha), (beta)
        need(any(len(c) == 1 for c in classes_i) and len(gr[i]) <= 4, 'hypotheses of Statement 2', B, n)
        # (a) with Statement 1 (a), (b)
        need(all(not live[k] for k in range(1, i)), 'Statement 2 (a)/1 (a): a live level below i', B, n)
        need(all(tot_all[k] == 0 for k in range(i + 1, a5 + 1)), 'Statement 2 (a)/1 (b): a signing at a higher exponent of 5', B, n)
        need(lows == [i], 'Statement 2 (a): another level with a pure signing', B, n)
        # (b)
        need(subset(Np, union(pure[i], A, Tpp)), 'Statement 2 (b): a signing of N\' outside Pure, A, T\'\'', B, n)
        need(len(union(pure[i], A, Tpp)) == len(Np), 'Statement 2 (b) union', B, n)
        # (c)
        need(sum(1 for G in full if G[0] % 2 == 1) >= 2, 'Statement 2 (c): two odd full groups', B, n)
        x = EXC_M.get((full, outside), 0)
        need(len(Tpp) <= x, 'Statement 2 (c): |T\'\'| = %d above %d for %s' % (len(Tpp), x, st[i]), B, n)
        if len(Tpp) and case == 'M':
            M = sign_matrix(Tpp)
            fg = [g for g in gr[i].values() if len(g) == 5]
            for g in fg:
                cl = sorted(g.values(), key=len)
                singles = [c[0] for c in cl if len(c) == 1]
                w = M[:, singles[0]]
                need(np.all(M[:, singles] == w[:, None]), 'form: single elements of a full group', B, n)
                for c in cl:
                    if len(c) == 13:
                        need(np.all(M[:, c] == -w[:, None]), 'form: the class of thirteen has not the sign -w', B, n)
                    if len(c) == 3:
                        need(np.all(M[:, c].sum(1) == w), 'form: the class of three has not the sum w', B, n)
            for g in gr[i].values():
                if len(g) < 5:
                    for c in g.values():
                        if len(c) == 2:
                            need(np.all(M[:, c].sum(1) == 0), 'form: class of two', B, n)
                        if len(c) == 14:
                            need(np.all(np.abs(M[:, c].sum(1)) == 14), 'form: class of fourteen', B, n)
        # (d)
        need(len(Np) <= P + x + 2056, 'Statement 2 (d)', B, n)
        if case == 'M':
            need(len(Np) <= 12364, 'Statement 2 (d): above 12364', B, n)
        info['x'] = x
    elif case == 'E+':
        H = full[0]
        Hgroup = [g for g in gr[i].values() if len(g) == 5][0]
        Hidx = [e for c in Hgroup.values() for e in c]
        R = 24 - sum(H)
        need(len(full) == 1 and R >= 8, 'hypotheses of Statement 3', B, n)
        # (a)
        need(all(len(c) % 2 == 0 for c in classes_i), 'Statement 3 (a): an odd class', B, n)
        need(all(not live[k] for k in range(1, i)), 'Statement 3 (a)/1 (c): a live level below i', B, n)
        # (b)
        big = [c for c in classes_i if len(c) >= 10]
        need(max(H) + min(H) <= 10 and max(len(c) for c in classes_i) <= 14 and len(big) <= 1, 'Statement 3 (b)', B, n)
        need(all(c[0] not in Hidx for c in big), 'Statement 3 (b): K_0 inside H', B, n)
        # (c)
        Tplus = union(*[atlev[k] for k in range(i + 1, a5 + 1) if live[k]])
        Thigh = union(*[atlev[k] for k in range(i + 1, a5 + 1)])
        need(subset(Np, union(pure[i], A, Tpp, Tplus)), 'Statement 3 (c): a signing of N\' outside the four sets', B, n)
        # (d)
        tpb, tppb = eplus_parts(full, outside)
        need(len(Tpp) <= tppb, 'Statement 3 (d): |T\'\'| = %d above %d for %s' % (len(Tpp), tppb, st[i]), B, n)
        if len(Tpp):
            M = sign_matrix(Tpp)
            K = big[0]
            need(len(K) == 14 and np.all(np.abs(M[:, K].sum(1)) == 14), 'Statement 3 (d): form on the class of fourteen', B, n)
            sums = np.stack([M[:, c].sum(1) for c in Hgroup.values()], axis=1)
            need(np.all(sums == sums[:, :1]), 'Statement 3 (d): five equal sums on H', B, n)
        # (e)
        need(len(Tplus) <= tpb, 'Statement 3 (e): |T+| = %d above %d for %s' % (len(Tplus), tpb, st[i]), B, n)
        need(len(Thigh) <= tpb, 'Statement 3 (e), all higher exponents: %d above %d' % (len(Thigh), tpb), B, n)
        if len(Thigh):
            M = sign_matrix(Thigh)
            K = big[0]
            for c in classes_i:
                if c is not K:
                    need(np.all(M[:, c].sum(1) == 0), 'Statement 3 (e): a class other than K_0 without sum 0', B, n)
        # (f)
        need(len(Np) <= P + tpb + tppb + 2056 and len(Np) <= 11016, 'Statement 3 (f)', B, n)
        info.update(Tplus=len(Tplus), Thigh=len(Thigh), tpb=tpb)
    elif case == 'V':
        need(len(full) == 2 and all(s % 2 == 0 for G in full for s in G) and sum(outside) <= 4, 'Statement 4: two even full groups', B, n)
        need(all(len(c) in (2, 4, 6) for c in classes_i), 'Statement 4: sizes of the classes', B, n)
        need(all(not live[k] for k in range(1, i)), 'Statement 4: a live level below i', B, n)
        need(len(Tpp) == 0, 'Statement 4: T\'\' not empty', B, n)
        need(all(len(atlev[k]) == 0 for k in range(i + 1, a5 + 1)), 'Statement 4: a signing outside F_0 at a higher exponent', B, n)
        U = union(pure[i], A)
        need(len(U) == len(Np) and subset(Np, U), 'Statement 4: N\' is not Pure with A', B, n)
        need(len(Np) <= P + 2056 and len(Np) <= 3688, 'Statement 4: the number', B, n)
    elif case == 'C5':
        xb, lower = C5_KEYS[st[i]]
        lowlive = [k for k in range(1, i) if live[k]]
        need(len(lowlive) <= 1, 'Statement 4b (a): two live levels below i', B, n)
        need(all(tot_all[k] == 0 for k in range(i + 1, a5 + 1)), 'Statement 4b (a): a signing at a higher exponent of 5', B, n)
        need(len(Tpp) == 0, 'Statement 4b (a): T\'\' not empty', B, n)
        Xj = np.zeros(0, dtype=np.int64)
        if lowlive:
            j = lowlive[0]
            need(st[j] == ((lower,), (), 0), 'Statement 4b (a): level j is %s' % (st[j],), B, n)
            gj = list(gr[j].values())[0]
            need(sorted(sorted(c) for c in gj.values()) == sorted(sorted(e for c in g.values() for e in c) for g in gr[i].values()),
                 'Statement 4b (a): the classes of level j are not the groups of level i', B, n)
            Xj = mixed[j]
            need(len(pure[j]) == 0, 'pure signing at level j', B, n)
            if len(Xj):
                M = sign_matrix(Xj)
                cl = sorted(gj.values(), key=len)
                fives = [c for c in cl if len(c) == 5]
                twos = [c for c in cl if len(c) == 2]
                u = M[:, fives[0][0]]
                for c in fives:
                    need(np.all(M[:, c] == u[:, None]), 'Statement 4b (c): the classes of five have not one sign u', B, n)
                for c in twos:
                    need(np.all(M[:, c] == -u[:, None]), 'Statement 4b (c): the classes of two have not the sign -u', B, n)
                if lower == (10, 5, 5, 2, 2):
                    D = [c for c in cl if len(c) == 10][0]
                    need(np.all(M[:, D].sum(1) == -2 * u), 'Statement 4b (c): the class of ten has not the sum -2u', B, n)
            info['j'] = j
        info['Xj'] = len(Xj)
        need(len(Xj) <= xb, 'Statement 4b (c): |X_j| = %d above %d' % (len(Xj), xb), B, n)
        need(len(Xj) <= (280 if lower == (13, 5, 2, 2, 2) else 420), 'the referee\'s 280 (T15 Lemma B15 (B7), (B11), (B13)): |X_j| = %d' % len(Xj), B, n)
        U = union(pure[i], A, Xj)
        need(len(U) == len(Np) and subset(Np, U), 'Statement 4b (b): N\' outside Pure, A, X_j', B, n)
        need(len(Np) <= 2016 + xb + 2056, 'Statement 4b (d)', B, n)
        need(P == 2016, 'Statement 4b: Tool 1', B, n)
    elif case == 'C':
        # not a statement of the text as such: Statement 1 (b), the paragraph "When T'' is empty" (which does not use (beta)),
        # and the cover of Statement 2 (b) when no level below i is live (the referee's remark)
        need(all(tot_all[k] == 0 for k in range(i + 1, a5 + 1)), 'case C / Statement 1 (b): a signing at a higher exponent of 5', B, n)
        need(len(Tpp) == 0, 'case C: T\'\' not empty', B, n)
        need(lows == [i], 'case C: a pure signing at another level', B, n)
        lowlive = [k for k in range(1, i) if live[k]]
        U = union(pure[i], A)
        info['lowlive'] = len(lowlive)
        info['beyond'] = len(Np) - len(U)
        if not lowlive:
            need(len(U) == len(Np), 'case C without a live level below i: N\' is not Pure with A', B, n)
            need(len(Np) <= P + 2056 and len(Np) <= 3736, 'case C without a live level below i: above 3736', B, n)
        else:
            low = union(*[mixed[k] for k in lowlive])
            need(subset(Np, union(U, low)), 'case C: a signing outside Pure, A and the lower live levels', B, n)
            info['Xj'] = len(low)
    if case != 'heavy':
        need(len(Np) <= 17440, 'not heavy and above 17440', B, n)
    return info
