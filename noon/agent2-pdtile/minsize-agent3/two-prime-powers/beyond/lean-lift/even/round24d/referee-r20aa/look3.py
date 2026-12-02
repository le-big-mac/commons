# Referee r20aa, second look: counts against the clauses that referee r20ab offered and the author wrote out.
# All signings, every divisor, exact (cnt24.py).  usage: python -B look2.py FILE
import sys, time
import numpy as np
from math import comb
from cnt24 import *

FAILS = []

def chk(c, what, label):
    if not c:
        FAILS.append((label, what)); print('   FAIL:', label, '::', what, flush=True)
    return c

def first_live(M, n, p):
    """the first live level of p for the multiset M on Z_n (None if none), with the sorted sizes of the classes there
    when M is one group at that level"""
    l = 1
    while n % p ** l == 0:
        groups = {}
        for b in M:
            groups.setdefault(b % p ** (l - 1), set()).add(b % p ** l)
        if any(len(s) == p for s in groups.values()):
            sizes = sorted([len(c) for c in classes_mod(M, p ** l).values()], reverse=True) if len(groups) == 1 else None
            return l, sizes
        l += 1
    return None, None

def level5(B, n):
    i = 1
    while n % 5 ** i == 0:
        cl = classes_mod(B, 5 ** i)
        if len(cl) > 1:
            return i, sorted([len(c) for c in cl.values()], reverse=True)
        i += 1
    return None, None

