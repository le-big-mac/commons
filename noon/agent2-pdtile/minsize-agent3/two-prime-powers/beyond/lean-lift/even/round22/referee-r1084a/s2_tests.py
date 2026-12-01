# Second look (role r1084a): Statement V5, Statement Y, Remark X.  Exact, my own programs.
# usage: s2_tests.py v5 | y SEED SECONDS | x5 | xdef SEED SECONDS
import sys, math, time, random, itertools
import numpy as np
from rf_lib import *

def nsign(r, t):
    """number of signings of r elements with the sum t"""
    if abs(t) > r or (r + t) % 2: return 0
    return math.comb(r, (r + t) // 2)

def comps(m, k=5):
    out = []
    def rec(pre, left, parts):
        if parts == 1:
            out.append(pre + [left]); return
        for a in range(left + 1): rec(pre + [a], left - a, parts - 1)
    rec([], m, k)
    return np.array(out, dtype=np.int64)

KS = [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)]

def tables(mX, mY, mZ):
    F = {}
    for (k1, k2) in KS:
        T = np.zeros((mX + 1, mY + 1, mZ + 1), dtype=np.int64)
        for a in range(mX + 1):
            for b in range(mY + 1):
                for c in range(mZ + 1):
                    T[a, b, c] = sum(nsign(c, s) * nsign(a, s + k1) * nsign(b, s + k2) for s in range(-c, c + 1))
        F[(k1, k2)] = T
    m = mX + mY + mZ
    G = {t: np.array([nsign(r, t) for r in range(m + 1)], dtype=np.int64) for t in range(-(m // 5), m // 5 + 1) if t != 0}
    return F, G

def scan(mX, mY, mZ, bounds, stY=False, topknown=None):
    """every structure (x, y, z) of the three classes over the five classes modulo 5; the numbers by the formulas"""
    F, G = tables(mX, mY, mZ)
    Xc, Yc, Zc = comps(mX), comps(mY), comps(mZ)
    nx, ny = len(Xc), len(Yc)
    xsorted = np.all(np.diff(Xc, axis=1) <= 0, axis=1)
    fam = {'all': 0, 'z sorted': 0, 'x sorted': 0}
    names = ['S_X', 'S_Y', 'S_ZD', "S'", "N'", "S'+N'"]
    best = {f: {q: (-1, None) for q in names} for f in fam}
    cond = {'max S\' beside the largest N\'': -1, 'max S\' beside N\' > 7000': -1}
    topN = None; viol = 0; ymax = {}
    for z in Zc:
        zs = bool(np.all(np.diff(z) <= 0))
        N = {}
        for k in KS:
            P = np.ones((nx, ny), dtype=np.int64)
            for c in range(5):
                P *= F[k][Xc[:, c][:, None], Yc[:, c][None, :], z[c]]
            N[k] = P
        SX = N[(2, 0)] + N[(-2, 0)]; SY = N[(0, 2)] + N[(0, -2)]; SZD = N[(2, 2)] + N[(-2, -2)]
        Sp = SX + SY + SZD
        Np = np.zeros((nx, ny), dtype=np.int64)
        for t in G:
            P = np.ones((nx, ny), dtype=np.int64)
            for c in range(5):
                P *= G[t][Xc[:, c][:, None] + Yc[:, c][None, :] + z[c]]
            Np += P
        vals = dict(zip(names, [SX, SY, SZD, Sp, Np, Sp + Np]))
        for f in fam:
            if f == 'z sorted' and not zs: continue
            rows = xsorted if f == 'x sorted' else slice(None)
            fam[f] += (int(xsorted.sum()) if f == 'x sorted' else nx) * ny
            for q in names:
                A = vals[q][rows]
                mval = int(A.max())
                if mval > best[f][q][0]:
                    i, j = np.unravel_index(int(A.argmax()), A.shape)
                    xi = Xc[xsorted][i] if f == 'x sorted' else Xc[i]
                    best[f][q] = (mval, (list(map(int, xi)), list(map(int, Yc[j])), list(map(int, z))))
        topN = max(topN or 0, int(Np.max()))
        if topknown is not None:
            m1 = Np == topknown
            if m1.any(): cond['max S\' beside the largest N\''] = max(cond['max S\' beside the largest N\''], int(Sp[m1].max()))
            m2 = Np > 7000
            if m2.any(): cond['max S\' beside N\' > 7000'] = max(cond['max S\' beside N\' > 7000'], int(Sp[m2].max()))
        if bounds:
            for q, b in bounds.items():
                viol += int((vals[q] > b).sum())
        if stY:
            # Statement Y on these moduli: |S_Y| <= W_Y, W_Y = 960 + 180 a for the structure (4,2,2,2,2) of Y u Z, else <= 1512
            for j in range(ny):
                yz = Yc[j] + z
                if sorted(yz.tolist()) == [2, 2, 2, 2, 4]:
                    c4 = int(np.argmax(yz)); a = int(z[c4]); wy = 960 + 180 * a
                    key = ('(4,2,2,2,2)', a)
                else:
                    wy = 1512; key = ('other', None)
                col = int(SY[:, j].max())
                ymax[key] = max(ymax.get(key, -1), col)
                if col > wy: viol += 1; print("FAIL Statement Y", Yc[j], z, col, wy)
                if col > 1512 and not (key[0] == '(4,2,2,2,2)' and a == 4): viol += 1; print("FAIL Statement Y, above 1512 elsewhere", Yc[j], z, col)
    assert topknown is None or topN == topknown
    print("row (%d,%d,%d) on moduli whose part prime to 3 is 5: structures by family: %s" % (mX, mY, mZ, fam))
    for f in fam:
        print("   family '%s': largest " % f + "; ".join("%s %d" % (q, best[f][q][0]) for q in names))
    print("   the largest S'+N' at (x, y, z) =", best['all']["S'+N'"][1], "; the largest N':", topN, ";", cond)
    if stY: print("   Statement Y: largest |S_Y| by the structure of Y u Z and a:", sorted(ymax.items(), key=str))
    print("   violations of the asserted bounds %s: %d" % (bounds, viol), flush=True)
    return F, G

def def_counts(n, B, sizes):
    """S_X, S_Y, S_ZD, N' from the definition (all signings, every divisor); the classes are the residues 0, 1, 2 modulo 3 (first split at level 1)"""
    m = len(B); rng = np.random.default_rng(3)
    idx = np.arange(1 << m, dtype=np.int64)
    pos = {r: [i for i, b in enumerate(B) if b % 3 == r] for r in range(3)}
    assert tuple(len(pos[r]) for r in range(3)) == sizes
    def csum(part):
        s = np.zeros(1 << m, dtype=np.int8)
        for i in part: s += (((idx >> i) & 1) * 2 - 1).astype(np.int8)
        return s
    sx, sy, sz = csum(pos[0]), csum(pos[1]), csum(pos[2])
    F0 = (sx.astype(np.int16) + sy + sz) == 0
    II = np.zeros(1 << m, bool); N = II.copy()
    for d in divisors(n):
        v = v3(d)
        if v > 1: continue
        mk = bad_mask_big(B, d, rng)
        if v == 0: N |= mk
        else: II |= mk
    Sp = II & ~F0 & ~((sx == sy) & (sy == sz))
    SX = Sp & (sy == sz); SY = Sp & (sx == sz); SZD = Sp & (sz != sx) & (sz != sy)
    assert int(SX.sum()) + int(SY.sum()) + int(SZD.sum()) == int(Sp.sum())
    return int(SX.sum()), int(SY.sum()), int(SZD.sum()), int((N & ~F0).sum())

def formula_counts(F, G, x, y, z):
    N = {k: math.prod(int(F[k][x[c], y[c], z[c]]) for c in range(5)) for k in KS}
    Np = sum(math.prod(int(G[t][x[c] + y[c] + z[c]]) for c in range(5)) for t in G)
    return N[(2, 0)] + N[(-2, 0)], N[(0, 2)] + N[(0, -2)], N[(2, 2)] + N[(-2, -2)], Np

def build15(x, y, z):
    B = []
    for r3, v in ((0, x), (1, y), (2, z)):
        for c in range(5):
            B += [crt([(r3, 3), (c, 5)])] * int(v[c])
    return B

def live5(B, q):
    """structure of the first live level of 5: (sorted size lists of the full groups, elements outside them, positions of the class of four if one group (4,2,2,2,2))"""
    k = 0
    while q % 5**(k + 1) == 0: k += 1
    for i in range(1, k + 1):
        groups = {}
        for pos, b in enumerate(B): groups.setdefault(b % 5**(i - 1), []).append(pos)
        full = []
        for g in groups.values():
            sub = {}
            for pos in g: sub.setdefault(B[pos] % 5**i, []).append(pos)
            if len(sub) == 5: full.append(sub)
        if full:
            sizes = sorted(sorted((len(v) for v in f.values()), reverse=True) for f in full)
            rest = len(B) - sum(sum(s) for s in sizes)
            four = None
            if sizes == [[4, 2, 2, 2, 2]] and rest == 0:
                four = [v for v in full[0].values() if len(v) == 4][0]
            return sizes, rest, four
    return None, len(B), None

if __name__ == "__main__":
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'v5':
        F, G = scan(10, 8, 4, {'S_X': 1792, 'S_Y': 1680, 'S_ZD': 128, "S'": 1792, "N'": 7692, "S'+N'": 8128}, stY=True, topknown=7692)
        # the formulas against the definition on random multisets of twenty-two elements on Z_15
        rnd = random.Random(8); Xc, Yc, Zc = comps(10), comps(8), comps(4); diff = 0; cnt = 0
        special = [([4, 2, 2, 2, 0], [0, 0, 0, 0, 8], [0, 0, 0, 0, 4]), ([2, 2, 2, 2, 2], [0, 2, 2, 2, 2], [4, 0, 0, 0, 0]), ([2, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 2])]
        for it in range(14):
            if it < len(special): x, y, z = special[it]
            else: x, y, z = Xc[rnd.randrange(len(Xc))], Yc[rnd.randrange(len(Yc))], Zc[rnd.randrange(len(Zc))]
            a = def_counts(15, build15(x, y, z), (10, 8, 4)); b = formula_counts(F, G, x, y, z); cnt += 1
            if a != b: diff += 1; print("DIFFERENT", list(x), list(y), list(z), a, b)
            if it < len(special): print("   Z_15, (x, y, z) =", x, y, z, ": S_X, S_Y, S_ZD, N' from the definition", a, ", by the formulas", b)
        print("formulas against the definition on Z_15: %d multisets of twenty-two elements, %d differences; seconds %d" % (cnt, diff, time.time() - t0))
    elif mode == 'x5':
        scan(8, 8, 4, {'S_X': 448, 'S_Y': 448, 'S_ZD': 32, "S'": 928})
        scan(10, 10, 2, {'S_X': 1848, 'S_Y': 1848, 'S_ZD': 32, "S'": 3728})
        print("seconds %d" % (time.time() - t0))
    elif mode == 'y':
        seed = int(sys.argv[2]); secs = float(sys.argv[3]); rnd = random.Random(seed)
        cnt = {}; fails = 0; seen = {}
        while time.time() - t0 < secs:
            q = rnd.choice((5, 5, 25, 35, 35, 55, 7, 175, 385))
            k5 = 2 if q % 25 == 0 else (1 if q % 5 == 0 else 0); rest = q // 5**k5
            kind = rnd.choice(('full', 'full', 'full2', 'rand', 'n7'))
            if kind == 'full2' and k5 < 2: kind = 'full'
            if k5 == 0: kind = 'rand'
            if kind in ('full', 'full2'):
                cl = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]; rnd.shuffle(cl); perm = rnd.sample(range(5), 5)
                if kind == 'full': r5 = [perm[c] + (5 * rnd.randrange(5) if k5 == 2 else 0) for c in cl]
                else:
                    g = rnd.randrange(5); r5 = [g + 5 * perm[c] for c in cl]
            elif kind == 'n7' and q % 35 == 0:
                pat = [(0, 0), (0, 0), (0, 5), (2, 0), (0, 3), (4, 0), (0, 1), (0, 6), (1, 0), (0, 4), (3, 0), (0, 2)]; rnd.shuffle(pat)
                r5 = None
            else:
                pool = [rnd.randrange(5**k5) for _ in range(rnd.choice((2, 3, 5, 6)))]; r5 = [rnd.choice(pool) for _ in range(12)]
            B = []
            for i in range(12):
                if r5 is None:
                    res = [(pat[i][0], 5**k5), (pat[i][1], 7)]
                    if rest // 7 > 1: res.append((0, rest // 7))
                else:
                    res = [(r5[i], 5**k5)] if k5 else []
                    if rest > 1: res.append((rnd.choice((0, 0, 0, rnd.randrange(rest))), rest))
                B.append(crt(res))
            # positions 0..7 are Y, 8..11 are Z
            S = signs(12); s = S.sum(axis=1)
            N = np.zeros(4096, bool)
            for e in divisors(q): N |= bad_mask(B, e)
            Np = N & (s != 0)
            tau = -S[:, 8:].sum(axis=1)
            W = sum(nsign(10, int(t)) for t in tau[Np])
            sizes, rst, four = live5(B, q) if k5 else (None, 12, None)
            if four is not None:
                a = sum(1 for p in four if p >= 8); want = 960 + 180 * a
                ok = (W == want) and int(Np.sum()) == 8; key = ('(4,2,2,2,2)', a, W)
            else:
                ok = W <= 1512 and int(Np.sum()) <= 6; key = ('other', int(Np.sum()))
                if Np.any():
                    ten = bool(np.all(np.abs(s[Np]) == 10))   # every signing of N' has the sum +-10 (the branch N_5)
                    seen[ten] = max(seen.get(ten, 0), W)
                    if ten and W > 1260: ok = False
            if int(Np.sum()) > 8: ok = False
            cnt[key] = cnt.get(key, 0) + 1
            if not ok: fails += 1; print("FAIL", q, B, sizes, rst, four, int(Np.sum()), W, flush=True)
        tot = sum(cnt.values())
        print("Statement Y on twelve elements (Y the first eight, Z the last four), moduli 5, 25, 35, 55, 7, 175, 385: %d multisets, N' from the definition; failures %d" % (tot, fails))
        print("   one full group (4,2,2,2,2) at the first live level of 5: (a, W_Y): multisets:", sorted((k[1:], v) for k, v in cnt.items() if k[0] != 'other'))
        print("   other structures: |N'|: multisets:", sorted((k[1], v) for k, v in cnt.items() if k[0] == 'other'), "; asserted there: |N'| <= 6 and W_Y <= 1512, and W_Y <= 1260 if every signing of N' has the sum +-10; largest W_Y met there, by 'all sums +-10':", sorted(seen.items()))
