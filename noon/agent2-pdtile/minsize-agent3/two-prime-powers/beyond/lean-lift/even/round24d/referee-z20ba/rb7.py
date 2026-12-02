# rb7.py -- referee z20ba, second look: Statements 5, 7 (b'), 7 (b'') and the rows of Statement 10 of Z20b (revised text)
# against exact counts with my own counter (zcore.py).  Classes C of twenty elements under (H10) with three classes of even
# sizes at the split level; i = 1 or (lifted) i = 2.
# For every c in Y(C) and every pair (s,t) with unequal sums: is eta_st(c) of the kind E (bad at some e > 1 prime to 15,
# decided on eta_st itself at every divisor of the modulus prime to 15)?
# ASSERTED:
#  S5   a pair with unequal sums is of the kind E exactly if its difference is in SigmaE(|U_st|); if it is not, the
#       difference is +-10 or +-2 and the union holds ten elements of D;
#  B1   (b')  a signing with a pair of the kind E has at most one pair with unequal sums that is not of the kind E;
#  B2   (b'') and none; for every witness (j_1, e) of c: v_5(e) != i; v_5(e) < i => every pair with unequal sums is of the
#       kind E; v_5(e) > i => none is;
#  ROW  |Y_E| <= 32, 48, 30, 48, 0, 8, 0, 2 and |Y_new| <= 48, 32, 48, 32, 0, 0, 0, 0 by row; |Z_III| <= III;
#       |Z| <= E + III + |Y_E| + |Y_new| <= the cell of Statement 10's table.
# usage: rb7.py FAMILY seed count tmax
import sys, time, random
import numpy as np
from zcore import *
from rz1 import crt

SIGE = {14: [14], 16: [14, 4], 18: [14, 4, 18, 6]}
ROWS = {(16, 2, 2): (22880, 8832, 32, 48, 31792), (8, 6, 6): (27232, 4544, 2, 0, 31778), (12, 4, 4): (26334, 5256, 48, 32, 31670),
        (10, 6, 4): (26640, 4968, 8, 0, 31616), (12, 6, 2): (23760, 7408, 30, 48, 31246), (8, 8, 4): (26656, 4512, 0, 0, 31168),
        (14, 4, 2): (24024, 6960, 48, 32, 31064), (10, 8, 2): (23520, 7008, 0, 0, 30528)}
for k, (E, III, a, b, cell) in ROWS.items(): assert E + III + a + b == cell, k

def v5(d):
    k = 0
    while d % 5 == 0: d //= 5; k += 1
    return k

