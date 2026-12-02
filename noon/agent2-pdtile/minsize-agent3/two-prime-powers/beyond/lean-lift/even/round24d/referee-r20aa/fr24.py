# Referee r20aa: the clauses of statements 1, 2, 3, 5 of R20a against exact counts on multisets of twenty-four
# elements with first split (20,2,2).  All signings (2^24), every divisor, exact integer arithmetic (cnt24.py).
# usage: python -B fr24.py FILE   (lines: label | n | 24 elements)   -> one line per multiset, then RESULT
import sys, time
import numpy as np
from math import comb, gcd
from cnt24 import *

FAILS = []


def chk(cond, what, label):
    if not cond:
        FAILS.append((label, what))
        print('   FAIL:', label, '::', what, flush=True)
    return cond


def analyse(label, n, B):
    t0 = time.time()
    out = {'label': label, 'n': n}
    j0, cls = three_split(B, n)
    sizes = [len(c) for c in cls]
    if sizes != [20, 2, 2]:
        print('SKIP (first split %s): %s' % (sizes, label))
        return None
    C, P, Pp = cls
    Bo = C + P + Pp
    m = 24
    DIV = divisors(n)
    bad = {d: badset(Bo, d) for d in DIV}
    # a direct re-check of a sample of each bad set (exact evaluation), and of a sample of signings outside it
    rng = np.random.default_rng(12345)
    for d in DIV:
        b = bad[d]
        if len(b):
            samp = b[rng.integers(0, len(b), size=min(len(b), 2000))]
            chk(bool(check_direct(Bo, d, samp).all()), 'direct recheck inside bad set at %d' % d, label)
        samp = rng.integers(0, 1 << 24, size=4000)
        chk(bool((check_direct(Bo, d, samp) == member(b, samp)).all()), 'direct recheck random at %d' % d, label)
    F0 = bad[1]
    chk(len(F0) == comb(24, 12), '|F0|', label)
    E = [e for e in DIV if e % 3 != 0]
    E1 = [e for e in E if e > 1]
    allbad = uniq(np.concatenate([bad[d] for d in DIV]))
    badout = allbad[~member(F0, allbad)]
    out['total_out'] = len(badout)
    npb = uniq(np.concatenate([bad[e] for e in E1])) if E1 else np.zeros(0, dtype=np.int64)
    Np = npb[~member(F0, npb)]
    II = uniq(np.concatenate([bad[3 ** j0 * e] for e in E]))
    hi = [d for d in DIV if vp(d, 3) > j0]
    III = uniq(np.concatenate([bad[d] for d in hi])) if hi else np.zeros(0, dtype=np.int64)
    IIo = II[~member(F0, II)]
    sC = sigma(IIo, m, 0, 20)
    sP = sigma(IIo, m, 20, 22)
    sPp = sigma(IIo, m, 22, 24)
    isT = (sC == sP) & (sP == sPp)
    T = IIo[isT]
    Sp = IIo[~isT]
    S = Sp[~member(Np, Sp)]
    IIIo = III[~member(F0, III)]
    W = IIIo[~member(Np, IIIo)]
    out.update(T=len(T), Sp=len(Sp), S=len(S), W=len(W), Np=len(Np), j0=j0)
    # ---- Proposition 1
    cover = uniq(np.concatenate([T, S, W, Np]))
    chk(bool(member(cover, badout).all()), 'P1 cover', label)
    chk(len(T) == 335920, 'P1 |T| = 335920 (is %d)' % len(T), label)
    # every signing with three equal sums 2 or -2 lies in T  (count is the check: 2*C(20,11))
    chk(2 * comb(20, 11) == 335920, 'C(20,11)', label)
    sC = sigma(Sp, m, 0, 20)
    tau = sigma(Sp, m, 20, 22)
    taup = sigma(Sp, m, 22, 24)
    chk(bool((tau == taup).all()), 'P1 sigma(P)=sigma(P\') on S\'', label)
    chk(bool((tau != sC).all()), 'P1 tau != sigma(C) on S\'', label)
    # D_0 on S'
    D0 = np.zeros((len(Sp), len(E)), dtype=bool)
    for k, e in enumerate(E):
        D0[:, k] = member(bad[3 ** j0 * e], Sp)
    chk(bool(D0.any(axis=1).all()), 'D_0 not empty on S\'', label)
    chk(not D0[:, 0].any(), '1 not in D_0 on S\'', label)
    A = C + P
    Ap = C + Pp
    dA = nprime_data(A, n)
    dAp = nprime_data(Ap, n)
    eta = (Sp >> 2) ^ 3
    etap = (((Sp >> 4) << 2) | (Sp & 3)) ^ 3
    chk(bool(member(dA['Np'], eta).all()), 'P1 eta in N\'(A) on S\'', label)
    chk(bool(member(dAp['Np'], etap).all()), 'P1 eta\' in N\'(A\') on S\'', label)
    for k, e in enumerate(E):
        rows = D0[:, k]
        if rows.any():
            chk(bool(member(dA['bad'][e], eta[rows]).all()), 'P1 eta bad at every e of D_0 (e=%d)' % e, label)
            chk(bool(member(dAp['bad'][e], etap[rows]).all()), 'P1 eta\' bad at every e of D_0 (e=%d)' % e, label)
    # ---- restrict to S
    inS = ~member(Np, Sp)
    Sidx = np.nonzero(inS)[0]
    D0S = D0[inS]
    tauS = tau[inS]
    out['tau0_in_S'] = int((tauS == 0).sum())
    twos = {}
    for name, dd, et, pair in (('A', dA, eta[inS], P), ('Ap', dAp, etap[inS], Pp)):
        # Lemma I24 (a), (a+), (b)
        vals, inv, cnt = np.unique(et, return_inverse=True, return_counts=True)
        inv = np.asarray(inv).reshape(-1)
        chk(len(cnt) == 0 or int(cnt.max()) <= 2, 'I24(a) at most two-to-one (%s)' % name, label)
        chk(len(cnt) == 0 or int(cnt.max()) <= 2, 'H: no three signings with one eta (%s)' % name, label)
        twice = np.nonzero(cnt >= 2)[0]
        twos[name] = len(twice)
        pos = np.searchsorted(dd['Np'], vals)
        excv = dd['exc'][pos] if len(vals) else np.zeros(0, dtype=bool)
        npidx = {int(v): int(p) for v, p in zip(vals[twice], pos[twice])}
        for t in twice:
            rows = np.nonzero(inv == t)[0]
            chk(bool((tauS[rows] == 0).all()), 'I24(a) tau = 0 for a value taken twice (%s)' % name, label)
            chk(bool(excv[t]), 'I24(a) value taken twice lies in Exc (%s)' % name, label)
            # opposite signs on the pair in eta: the last two bits of the index differ
            v = int(vals[t])
            chk(((v >> 1) & 1) != (v & 1), 'H: value taken twice has opposite signs on the pair (%s)' % name, label)
            if len(rows) == 2:
                r1, r2 = rows
                e1s = [E[k] for k in np.nonzero(D0S[r1])[0]]
                e2s = [E[k] for k in np.nonzero(D0S[r2])[0]]
                for e1 in e1s:
                    for e2 in e2s:
                        chk(bool(member(dd['bad'][e1], [v])[0]) and bool(member(dd['bad'][e2], [v])[0]),
                            'I24(a+) eta bad at e1 and e2 (%s)' % name, label)
                        g = gcd(e1, e2)
                        for gg in divisors(g):
                            chk(not bool(member(dd['bad'][gg], [v])[0]),
                                'I24(a+) eta bad at a common divisor %d of %d, %d (%s)' % (gg, e1, e2, name), label)
        # (b)
        # Exc^P: signings of Exc with opposite signs on the pair
        excidx = dd['Np'][dd['exc']]
        excP = int((((excidx >> 1) & 1) != (excidx & 1)).sum())
        out['Np' + name] = len(dd['Np'])
        out['exc' + name] = int(dd['exc'].sum())
        out['excP' + name] = excP
        out['AA' + name] = int(dd['inA'].sum())
        chk(len(S) <= len(dd['Np']) + excP, 'I24(b) |S| <= |N\'| + |Exc^P| (%s)' % name, label)
        chk(len(S) == len(vals) + len(twice), '|S| = values + values taken twice (%s)' % name, label)
        chk(out['AA' + name] <= 514, 'N22 A22: |A(A)| <= 514 (%s)' % name, label)
        chk(len(dd['Np']) + out['exc' + name] <= 8206, 'U22 St.4: |N\'|+|Exc| <= 8206 (%s)' % name, label)
    out['twoA'], out['twoAp'] = twos['A'], twos['Ap']
    chk(len(S) <= 8206, 'I24(c) |S| <= 8206', label)
    # ---- Lemma Q (on S), and how often its conclusion fails on S' \ S (it is not claimed there)
    p1, p2 = P
    Sx = Sp[inS]
    b3 = (Sx >> 3) & 1
    b2 = (Sx >> 2) & 1
    b1 = (Sx >> 1) & 1
    b0 = Sx & 1
    qfailsSp = 0
    for k, e in enumerate(E):
        same = sorted([p1 % e, p2 % e]) == sorted([Pp[0] % e, Pp[1] % e])
        rows = D0S[:, k]
        if not same:
            chk(not rows.any(), 'Q: a signing of S at 3^j0*%d, the pairs with different residues' % e, label)
            qfailsSp += int(D0[~inS, k].sum())
        if rows.any():
            t0rows = rows & (tauS == 0)
            if t0rows.any():
                chk((p1 - p2) % e != 0, 'Q: tau = 0 and p1 = p2 modulo %d' % e, label)
                # element of P' with the sign of p1: q = Pp[0] if b1 == b3 else Pp[1]
                sameq0 = (b1 == b3) & t0rows
                sameq1 = (b0 == b3) & t0rows
                if sameq0.any():
                    chk((p1 - Pp[0]) % e == 0 and (p2 - Pp[1]) % e == 0, 'Q: equal signs on congruent elements (e=%d)' % e, label)
                if sameq1.any():
                    chk((p1 - Pp[1]) % e == 0 and (p2 - Pp[0]) % e == 0, 'Q: equal signs on congruent elements (e=%d)' % e, label)
    out['Qfails_on_Sp_minus_S'] = qfailsSp
    # ---- Lemma SP
    v5 = vp(n, 5)
    out['sp'] = []
    for i in range(1, v5 + 2):
        q = 5 ** (i - 1)
        if len(classes_mod(Bo, q)) != 1:
            break
        ks = [k for k, e in enumerate(E) if i <= v5 and e % 5 ** i == 0]
        inS5 = D0S[:, ks].any(axis=1) if ks else np.zeros(len(Sx), dtype=bool)
        rest = ~inS5
        rec = {'i': i, 'S5': int(inS5.sum()), 'rest': int(rest.sum())}
        for name, dd, et in (('A', dA, eta[inS]), ('Ap', dAp, etap[inS])):
            v = et[rest]
            chk(len(np.unique(v)) == len(v), 'SP(0) eta one-to-one on S \\ S_5 (i=%d, %s)' % (i, name), label)
            AAidx = dd['Np'][dd['inA']]
            chk(bool(member(AAidx, v).all()), 'SP(0) eta(S \\ S_5) in A(A) (i=%d, %s)' % (i, name), label)
            chk(len(v) <= int(dd['inA'].sum()), 'SP(0) |S \\ S_5| <= |A(A)| (i=%d, %s)' % (i, name), label)
        chk(int(rest.sum()) <= 514, 'SP(0) |S \\ S_5| <= 514 (i=%d)' % i, label)
        if i <= v5:
            Q = 5 ** i
            same5 = sorted([p1 % Q, p2 % Q]) == sorted([Pp[0] % Q, Pp[1] % Q])
            rec['same5'] = same5
            if not same5:
                chk(int(inS5.sum()) == 0, 'SP(i) S_5 empty (i=%d)' % i, label)
                chk(len(S) <= min(out['AAA'], out['AAAp']), 'SP(i) |S| <= min |A(.)| (i=%d)' % i, label)
            cl = classes_mod(Bo, Q)
            lst = sorted([len(c) for c in cl.values()], reverse=True)
            rec['list5'] = lst
            if lst == [6, 6, 4, 4, 4]:
                cP = [p % Q for p in P]
                cQ = [p % Q for p in Pp]
                splitP = cP[0] != cP[1]
                splitQ = cQ[0] != cQ[1]
                if splitP or splitQ:
                    case = 'delta=' if sorted(cP) == sorted(cQ) else 'delta!='
                else:
                    a, b = cP[0], cQ[0]
                    la, lb = len(cl[a]), len(cl[b])
                    if a == b:
                        case = 'alpha' if la == 4 else 'beta'
                    else:
                        case = "beta'" if la != lb else 'gamma'
                rec['case'] = case
                if case == 'alpha':
                    chk(len(S) <= 7714, 'SP(ii)(alpha) |S| <= 7714', label)
                    chk(twos['A'] == 0 and twos['Ap'] == 0, 'SP(ii)(alpha) eta one-to-one', label)
                    chk(len(S) <= len(dA['Np']) + out['excA'], 'SP alpha', label)
                    chk(len(dA['Np']) + out['excA'] == 7200 + out['AAA'], 'U22 4(1): |N\'|+|Exc| = 7200+|A(A)| (A)', label)
                    chk(len(dAp['Np']) + out['excAp'] == 7200 + out['AAAp'], 'U22 4(1): the same (A\')', label)
                if case == 'beta':
                    chk(int(inS5.sum()) <= 3852, 'SP(ii)(beta) |S_5| <= 3852', label)
                    chk(bool((np.abs(tauS[inS5]) == 2).all()), 'SP(ii)(beta) tau = +-2 on S_5', label)
                    chk(len(S) <= 4366, 'SP(ii)(beta) |S| <= 4366', label)
                    # the shape: one w != 0 on each of the four other classes, w + tau on c_1 n C
                    c1 = cP[0]
                    okshape = True
                    pos = {}
                    for kk, b in enumerate(Bo):
                        pos.setdefault(b % Q, []).append(kk)
                    S5idx = Sx[inS5]
                    sums = {}
                    for r, kk in pos.items():
                        sg = np.zeros(len(S5idx), dtype=np.int64)
                        for k2 in kk:
                            if k2 < 20:
                                sg += 1 - 2 * ((S5idx >> (23 - k2)) & 1)
                        sums[r] = sg
                    others = [r for r in pos if r != c1]
                    w = sums[others[0]]
                    for r in others[1:]:
                        okshape &= bool((sums[r] == w).all())
                    okshape &= bool((w != 0).all())
                    okshape &= bool((sums[c1] == w + tauS[inS5]).all())
                    chk(okshape, 'SP(ii)(beta) the shape of S_5', label)
                if case in ("beta'", 'gamma', 'delta!='):
                    chk(int(inS5.sum()) == 0, 'SP(ii) S_5 empty in case %s' % case, label)
                    chk(len(S) <= 514, 'SP(ii) |S| <= 514 in case %s' % case, label)
                if case.startswith('delta'):
                    chk(len(S) <= 2248, 'SP(ii)(delta) |S| <= 2248', label)
                    for name, dd, AA, split in (('A', dA, A, splitQ), ('Ap', dAp, Ap, splitP)):
                        if split:
                            la = sorted([len(c) for c in classes_mod(AA, Q).values()], reverse=True)
                            rec['listV22_' + name] = la
                            outA = int((~dd['inA']).sum())
                            lim = {(5, 5, 4, 4, 4): 610, (6, 5, 4, 4, 3): 60, (6, 6, 4, 3, 3): 72}[tuple(la)]
                            rec['NpOutA_' + name] = outA
                            chk(outA <= lim, 'V22 |N\' \\ A(A)| <= %d (%s)' % (lim, name), label)
                            chk(len(dd['Np']) <= 1124, 'V22 |N\'(A)| <= 1124 (%s)' % name, label)
                            chk(len(S) <= 2 * len(dd['Np']), 'SP delta |S| <= 2|N\'(A)| (%s)' % name, label)
        out['sp'].append(rec)
    # disjointness of the four pieces (not claimed in general; reported)
    tot4 = len(T) + len(S) + len(W) + len(Np)
    out['pieces_sum'] = tot4
    out['time'] = round(time.time() - t0, 1)
    return out


def main():
    fn = sys.argv[1]
    nrun = 0
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, n, els = [x.strip() for x in line.split('|')]
        n = int(n)
        B = [int(x) % n for x in els.split()]
        assert len(B) == 24, (label, len(B))
        r = analyse(label, n, B)
        if r is not None:
            nrun += 1
            print(r, flush=True)
    print('RESULT: %d multisets analysed, %d failures' % (nrun, len(FAILS)))
    for f in FAILS:
        print('  FAILURE', f)


main()
