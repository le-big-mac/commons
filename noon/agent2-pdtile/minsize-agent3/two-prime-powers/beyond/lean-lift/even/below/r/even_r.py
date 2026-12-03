# Role R, Statement 4 (the Rules for an even number of elements) by exact counts: every signing, every divisor.
# usage: even_r.py FAMILY SEED NCASES MMIN MMAX     FAMILY in: three, nine, random, planted, plantedD, big
# Each rule is held (a) against its bound with the multiset's own numbers and (b) against its bound with the numbers
# of T24's "Given" (b(r), NP(r), NU(r), os(r)); the sets N, II, III are formed from the definitions.
import sys, random
import numpy as np
from rules4_r import *
import count_r as C
from count_r import bad_at, sum_array, divisors, v3, epart, crt

rec, chk = C.rec, C.chk
KINDS = {}

def f_own(T, o, T2, o2):          # (R3) with exact numbers: T - o is even
    return T * T2 - (T - o) * (T2 - o2) // 2

def run_even(n, elems, tag):
    m = len(elems); assert m % 2 == 0
    v3n = v3(n); j0 = None
    for j in range(1, v3n + 1):
        if len(set(b % 3 ** j for b in elems)) > 1: j0 = j; break
    if j0 is None: classes = [sorted(elems)]
    else:
        rs = sorted(set(b % 3 ** j0 for b in elems))
        classes = sorted([[b for b in elems if b % 3 ** j0 == r] for r in rs], key=len, reverse=True)
    elems = [b for c in classes for b in c]; sizes = tuple(len(c) for c in classes)
    tag = (n, tuple(elems), sizes, tag)
    divs = divisors(n); bad = {d: bad_at(elems, d) for d in divs}
    full = 1 << m; idx = np.arange(full, dtype=np.int64)
    tot = sum_array(m, set(range(m))); F0 = tot == 0
    N = np.zeros(full, dtype=bool); Bad = np.zeros(full, dtype=bool); II = np.zeros(full, dtype=bool); III = np.zeros(full, dtype=bool)
    for d in divs:
        Bad |= bad[d]; v = v3(d)
        if v == 0: N |= bad[d]
        elif j0 is None or v < j0: chk('(T<) bad at d iff bad at its part prime to 3', np.array_equal(bad[d], bad[epart(d)]), tag)
        elif v == j0: II |= bad[d]
        else: III |= bad[d]
    chk('F0 = bad at 1', np.array_equal(F0, bad[1]), tag)
    Np = N & ~F0
    chk("(R0): Bad outside F0 = N' + (II outside F0) + (III outside F0)", np.array_equal(Bad & ~F0, Np | (II & ~F0) | (III & ~F0)), tag)
    nrow = int((Bad & ~F0).sum())
    rec("N'(B) against NP(m) (the table number)", int(Np.sum()), NP[m], tag)
    E_t, II_t, III_t, kind = even_row(sizes)
    E_b, II_b, III_b, _ = even_row(sizes, with6pp=True, withD=True)
    KINDS[kind] = KINDS.get(kind, 0) + 1
    rec("the whole row: Bad outside F0 against NP(m) + E + II + III, by (R0) to (R6) with (R4')", nrow, NP[m] + E_t + II_t + III_t, tag)
    rec("the whole row: the same with (R6'') and rule D beside them", nrow, NP[m] + E_b + II_b + III_b, tag)
    if j0 is None:
        chk('(R1), no split: II and III empty', not II.any() and not III.any(), tag); return
    offs = [0]
    for s in sizes: offs.append(offs[-1] + s)
    part = [(idx >> offs[t]) & ((1 << sizes[t]) - 1) for t in range(len(sizes))]
    sig = [sum_array(m, set(range(offs[t], offs[t + 1]))) for t in range(len(sizes))]
    cl = []
    for c in classes:
        allb = np.zeros(1 << len(c), dtype=bool)
        for d in divs: allb |= bad_at(c, d)
        s = sum_array(len(c), set(range(len(c))))
        T = int(allb.sum()); z = int((allb & (s == 0)).sum()); o3 = int((allb & (np.abs(s) != 3)).sum())
        cl.append((T, z, T - z, o3))      # all bad, bad of sum 0, bad outside F0, bad with a sum other than +-3
    nIII0 = int((III & ~F0).sum()); nII = int(II.sum())
    if len(sizes) == 2:
        chk('(R1), two classes: II inside N(B)', not (II & ~N).any(), tag)
        a, c = sizes
        if c == 1:
            chk('(R1), (m-1,1): II and III empty', not II.any() and not III.any(), tag); return
        if a % 2 == 0:
            rec('(R2), two even classes: III outside F0, own numbers', nIII0, cl[0][0] * cl[1][0] - cl[0][1] * cl[1][1], tag)
            rec('(R2), two even classes: III outside F0, table numbers', nIII0, III_t, tag)
        else:
            rec('(R3), two odd classes: III outside F0, own numbers', nIII0, f_own(cl[0][0], cl[0][3], cl[1][0], cl[1][3]), tag)
            rec('(R3), two odd classes: III outside F0, table numbers (PP)', nIII0, III_t, tag)
        return
    x, y, z = sizes
    Eq = (sig[0] == sig[1]) & (sig[1] == sig[2])
    chk('three classes: bad at 3^j0 iff the three class sums are equal', np.array_equal(bad[3 ** j0], Eq), tag)
    pr = {}
    for (s, t) in ((0, 1), (0, 2), (1, 2)):
        ce = classes[s] + classes[t]; k = len(ce); Npair = np.zeros(1 << k, dtype=bool)
        for d in divs:
            if d % 3: Npair |= bad_at(ce, d)
        sp = sum_array(k, set(range(k))); Npp = Npair & (sp != 0)
        tau = part[s] | ((~part[t] & ((1 << sizes[t]) - 1)) << sizes[s])
        chk('(P4): for every signing of II the pair signing lies in N of the two classes', bool(Npair[tau[II]].all()), tag)
        chk("(P4): in N' when the two sums differ", bool(Npp[tau[II & (sig[s] != sig[t])]].all()), tag)
        pr[(s, t)] = (int(Npair.sum()), int(Npp.sum()))
    r = [x + y, x + z, y + z]
    nu_o = [pr[(0, 1)][0], pr[(0, 2)][0], pr[(1, 2)][0]]; p_o = [pr[(0, 1)][1], pr[(0, 2)][1], pr[(1, 2)][1]]
    nu_t = [NUt(q) for q in r]; p_t = [NPt(q) for q in r]
    eXY = sig[0] == sig[1]; eXZ = sig[0] == sig[2]; eYZ = sig[1] == sig[2]
    D = II & ~eXY & ~eXZ & ~eYZ; nD = int(D.sum())
    if z == 1:
        chk('(R5): III empty', not III.any(), tag)
        rec('(R5): II, own numbers', nII, r5_bound(nu_o[1], nu_o[2]), tag)
        rec('(R5): II, table numbers', nII, II_t, tag)
        return
    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
        E = Eq & ~F0
        chk('(R4): E inside II', not (E & ~II).any(), tag)
        chk('(R4): the number of E is the sum over s other than 0 of the products of binomials', int(E.sum()) == e_sum(sizes), tag)
        Sp = II & ~Eq & ~F0
        chk("(R4): II outside F0 lies in E + S'", not ((II & ~F0) & ~(E | Sp)).any(), tag)
        SX = II & eYZ & ~eXY; SY = II & eXZ & ~eXY; SZ = II & eXY & ~eXZ
        for form, p in (('own', p_o), ('table', p_t)):
            tX, tY, tZ, uX, uY, uZ, dl = sp_parts(p[0], p[1], p[2], x, y, z)
            for nm, S, u, t in (('X', SX, uX, tX), ('Y', SY, uY, tY), ('Z', SZ, uZ, tZ)):
                rec(f'(R4): S_C against u_C ({form} numbers), per class', int(S.sum()), u, tag)
                rec(f"(R4), (R4'): S_C + D against t_C ({form} numbers), per class", int((S | D).sum()), t, tag)
            rec(f'rule D: D against delta ({form} numbers), three even classes', nD, dl, tag)
            rec(f"(R4), (R4'): S' against its bound without rule D ({form} numbers)", int(Sp.sum()), sp_bound(p[0], p[1], p[2], x, y, z, False), tag)
            rec(f"(R4), (R4') with rule D (D3): S' ({form} numbers)", int(Sp.sum()), sp_bound(p[0], p[1], p[2], x, y, z, True), tag)
        rec('(R2), three even classes: III outside F0, own numbers', nIII0, cl[0][0] * cl[1][0] * cl[2][0] - cl[0][1] * cl[1][1] * cl[2][1], tag)
        rec('(R2), three even classes: III outside F0, table numbers', nIII0, III_t, tag)
        return
    o = [t for t in range(3) if sizes[t] % 2 == 0][0]; p_, q_ = [t for t in range(3) if t != o]
    def pi(s, t): return {(0, 1): 0, (0, 2): 1, (1, 2): 2}[(min(s, t), max(s, t))]
    chk('(R6) (a): no signing of II is bad at 3^j0', not (II & bad[3 ** j0]).any(), tag)
    eq = sig[p_] == sig[q_]; IIe = int((II & eq).sum()); IIn = int((II & ~eq).sum())
    xs, ys, zs = sizes[o], sizes[p_], sizes[q_]
    for form, nu, p in (('own', nu_o, p_o), ('table', nu_t, p_t)):
        nuXY, nuXZ, pYZ = nu[pi(o, p_)], nu[pi(o, q_)], p[pi(p_, q_)]
        v12, v3_ = r6_bound(nuXY, nuXZ, pYZ, xs, ys, zs)
        rec(f"(R6'') (b): II with equal sums of Y, Z ({form} numbers)", IIe, min(nuXY * M(zs), nuXZ * M(ys)), tag)
        rec(f"(R6'') (c): II with unequal sums of Y, Z ({form} numbers)", IIn, pYZ * 2 ** xs, tag)
        rec(f'(R6): II ({form} numbers)', nII, v12, tag)
        rec(f"(R6''): II ({form} numbers)", nII, v3_, tag)
    TX, zX, oX, _ = cl[o]; TY, _, _, osY = cl[p_]; TZ, _, _, osZ = cl[q_]
    rec('(R6): III outside F0, own numbers', nIII0, zX * f_own(TY, osY, TZ, osZ) + oX * TY * TZ, tag)
    rec('(R6): III outside F0, table numbers', nIII0, III_t, tag)