SIX = [(6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]

def s14(label, name, A, n, d, out):
    """Lemma S14, first part: A one full group at a level of 5 with one of the six lists; every signing of N'(A)
    of sum +-14 is bad only at multiples of 7^(l_A)."""
    i, lst = level5(A, n)
    if i is None or tuple(lst) not in SIX:
        return None
    Np = d['Np']
    sg = 22 - 2 * popcount(Np)
    rows = np.abs(sg) == 14
    k = int(rows.sum())
    out['s14_' + name] = (tuple(lst), k)
    if k == 0:
        return None
    lA, sizes7 = first_live(A, n, 7)
    chk(lA is not None, 'S14: a signing of sum +-14 and no live level of 7 (%s)' % name, label)
    if lA is None:
        return None
    for kk, e in enumerate(d['E1']):
        if e % 7 ** lA != 0:
            chk(not d['D'][rows, kk].any(), 'S14: a signing of sum +-14 bad at %d, not a multiple of 7^%d (%s)' % (e, lA, name), label)
    return lA, sizes7

def analyse(label, n, B):
    t0 = time.time()
    out = {'label': label, 'n': n}
    j0, cls = three_split(B, n)
    if [len(c) for c in cls] != [20, 2, 2]:
        print('SKIP', label); return None
    C, P, Pp = cls
    Bo = C + P + Pp
    m = 24
    DIV = divisors(n)
    bad = {d: badset(Bo, d) for d in DIV}
    F0 = bad[1]
    E = [e for e in DIV if e % 3 != 0]; E1 = [e for e in E if e > 1]
    allbad = uniq(np.concatenate([bad[d] for d in DIV]))
    badout = allbad[~member(F0, allbad)]
    npb = uniq(np.concatenate([bad[e] for e in E1])) if E1 else np.zeros(0, dtype=np.int64)
    Np = npb[~member(F0, npb)]
    II = uniq(np.concatenate([bad[3 ** j0 * e] for e in E]))
    hi = [d for d in DIV if vp(d, 3) > j0]
    III = uniq(np.concatenate([bad[d] for d in hi])) if hi else np.zeros(0, dtype=np.int64)
    IIo = II[~member(F0, II)]
    sC = sigma(IIo, m, 0, 20); sP = sigma(IIo, m, 20, 22); sPp = sigma(IIo, m, 22, 24)
    isT = (sC == sP) & (sP == sPp)
    T = IIo[isT]; Sp = IIo[~isT]; S = Sp[~member(Np, Sp)]
    IIIo = III[~member(F0, III)]
    W = IIIo[~member(Np, IIIo)]
    X = uniq(W >> 4)
    out.update(total_out=len(badout), T=len(T), S=len(S), W=len(W), Np=len(Np), XW=len(X), j0=j0,
               disjoint=(len(T) + len(S) + len(W) + len(Np) == len(badout)))
    # Z(C) from its definition
    badC = {d: badset(C, d) for d in DIV}
    j1, clsC = three_split(C, n)
    out['splitC'] = [len(c) for c in clsC]; out['j1'] = j1
    parts = []
    for d in DIV:
        j = vp(d, 3)
        if j == 0:
            continue
        e = d // 3 ** j
        b = badC[d]
        keep = np.ones(len(b), dtype=bool)
        for g in divisors(e):
            keep &= ~member(badC[g], b)
        parts.append(b[keep])
    Z = uniq(np.concatenate(parts)) if parts else np.zeros(0, dtype=np.int64)
    out['Z'] = len(Z)
    chk(bool(member(Z, X).all()), 'W+: X inside Z(C)', label)
    chk(len(W) <= 4 * len(X), 'W+: |W| <= 4 X_W', label)
    # the pairs
    out['P_equal'] = (P[0] == P[1]); out['Pp_equal'] = (Pp[0] == Pp[1])
    out['pairs_cong_25'] = ((P[0] - P[1]) % 25 == 0 and (Pp[0] - Pp[1]) % 25 == 0) if n % 25 == 0 else None
    out['pairs_cong_11'] = ((P[0] - P[1]) % 11 == 0 and (Pp[0] - Pp[1]) % 11 == 0) if n % 11 == 0 else None
    # A, A'
    A = C + P; Ap = C + Pp
    dA = nprime_data(A, n); dAp = nprime_data(Ap, n)
    out['NpA'] = len(dA['Np']); out['NpAp'] = len(dAp['Np'])
    out['excA'] = int(dA['exc'].sum()); out['excAp'] = int(dAp['exc'].sum())
    out['AAA'] = int(dA['inA'].sum()); out['AAAp'] = int(dAp['inA'].sum())
    eta = (S >> 2) ^ 3
    etap = (((S >> 4) << 2) | (S & 3)) ^ 3
    tau = sigma(S, m, 20, 22)
    out['tau0'] = int((tau == 0).sum())
    rA = s14(label, 'A', A, n, dA, out)
    rAp = s14(label, 'Ap', Ap, n, dAp, out)
    # Lemma S14 in the row: pairs of different residues modulo 7^(l_A): no value of eta on S has the sum +-14
    for name, r, et in (("A", rA, eta), ("Ap", rAp, etap)):
        if r is not None:
            q7 = 7 ** r[0]
            if sorted(x % q7 for x in P) != sorted(x % q7 for x in Pp):
                sg14 = 22 - 2 * popcount(uniq(et))
                out["s14row_" + name] = int((np.abs(sg14) == 14).sum())
                chk(not (np.abs(sg14) == 14).any(), "S14 in the row: a value of eta of sum +-14 (%s)" % name, label)
    # the list of B at 5 and the case
    i5, lst5 = level5(Bo, n)
    out['list5'] = lst5
    case = None
    if lst5 == [6, 6, 4, 4, 4]:
        Q = 5 ** i5
        cl = classes_mod(Bo, Q)
        cP = [p % Q for p in P]; cQ = [p % Q for p in Pp]
        if cP[0] != cP[1] or cQ[0] != cQ[1]:
            case = 'delta=' if sorted(cP) == sorted(cQ) else 'delta!='
        elif cP[0] == cQ[0]:
            case = 'alpha' if len(cl[cP[0]]) == 4 else 'beta'
        else:
            case = "beta'" if len(cl[cP[0]]) != len(cl[cQ[0]]) else 'gamma'
        out['case'] = case
        tot = len(badout)
        chk(tot <= 501954, 'R24: at most 501954', label)
        # Remark R24'' (5'): by the modulus
        if n % 11 != 0: chk(tot <= 501944, "(5'): 11 does not divide n and more than 501944", label)
        if n % 243 != 0: chk(tot <= 501826, "(5'): 3^5 does not divide n and more than 501826", label)
        if n % 25 != 0: chk(tot <= 501674, "(5'): 25 does not divide n and more than 501674", label)
        if n % 7 != 0: chk(tot <= 499906, "(5'): 7 does not divide n and more than 499906", label)
        if n % 467775 != 0: chk(tot <= 501944, "(5'): not a multiple of 467775 and more than 501944", label)
        if tot == 501954:
            chk(out['pairs_cong_25'] is True, "(7): 501954 and a pair not congruent modulo 25", label)
    # the list of B at 7, Lemma X7 (b+)
    lB, sizes7 = first_live(Bo, n, 7)
    out['l7'] = lB; out['sizes7'] = sizes7
    if case == 'alpha' and lB is not None:
        Q7 = 7 ** lB
        # the signings of A with seven equal sums +-2 on its classes modulo 7^lB, and those of them that are values of eta on S
        for name, AA, dd, et, pair in (('A', A, dA, eta, P), ('Ap', Ap, dAp, etap, Pp)):
            cl7 = classes_mod(AA, Q7)
            if sorted([len(c) for c in cl7.values()], reverse=True) == [4, 4, 4, 4, 2, 2, 2] and len(classes_mod(AA, 7 ** (lB - 1))) == 1:
                pos = {}
                for k, b in enumerate(AA):
                    pos.setdefault(b % Q7, []).append(k)
                def seven(idx):
                    ok2 = np.ones(len(idx), dtype=bool); okm = np.ones(len(idx), dtype=bool)
                    for r, kk in pos.items():
                        sg = np.zeros(len(idx), dtype=np.int64)
                        for k in kk:
                            sg += 1 - 2 * ((idx >> (21 - k)) & 1)
                        ok2 &= (sg == 2); okm &= (sg == -2)
                    return ok2 | okm
                Npx = dd['Np']
                s7 = seven(Npx)
                opp = ((Npx >> 1) & 1) != (Npx & 1)
                vals = uniq(et)
                v7 = seven(vals); vopp = ((vals >> 1) & 1) != (vals & 1)
                out['seven_' + name] = (int(s7.sum()), int((s7 & opp).sum()), int(v7.sum()), int((v7 & vopp).sum()))
        if sizes7 == [6, 4, 4, 4, 2, 2, 2] and len(X) > 31848:
            c6 = [r for r, c in classes_mod(Bo, Q7).items() if len(c) == 6][0]
            both = all(p % Q7 == c6 for p in P + Pp)
            out['bplus_hyp'] = (both, out['P_equal'], out['Pp_equal'])
            chk(len(badout) <= 501834, 'X7 (b): more than 501834', label)
            if both and out['P_equal']:
                chk(len(S) <= 7458, 'X7 (b+): |S| above 7458', label)
                chk(len(badout) <= 501578, 'X7 (b+): more than 501578', label)
        if len(X) > 31848:
            chk(len(badout) <= 501922, 'X7: X_W > 31848 and more than 501922', label)
            j1x = out['j1']
            chk(out['splitC'] == [8, 6, 6], 'P7 (c): X_W > 31848 and C not (8,6,6)', label)
    out['time'] = round(time.time() - t0, 1)
    return out

def main():
    nrun = 0
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, n, els = [x.strip() for x in line.split('|')]
        n = int(n); B = [int(x) % n for x in els.split()]
        assert len(B) == 24, (label, len(B))
        r = analyse(label, n, B)
        if r is not None:
            nrun += 1; print(r, flush=True)
    print('RESULT: %d multisets analysed, %d failures' % (nrun, len(FAILS)))
    for f in FAILS:
        print('  FAILURE', f)

main()