def analyse(name, n, C, ilev, out):
    t0 = time.time()
    m = len(C)
    assert len(set(b % 5**(ilev - 1) for b in C)) == 1
    cl5 = {}
    for b in C: cl5[b % 5**ilev] = cl5.get(b % 5**ilev, 0) + 1
    sz5 = sorted(cl5.values(), reverse=True)
    assert len(cl5) <= 4 and sz5[0] <= 10 and all(x <= 4 for x in sz5[1:]), sz5        # (H10)
    Dres = max(cl5, key=cl5.get); Didx = set(t for t, b in enumerate(C) if b % 5**ilev == Dres)
    R = zsets(n, C)
    classes = R['classes']; sizes = tuple(len(c) for c in classes); j1 = R['j1']
    if j1 is None or len(classes) != 3 or any(s % 2 for s in sizes): return None
    Y = np.flatnonzero(R['Y']); cs = R['cs']
    fails = []
    def A(cond, what):
        if not cond: fails.append(what)
    S = 1 - 2 * ((Y[:, None] >> np.arange(m)) & 1)
    dE = [d for d in divisors(n) if d > 1 and d % 3 and d % 5]
    pairs = [(0, 1), (0, 2), (1, 2)]
    nE = np.zeros(len(Y), dtype=int); nN = np.zeros(len(Y), dtype=int)
    for (s, t) in pairs:
        el = [C[x] for x in classes[s] + classes[t]]
        sg = np.concatenate([S[:, classes[s]], -S[:, classes[t]]], axis=1) if len(Y) else np.zeros((0, len(el)), dtype=np.int64)
        ke = np.zeros(len(Y), dtype=bool)
        for d in dE:
            ke |= ~np.any(sg @ vecs(d, el), axis=1)
        diff = cs[s][Y].astype(int) - cs[t][Y].astype(int)
        un = diff != 0
        r = sizes[s] + sizes[t]
        inS = np.isin(np.abs(diff), SIGE.get(r, []))
        A(not np.any(un & (ke != inS)), 'S5: kind E exactly if the difference is in SigmaE')
        notE = un & ~ke
        A(not np.any(notE & ~np.isin(np.abs(diff), [10, 2])), 'S5: a pair not of the kind E with a difference other than 10, 2')
        if notE.any():
            A(len(Didx) == 10 and Didx <= set(classes[s] + classes[t]), 'S5: a pair not of the kind E whose union does not hold ten elements of D')
        nE += (un & ke); nN += (un & ~ke)
    YE = nE > 0; Yn = ~YE
    A(not np.any(YE & (nN > 1)), "B1 (b'): a signing of Y_E with two pairs not of the kind E")
    A(not np.any(YE & (nN > 0)), "B2 (b''): a signing of Y_E with a pair not of the kind E")
    one = int((YE & (nN == 1)).sum())
    lowk = 0; highk = 0
    haslow = np.zeros(len(Y), dtype=bool); hashigh = np.zeros(len(Y), dtype=bool)
    for (j, e), w in R['wit'].items():
        if j != j1: continue
        wy = w[Y]
        if not wy.any(): continue
        k = v5(e)
        A(k != ilev, "B2 (b''): a witness with v_5(e) = i")
        if k < ilev:
            haslow |= wy
            A(not np.any(wy & (nN > 0)), "B2 (b''): v_5(e) < i and a pair not of the kind E")
        if k > ilev:
            hashigh |= wy
            A(not np.any(wy & (nE > 0)), "B2 (b''): v_5(e) > i and a pair of the kind E")
    A(not np.any(haslow & hashigh), "B2 (b''): a signing with witnesses on both sides of i")
    lowk = int(haslow.sum()); highk = int(hashigh.sum())
    E, III, yE, yN, cell = ROWS[sizes]
    nZ = int(R['Z'].sum()); nIII = int(R['ZIII'].sum()); nYE = int(YE.sum()); nYn = int(Yn.sum())
    A(int(R['E'].sum()) == E, 'ROW: E'); A(nIII <= III, 'ROW: |Z_III| <= III')
    A(nYE <= yE, 'ROW: |Y_E|'); A(nYn <= yN, 'ROW: |Y_new|')
    A(nZ <= E + III + nYE + nYn and nZ <= cell, 'ROW: |Z| <= the cell')
    A(not (R['Z'] & ~(R['E'] | R['Y'] | R['ZIII'])).any(), 'ROW: the cover')
    trip = sorted(set((int(cs[0][c]), int(cs[1][c]), int(cs[2][c])) for c in Y[YE]))[:6]
    print(f"{name} n={n} i={ilev} 3-split {sizes} sizes modulo 5^i {sz5} |Z|={nZ} |Z_III|={nIII} |Y_E|={nYE} |Y_new|={nYn} "
          f"signings of Y with a witness v_5(e)<i: {lowk}, >i: {highk}; of Y_E with exactly one pair not of the kind E: {one}; "
          f"FAILS: {sorted(set(fails)) if fails else 'none'} ; {time.time()-t0:.0f}s C={C}", file=out, flush=True)
    return dict(row=sizes, nZ=nZ, nYE=nYE, nYn=nYn, one=one, fails=len(fails), ilev=ilev, low=lowk, high=highk, n=n)

EVEN7 = {14: [[2] * 7], 16: [[4, 2, 2, 2, 2, 2, 2]], 18: [[4, 4, 2, 2, 2, 2, 2], [6, 2, 2, 2, 2, 2, 2]]}

