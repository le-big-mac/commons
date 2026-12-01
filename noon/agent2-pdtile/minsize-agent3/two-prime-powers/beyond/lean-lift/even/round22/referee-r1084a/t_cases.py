# Lemma A108, Fact W8, Remark W held against exact counts.  usage: t_cases.py MODE SEED SECONDS
import sys, random, time, math
import numpy as np
from rf_lib import *

O10 = {(10,): 0, (9, 1): 0, (7, 2, 1): 0, (8, 2): 16, (8, 1, 1): 26, (7, 3): 36, (6, 4): 12, (6, 3, 1): 24, (6, 2, 2): 38,
       (5, 5): 32, (5, 4, 1): 20, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
W8 = {(8,): 0, (7, 1): 0, (5, 2, 1): 0, (4, 4): 0, (4, 3, 1): 0, (4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (6, 1, 1): 8, (3, 3, 2): 4}
OY = {(6, 2): 4, (4, 3, 1): 6, (3, 3, 2): 6, (4, 2, 2): 8, (5, 3): 8, (6, 1, 1): 8, (8,): 0, (7, 1): 0, (5, 2, 1): 0, (4, 4): 0}
C2 = {(4, 2, 2): 2928, (6, 2): 1616, (5, 3): 2244, (6, 1, 1): 2016, (4, 3, 1): 1512, (3, 3, 2): 1664}
ZZ = {(4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (3, 3, 2): 4, (4, 3, 1): 0, (6, 1, 1): 8}
C3 = {(6, 2, 2): 2932, (4, 4, 2): 2816, (5, 5): 2752, (4, 3, 3): 2712, (7, 3): 2520, (8, 2): 2368, (5, 3, 2): 2216, (6, 4): 1896,
      (8, 1, 1): 1820, (6, 3, 1): 1680, (5, 4, 1): 1400, (9, 1): 0, (7, 2, 1): 0}
C3iii = {(4, 2, 2): 2932, (5, 3): 2788, (6, 2): 2740, (6, 1, 1): 2740, (3, 3, 2): 2612, (4, 3, 1): 2580}

fails = []
def chk(cond, what, data):
    if not cond:
        fails.append((what, data))
        print("FAIL", what, data, flush=True)

def check_eight(n, Y, iy):
    """Lemma L8 as used, Fact W8, Remark W (1) for one multiset of eight elements"""
    sp = iy['split']; j = iy['j']
    o = int(iy['O'].sum()); w = int(iy['W'].sum())
    chk(o <= OY[sp], "|O(Y)| above S8's number", (n, Y, sp, o))
    levs = set()
    for idx, lv in iy['levels_of'].items():
        chk(len(lv) == 1 and j is not None and lv[0] >= j, "a signing of O(Y) without ONE level >= j_Y", (n, Y, sp, lv))
        levs.update(lv)
    chk(len(levs) <= 1 or sp == (3, 3, 2), "two levels outside (3,3,2)", (n, Y, sp, sorted(levs)))
    if sp == (3, 3, 2) and len(levs) == 2:
        cnt = {l: sum(1 for lv in iy['levels_of'].values() if lv == (l,)) for l in levs}
        chk(min(levs) == j and cnt[min(levs)] <= 2 and cnt[max(levs)] <= 4, "(3,3,2) levels", (n, Y, cnt))
    chk(w <= W8[sp], "Fact W8: |W(Y)| above the number of its 3-split", (n, Y, sp, w))
    if sp == (4, 2, 2):
        chk(iy['Wv'] <= {j}, "Fact W8 (4,2,2): v not j_Y", (n, Y, sorted(iy['Wv'])))
    # Remark W (1)
    for v in iy['Wv']:
        chk(v in levs or (sp == (6, 1, 1) and v == j), "Remark W (1): v of W(Y) not a level of O(Y)", (n, Y, sp, v, sorted(levs)))
    # the numbers z of (C2) and M of S8: signings of sum 0 bad at some d with v >= least level (>= j_Y)
    return levs

def check_pair(n, X, Y, stats):
    ix = info_class(X, n); iy = info_class(Y, n)
    levs = check_eight(n, Y, iy)
    spx = ix['split']; spy = iy['split']; jx = ix['j']; jy = iy['j']
    npx = int(ix['Np'].sum()); ost = int(ix['Ostar'].sum()); o = int(iy['O'].sum()); w = int(iy['W'].sum())
    chk(npx <= 2, "|N'(X)| > 2", (n, X))
    chk(ost <= O10[spx], "|O*(X)| above O10+", (n, X, spx, ost))
    P, P1 = pi_set(X, Y, n, ix['masks'], iy['masks'])
    sy = sums(8)
    pi = int(P.sum()); A = int(P[:, sy != 0].sum()); B = pi - A; B1 = int(P1[:, sy == 0].sum())
    chk(B1 <= w * npx, "B1 above |W(Y)| |N'(X)|", (n, X, Y, B1, w, npx))
    jxx = jx if jx is not None else 10**9
    if o == 0:
        case = "C1"; bound = 70 * ost + 24 * npx; boundW = bound
        chk(pi <= 2660 + 24 * npx, "C1 crude", (n, X, Y, pi))
    elif all(l <= jxx for l in levs):
        case = "C2 Y=%s" % (spy,)
        bound = C2[spy] + 32 * npx; boundW = C2[spy] + npx * (8 + w)
        chk(pi <= o * (252 + npx) + ZZ[spy] * ost + 24 * npx, "C2 formula with counted |O(Y)|, |O*(X)|", (n, X, Y, pi))
        chk(A <= o * (252 + npx), "C2 type A", (n, X, Y, A))
    elif all(l > jxx for l in levs):
        if spx == (6, 2, 2):
            X6 = [X[i] for i in ix['parts'][0]]
            i6 = info_class(X6, n)
            o6 = int(i6['O'].sum())
            chk(o6 <= 2, "|O(X_6)| > 2", (n, X6))
            if o6 == 0:
                case = "C3 X=(6,2,2) (i)"; num = 2740
            else:
                l6 = set(i6['levels_of'].values())
                chk(len(l6) == 1 and len(next(iter(l6))) == 1, "O(X_6) without one level", (n, X6, l6))
                v6 = next(iter(l6))[0]
                if v6 < jy:
                    case = "C3 X=(6,2,2) (ii)"; num = 2916
                else:
                    case = "C3 X=(6,2,2) (iii) Y=%s" % (spy,); num = C3iii[spy]
        else:
            case = "C3 X=%s" % (spx,); num = C3[spx]
        bound = num + 24 * npx; boundW = num
        chk(B1 == 0, "Remark W (2): a B1 pair in (C3)", (n, X, Y, B1))
    else:
        case = "C3' Y=(3,3,2)"; bound = 1332; boundW = 1332
        chk(spy == (3, 3, 2), "C3' outside (3,3,2)", (n, X, Y))
        chk(B1 == 0, "Remark W (2): a B1 pair in (C3')", (n, X, Y, B1))
    chk(pi <= bound, "Lemma A108: |Pi| above the number of its case " + case, (n, X, Y, pi, bound))
    chk(pi <= boundW, "Remark W (2): |Pi| above the number without the term in N'(X), " + case, (n, X, Y, pi, boundW))
    chk(pi <= 2992 and (npx > 0 or pi <= 2932), "|Pi| above 2992 / 2932", (n, X, Y, pi))
    if pi > 2932:
        chk(npx > 0 and spy == (4, 2, 2) and jy <= jxx, "Remark W: above 2932 elsewhere", (n, X, Y, pi))
        chk(pi <= 2928 + npx * (8 + w), "Remark W: above 2928 + n'(8 + |W|)", (n, X, Y, pi))
    key = (case, npx > 0)
    s = stats.setdefault(key, [0, -1, None, bound])
    s[0] += 1
    if pi > s[1]: s[1] = pi; s[2] = (n, X, Y); s[3] = bound
    stats['maxW'] = max(stats.get('maxW', 0), w)
    return pi, case

# ---------- generators
def partitions23(m):
    out = []
    for a in range(m, 0, -1):
        for b in range(min(a, m - a), 0, -1):
            c = m - a - b
            if c == 0: out.append((a, b))
            elif 0 < c <= b: out.append((a, b, c))
    return out
PART = {m: partitions23(m) for m in range(2, 11)}

def gen_tree(m, pos, k, rng, pstay):
    if m <= 1 or pos >= k: return [0] * m
    if rng.random() < pstay:
        c = rng.randrange(3)
        return [c * 3**pos + r for r in gen_tree(m, pos + 1, k, rng, pstay)]
    parts = rng.choice(PART[m]); digs = rng.sample(range(3), len(parts)); out = []
    for dg, sz in zip(digs, parts):
        out += [dg * 3**pos + r for r in gen_tree(sz, pos + 1, k, rng, pstay)]
    return out

def gen_first(sizes, j, k, rng, pstay):
    base = sum(rng.randrange(3) * 3**i for i in range(j - 1))
    digs = rng.sample(range(3), len(sizes)); out = []
    for dg, sz in zip(digs, sizes):
        out += [base + dg * 3**(j - 1) + r for r in gen_tree(sz, j, k, rng, pstay)]
    return out

def qpart(m, q, rng, mode):
    if q == 1: return [0] * m
    if mode == 'const': return [rng.randrange(q)] * m
    if mode == 'pool':
        pool = [rng.randrange(q) for _ in range(rng.choice((2, 2, 3, 4)))]
        return [rng.choice(pool) for _ in range(m)]
    if mode == 'pairs':
        pool = [rng.randrange(q) for _ in range(rng.choice((2, 3, 5)))]
        out = []
        while len(out) < m:
            r = rng.choice(pool); out += [r, r]
        return out[:m]
    if mode == 'five':   # two elements in each class modulo 5 (ten elements), the rest of q constant or from a pool of two
        q5 = 5 if q % 25 else 25
        rest = q // q5
        base = [rng.randrange(rest)] * 2 if rest > 1 else [0]
        cl = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        if rng.random() < 0.3: rng.shuffle(cl)
        out = []
        for c in cl[:m]:
            r5 = c if q5 == 5 else c + 5 * rng.randrange(5)
            rr = base[0] if (rest == 1 or rng.random() < 0.85) else rng.randrange(rest)
            out.append(crt([(r5, q5), (rr, rest)]) if rest > 1 else r5)
        return out
    if mode == 'orient':  # eight elements: residues 0/1 patterns at each prime of q (the patterns that make W(Y) large)
        ps = sorted(factorize(q).keys())
        out = []
        for i in range(m):
            out.append(crt([(rng.choice((0, 0, 1)), p) for p in ps]))
        return out
    raise ValueError

def make(sizes, j, k, q, rng, mode, pstay):
    t = gen_first(sizes, j, k, rng, pstay) if sizes else gen_tree(sum(sizes) if sizes else 0, 0, k, rng, pstay)
    qs = qpart(len(t), q, rng, mode)
    return [crt([(a, 3**k), (b, q)]) if q > 1 else a for a, b in zip(t, qs)]

def report(stats, t0, npairs, tag):
    print("%s: %d pairs counted exactly in %d s; failures: %d; largest |W(Y)| met: %d" % (tag, npairs, time.time() - t0, len(fails), stats.get('maxW', 0)))
    cases = sorted({k[0] for k in stats if isinstance(k, tuple)})
    for c in cases:
        a = stats.get((c, False)); b = stats.get((c, True))
        print("  %-34s N'(X) empty: %6s pairs, largest |Pi| %5s of %5s | N'(X) not empty: %6s pairs, largest %5s of %5s" % (
            c, a[0] if a else 0, a[1] if a else '-', a[3] if a else '-', b[0] if b else 0, b[1] if b else '-', b[3] if b else '-'))

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); stats = {}; npairs = 0
    if mode == 'w8':
        best = {}; cnt = 0
        QS = (5, 7, 11, 13, 25, 49, 35, 55, 65, 77, 91, 175, 245, 385, 455, 1001, 5005)
        while time.time() - t0 < secs:
            k = rng.choice((1, 2, 2, 3, 3, 4)); q = rng.choice(QS); n = 3**k * q
            sizes = rng.choice(PART[8] + [(4, 2, 2), (6, 2), (5, 3), (3, 3, 2), (6, 1, 1)] * 2)
            Y = make(sizes, rng.randrange(1, k + 1), k, q, rng, rng.choice(('pool', 'pairs', 'orient', 'orient', 'const')), rng.choice((0.3, 0.6)))
            iy = info_class(Y, n); check_eight(n, Y, iy); cnt += 1
            w = int(iy['W'].sum()); sp = iy['split']
            if w > best.get(sp, (-1,))[0]: best[sp] = (w, n, Y)
        print("w8 seed %d: %d multisets of eight elements counted exactly in %d s; failures: %d" % (seed, cnt, time.time() - t0, len(fails)))
        for sp in sorted(best): print("  ", sp, "largest |W(Y)| met:", best[sp][0], "of", W8[sp], "at", best[sp][1:])
        sys.exit()
    SPX = [s for s in O10 if s != (10,)]
    SPY = [(4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), (4, 4), (7, 1), (5, 2, 1)]
    while time.time() - t0 < secs:
        if mode == 'tree':      # powers of 3 and one prime, every 3-split of both
            k = rng.choice((3, 4, 4, 5)); q = rng.choice((1, 1, 5, 7, 11)); mx = my = 'pool' if q > 1 else 'const'
            spx = rng.choice(SPX); spy = rng.choice(SPY)
        elif mode == 'five':    # N'(X) not empty: X two in each class modulo 5; Y with the patterns 0/1
            k = rng.choice((3, 4)); q = rng.choice((5, 35, 55, 385)); mx = 'five'; my = rng.choice(('orient', 'orient', 'pool', 'const'))
            spx = rng.choice(SPX + [(6, 2, 2)] * 6 + [(4, 4, 2)] * 2); spy = rng.choice(SPY[:6] + [(4, 2, 2)] * 6)
        elif mode == 'odd':     # the 3-splits that the author's table marks "below"
            k = rng.choice((3, 4, 5)); q = rng.choice((1, 5, 7, 35)); mx = rng.choice(('const', 'pool', 'pairs')) if q > 1 else 'const'
            my = rng.choice(('const', 'pool')) if q > 1 else 'const'
            spx = rng.choice([(8, 2), (6, 4), (7, 3), (5, 5), (5, 3, 2), (4, 3, 3), (8, 1, 1), (6, 3, 1), (5, 4, 1), (6, 2, 2)])
            spy = rng.choice([(5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), (3, 3, 2), (4, 2, 2), (6, 2)])
        jx = rng.randrange(1, k); jy = rng.randrange(1, k)
        ps = rng.choice((0.2, 0.5, 0.8))
        X = make(spx, jx, k, q, rng, mx, ps); Y = make(spy, jy, k, q, rng, my, ps)
        n = 3**k * q
        check_pair(n, X, Y, stats); npairs += 1
    report(stats, t0, npairs, "%s seed %d" % (mode, seed))
    for c in sorted({k[0] for k in stats if isinstance(k, tuple)}):
        for f in (False, True):
            s = stats.get((c, f))
            if s and s[1] >= 0.9 * s[3] and s[1] > 0: print("   near or at its number:", c, "N'(X) not empty" if f else "", s[1], "of", s[3], "at", s[2])