def nine(rng, mrange):
    # multisets that live on few residues modulo 9 (rich in signings of III), lifted to Z_27, Z_45, Z_63, Z_135
    while True:
        m = rng.randint(*mrange)
        if m % 2: continue
        n = rng.choice([9, 9, 27, 45, 45, 63, 135])
        sup9 = rng.sample(range(9), rng.randint(3, 7))
        if len(set(t % 3 for t in sup9)) < 2: continue
        el = []
        for _ in range(m):
            r9 = rng.choice(sup9)
            if n == 9: el.append(r9)
            elif n == 27: el.append(r9 + 9 * (rng.randrange(3) if rng.random() < 0.3 else 0))
            elif n == 135: el.append(crt([r9 + 9 * (rng.randrange(3) if rng.random() < 0.2 else 0), rng.choice([0, 0, 0, 1])], [27, 5], 135))
            else: el.append(crt([r9, rng.choice([0, 0, 0, 1])], [9, n // 9], n))
        return n, el

def three(rng, mrange):
    while True:
        n = rng.choice([9, 9, 9, 27, 45, 63]); ncl = rng.choice([2, 3, 3]); cls3 = rng.sample(range(3), ncl); el = []
        for t in cls3:
            par = rng.randrange(2)
            for i in range(3):
                cnt = par + 2 * rng.choice([0, 0, 1, 1, 2] if par == 0 else [0, 0, 0, 1])
                for _ in range(cnt):
                    r9 = t + 3 * i
                    if n == 9: el.append(r9)
                    elif n == 27: el.append(r9 + 9 * (rng.randrange(3) if rng.random() < 0.1 else 0))
                    else: el.append(crt([r9, 1 if rng.random() < 0.1 else 0], [9, n // 9], n))
        if len(el) % 2 or not (mrange[0] <= len(el) <= mrange[1]): continue
        if len(set(b % 3 for b in el)) < 2: continue
        return n, el

if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); ncases = int(sys.argv[3]); lo = int(sys.argv[4]); hi = int(sys.argv[5])
    rng = random.Random(seed); done = 0
    if fam == 'big':
        for name, n, el in C.BIG:
            if len(el) % 2 == 0: run_even(n, el, name); done += 1
    else:
        gen = {'nine': nine, 'three': three, 'random': C.randomcase, 'planted': C.planted, 'plantedD': C.plantedD}[fam]
        while done < ncases:
            n, el = gen(rng, (lo, hi))
            if len(el) % 2: continue
            run_even(n, el, f'{fam} {seed} {done}'); done += 1
    print(f'family {fam}, seed {seed}, sizes {lo} to {hi}: {done} multisets of an even number of elements; every signing, every divisor')
    print('rows by rule: ', sorted(KINDS.items()))
    print(f'{"check":112s} cases  with a signing  largest count/bound   violations')
    for name in sorted(C.ACC):
        a = C.ACC[name]; c, bd, tg = a[2]
        print(f'{name:112s} {a[0]:6d} {a[1]:6d}   {c:9d} / {bd:<10d} {a[3]:4d}')
    print('VIOLATIONS:', len(C.VIOL))
    for v in C.VIOL[:40]: print('  ', v)