def lay7(rng, ks, kt, kr):
    """residues modulo 7: the union of the classes s, t one full group of even sizes; the class r and the class t share
    their residues up to pairs of equal residues.  Returns (Rs, Rt, Rr) or None."""
    u = ks + kt
    if u not in EVEN7: return None
    T = list(rng.choice(EVEN7[u])); rng.shuffle(T)
    pool = [c for c in range(7) for _ in range(T[c])]
    if kr >= kt:
        rng.shuffle(pool); Rt = pool[:kt]; Rs = pool[kt:]
        Rr = Rt[:]
        for _ in range((kr - kt) // 2):
            x = rng.randrange(7); Rr += [x, x]
    else:
        prs = []
        for _ in range((kt - kr) // 2):
            cand = [c for c in range(7) if pool.count(c) >= 2]
            if not cand: return None
            x = rng.choice(cand); pool.remove(x); pool.remove(x); prs += [x, x]
        rng.shuffle(pool); Rr = pool[:kr]; Rs = pool[kr:]; Rt = Rr + prs
    return Rs, Rt, Rr

def gen_fam(rng, force_row=None):
    row = force_row or rng.choice([(16, 2, 2), (16, 2, 2), (12, 4, 4), (12, 4, 4), (10, 6, 4), (10, 6, 4), (12, 6, 2), (12, 6, 2), (14, 4, 2), (14, 4, 2), (8, 6, 6), (8, 8, 4), (10, 8, 2)])
    ks = list(row)
    sizes5 = list(rng.choice([(10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 4, 2), (8, 4, 4, 4), (9, 4, 4, 3)]))
    c3 = [t for t in range(3) for _ in range(ks[t])]          # the class modulo 3 of each of the twenty slots
    lab = [None] * 20
    cap = {t: [x for x in range(20) if c3[x] == t] for t in range(3)}
    mode = rng.choice(['one', 'one', 'one', 'one', 'one', 'split', 'rand'])
    if mode == 'rand':
        L = [f for f in range(4) for _ in range(sizes5[f])]; rng.shuffle(L); lab = L
    else:
        big = [t for t in range(3) if ks[t] >= sizes5[0]]
        if mode == 'one' and big:
            t = rng.choice(big)
            for _ in range(sizes5[0]): lab[cap[t].pop()] = 0
        else:
            free = [x for x in range(20)]; rng.shuffle(free)
            if mode == 'split' and sizes5[0] == 10:
                # five and five in two classes, or six and four
                a, b = rng.sample(range(3), 2); h = rng.choice([5, 6, 4])
                if len(cap[a]) >= h and len(cap[b]) >= 10 - h:
                    for _ in range(h): lab[cap[a].pop()] = 0
                    for _ in range(10 - h): lab[cap[b].pop()] = 0
            cnt = sum(1 for x in lab if x == 0)
            for x in free:
                if cnt >= sizes5[0]: break
                if lab[x] is None:
                    lab[x] = 0; cnt += 1
                    for t in range(3):
                        if x in cap[t]: cap[t].remove(x)
        for f in sorted((1, 2, 3), key=lambda f: (sizes5[f] != 3, f)):       # the classes of three first
            s = sizes5[f]
            pats = {3: [(1, 1, 1)], 4: [(4, 0, 0), (0, 4, 0), (0, 0, 4), (2, 2, 0), (2, 0, 2), (0, 2, 2)], 2: [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]}[s]
            pats = [p for p in pats if all(p[t] <= len(cap[t]) for t in range(3))]
            if pats and rng.random() < 0.95:
                p = rng.choice(pats)
                for t in range(3):
                    for _ in range(p[t]): lab[cap[t].pop()] = f
            else:
                free = [x for x in range(20) if lab[x] is None]; rng.shuffle(free)
                for x in free[:s]:
                    lab[x] = f
                    for t in range(3):
                        if x in cap[t]: cap[t].remove(x)
    if any(x is None for x in lab): return None
    lev3 = rng.random() < 0.3
    q5 = 125 if lev3 else 25
    Dx = [x for x in range(20) if lab[x] == 0]
    st = rng.choice(['b', 'b', 'b', 'c', 'a', 'a', 'near', 'rand'])
    if st == 'a' and not lev3: st = 'b'
    d2 = {}; d3 = {}
    seq = {'b': [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 'c': [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], 'a': [0] * 5 + [1] * 5,
           'near': rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 0], [0, 0, 0, 0, 0, 1, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0, 0, 1, 2, 3], [0] * 10]),
           'rand': [rng.randrange(5) for _ in range(10)]}[st]
    rng.shuffle(Dx)
    for z, x in enumerate(Dx):
        d2[x] = seq[z % 10]; d3[x] = (z % 5) if st == 'a' else 0
    for f in (1, 2, 3):
        h = rng.randrange(5); h3 = rng.randrange(5)
        for x in range(20):
            if lab[x] == f:
                d2[x] = h if rng.random() < 0.97 else rng.randrange(5); d3[x] = h3 if rng.random() < 0.97 else rng.randrange(5)
    r5 = [lab[x] + 5 * d2[x] + (25 * d3[x] if lev3 else 0) for x in range(20)]
    # modulo 7
    m7 = rng.choice(['copy', 'copy', 'copy', 'copy', 'flat', 'c7'])
    r7 = [0] * 20
    if st == 'c' and rng.random() < 0.6: m7 = 'c7'
    if m7 == 'copy':
        perm = rng.choice([q for q in [(0, 1, 2), (0, 2, 1), (1, 2, 0), (1, 0, 2), (2, 0, 1), (2, 1, 0)] if ks[q[0]] + ks[q[1]] in EVEN7])
        got = lay7(rng, ks[perm[0]], ks[perm[1]], ks[perm[2]])
        if got is None: m7 = 'flat'
        else:
            for t, Rl in zip(perm, got):
                idx = [x for x in range(20) if c3[x] == t]; rng.shuffle(idx)
                for x, v in zip(idx, Rl): r7[x] = v
            # the three elements of a class of three (one in each class) congruent modulo 7, often
            for f in (1, 2, 3):
                idx = [x for x in range(20) if lab[x] == f]
                if len(idx) == 3 and rng.random() < 0.0: pass
    if m7 == 'c7':
        six = [x for x in Dx if d2[x] == 0][:6]
        fr = list(range(7)); rng.shuffle(fr)
        for x in range(20): r7[x] = fr[0]
        for z, x in enumerate(six): r7[x] = fr[1 + z]
    mods = [3, q5, 7]; res = [c3, r5, r7]
    u = rng.random()
    if u < 0.15:
        mods[0] = 9; res[0] = [c3[x] + 3 * rng.randrange(3) for x in range(20)]
    elif u < 0.4 and not lev3:
        p = rng.choice([11, 13]); mods.append(p)
        pal = [rng.randrange(p) for _ in range(rng.choice([1, 1, 2]))]; res.append([rng.choice(pal) for _ in range(20)])
    n = 1
    for q in mods: n *= q
    C = [crt([res[z][x] for z in range(len(mods))], mods) for x in range(20)]
    ilev = 1
    if n in (525, 1575, 2625) and rng.random() < 0.35:
        P = q5; q = n // P
        C = [crt([5 * (v % P), v % q], [5 * P, q]) for v in C]; n = 5 * n; ilev = 2
    return n, C, ilev

def gen_1064(rng):
    """aimed at the class sums +-(10, 6, -4) of the row (10,6,4): D = K_6 + K_4 (ten elements, the class 0 modulo 5) in the
    structure (b) at 25 or near it; K_10 in the classes 1, 2, 3 modulo 5 ((4,4,2) or (4,3,3)); modulo 7 the union K_10 + K_4
    one full group (2^7), or K_6 with one element of K_10 seven classes; modulo 11 the union K_10 + K_6 as (6,1^10), or flat."""
    c3 = [0] * 10 + [1] * 6 + [2] * 4
    sm = rng.choice([[4, 4, 2], [4, 3, 3]]); labs = [f + 1 for f in range(3) for _ in range(sm[f])]; rng.shuffle(labs)
    lab = labs + [0] * 10
    seq = rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 1, 2, 3, 4, 0, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], [0, 0, 1, 1, 2, 2, 3, 4, 3, 4]])
    if rng.random() < 0.3: rng.shuffle(seq)
    d2 = [0] * 20
    for z in range(10): d2[10 + z] = seq[z]
    hs = [rng.randrange(5) for _ in range(4)]
    for x in range(10): d2[x] = hs[lab[x]] if rng.random() < 0.9 else rng.randrange(5)
    r5 = [lab[x] + 5 * d2[x] for x in range(20)]
    r7 = [0] * 20
    m7 = rng.choice(['two7', 'two7', 'six', 'flat'])
    if m7 == 'two7':
        pool = [c for c in range(7) for _ in range(2)]; rng.shuffle(pool)
        for x, v in zip(list(range(10)) + list(range(16, 20)), pool): r7[x] = v
        for x in range(10, 16): r7[x] = rng.choice([r7[rng.choice(range(16, 20))], rng.randrange(7)])
    elif m7 == 'six':
        fr = list(range(7)); rng.shuffle(fr)
        for x in range(20): r7[x] = fr[0]
        for z in range(6): r7[10 + z] = fr[1 + z]
    r11 = [0] * 20
    if rng.random() < 0.6:
        fr = list(range(11)); rng.shuffle(fr)
        for x in range(10): r11[x] = fr[1 + x]
        for x in range(10, 16): r11[x] = fr[0]
        for x in range(16, 20): r11[x] = rng.choice(fr)
    mods = [3, 25, 7, 11]
    C = [crt([c3[x], r5[x], r7[x], r11[x]], mods) for x in range(20)]
    return 5775, C, 1

FIXED = [("Statement 11 (i)", 2835, [132, 132, 220, 316, 515, 515, 640, 868, 915, 988, 1045, 1118, 1118, 1131, 1131, 1717, 1910, 1910, 2422, 2616]),
         ("Statement 11 (ii)", 2835, [16, 132, 220, 515, 515, 640, 915, 915, 1045, 1118, 1118, 1131, 1131, 1266, 1450, 1910, 1910, 2002, 2122, 2422]),
         ("Statement 11 (iii)", 14175, [60, 626, 1560, 2327, 2625, 2970, 4005, 6501, 7230, 8202, 8295, 8565, 8640, 9603, 9603, 9675, 11103, 11103, 12001, 13702]),
         ("Statement 11 (v)", 525, [52, 75, 105, 126, 150, 210, 225, 227, 300, 301, 315, 375, 402, 420, 450, 453, 453, 453, 453, 476])]

def main():
    fam = sys.argv[1]; seed = int(sys.argv[2]); cnt = int(sys.argv[3]); tmax = float(sys.argv[4])
    rng = random.Random(seed); t0 = time.time(); tot = []
    if fam == 'fixed':
        for name, n, C in FIXED:
            r = analyse(name, n, C, 1, sys.stdout)
            if r: tot.append(r)
    else:
        k = 0
        while k < cnt and time.time() - t0 < tmax:
            g = gen_1064(rng) if fam == 't1064' else gen_fam(rng, (10, 6, 4) if fam == 'row1064' else None)
            if g is None: continue
            n, C, ilev = g
            try:
                r = analyse(f"{fam}-{seed}-{k+1}", n, C, ilev, sys.stdout)
            except AssertionError:
                continue                      # the generator left (H10): not counted
            if r is None: continue
            k += 1; tot.append(r)
    rows = {}
    for r in tot:
        a = rows.setdefault(r['row'], [0, 0, 0, 0]); a[0] += 1; a[1] = max(a[1], r['nYE']); a[2] = max(a[2], r['nYn']); a[3] = max(a[3], r['nZ'])
    print(f"SUMMARY {fam} seed {seed}: multisets {len(tot)}; with i = 2: {sum(1 for r in tot if r['ilev'] == 2)}; on a modulus with 11 or 13: {sum(1 for r in tot if r['n'] % 11 == 0 or r['n'] % 13 == 0)}; "
          f"with Y_E not empty {sum(1 for r in tot if r['nYE'])}; with Y_new not empty {sum(1 for r in tot if r['nYn'])}; with both {sum(1 for r in tot if r['nYE'] and r['nYn'])}; "
          f"signings of Y with a witness v_5(e) < i: {sum(r['low'] for r in tot)}, > i: {sum(r['high'] for r in tot)}; "
          f"signings of Y_E with exactly one pair not of the kind E: {sum(r['one'] for r in tot)}; by row (multisets, largest |Y_E|, largest |Y_new|, largest |Z|): {sorted(rows.items())}; "
          f"multisets with a failed assertion {sum(1 for r in tot if r['fails'])}; {time.time()-t0:.0f}s", flush=True)

if __name__ == '__main__':
    main()
