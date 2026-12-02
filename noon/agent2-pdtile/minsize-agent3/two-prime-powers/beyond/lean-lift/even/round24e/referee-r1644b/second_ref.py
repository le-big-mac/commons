# Referee r1644b, second look: recounts and recomputations for Statements 13, 14, 16 of the revised text.
import itertools, collections, re, sys, time
import numpy as np
from math import comb
from cnt_ref import bad_codes, divisors, analyse
exec(open('tab_ref.py').read().split("print('== as the text")[0])
exec(open('t7_ref.py').read().split("comps = [c for c in itertools.product(range(5), repeat=7)")[0])   # my W(L, y, z)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def ZofC(Cl, n):
    sets = {d: bad_codes(Cl, d) for d in divisors(n)}
    ZC = np.zeros(1 << len(Cl), dtype=bool)
    for d in sets:
        v = v3(d)
        if v == 0: continue
        m = np.zeros(1 << len(Cl), dtype=bool); m[sets[d]] = True
        for g in divisors(d // 3**v): m[sets[g]] = False
        ZC |= m
    return int(ZC.sum())
# (1) Statement 16 (c): the class of sixteen with (7,7,2) modulo 5, and Z20's class with 2218 as a control
Cl = [6, 19, 164, 496, 569, 586, 651, 654, 739, 891, 1134, 1136, 1299, 1378, 1378, 1946]
c5 = sorted(collections.Counter(c % 5 for c in Cl).values(), reverse=True); c3 = sorted(collections.Counter(c % 3 for c in Cl).values(), reverse=True)
z = ZofC(Cl, 2025)
print('(1) the class of Statement 16 (c) on Z_2025: classes modulo 5 %s, modulo 3 %s, |Z(C)| = %d' % (c5, c3, z)); assert z == 2212 and c5 == [7, 7, 2]
Cz = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]
z2 = ZofC(Cz, 405)
print('    control, Z20\'s class on Z_405: classes modulo 5 %s, |Z(C)| = %d' % (sorted(collections.Counter(c % 5 for c in Cz).values(), reverse=True), z2)); assert z2 == 2218
# (2) Statement 16 (a): the sums without T20's Remark R1 (min(2076, K(a) + 1052) for nb(a)); also with N24's four numbers without its two propositions
N24b = dict(LISTS); N24b.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
def nb_noR1(a): return min(2076, min(K1(a), K2(a)) + 1052)
worst = (0, None); worstb = (0, None); mainsum = None; worst_both = 0
for s, n24 in LISTS:
    for y in comps:
        for zz in comps:
            c = tuple(s[t]-y[t]-zz[t] for t in range(5))
            if min(c) < 0: continue
            a = tuple(s[t]-zz[t] for t in range(5)); a2 = tuple(s[t]-y[t] for t in range(5))
            ey, ez = evp(y, s), evp(zz, s)
            if ey and ez:
                e = 512 if (srt(a) in H20 or srt(a2) in H20) else 768
                two = 0 if (srt(a) == (4,4,4,4,4) and srt(a2) == (4,4,4,4,4)) else 2
                tot = 382096 + IIIcol(c) + Fval(s, y, zz) + e + 6*tt(a) + 6*tt(a2) + two + n24
                if s == (8,4,4,4,4) and y == (4,0,0,0,0) and zz == (4,0,0,0,0): mainsum = tot
                else: worst_both = max(worst_both, tot)
            else:
                cands = []
                if not ez: cands.append(6*nb_noR1(a))
                if not ey: cands.append(6*nb_noR1(a2))
                tot = 382096 + IIIcol(c) + min(cands) + n24
                if tot > worst[0]: worst = (tot, (s, y, zz))
                totb = tot - n24 + N24b[s]
                if totb > worstb[0]: worstb = (totb, (s, y, zz))
print('(2) without Remark R1: largest sum of a placement with a union that is not heavy: %d at %s (%d below 501954); with N24\'s four numbers without its two propositions as well: %d; main placement %d; largest other placement with both unions heavy %d' % (worst[0], worst[1], 501954 - worst[0], worstb[0], mainsum, worst_both))
assert worst[0] == 501784 and mainsum == 501074 and worstb[0] <= 501954
# (3) Statement 13: my W against the displayed formula of the statement, for every laying; the largest values; how many layings have them
def C2(n, k2):
    if k2 % 2: return 0
    k = k2 // 2
    return comb(n, k) if 0 <= k <= n else 0
def W13(L, y, zz):
    tot = 0
    for u in (1, -1):
        p = 1; p0 = 1
        for g in range(7):
            c = L[g] - y[g] - zz[g]
            p *= sum(C2(y[g], y[g]+rho) * C2(c, c + 2*u + rho) * C2(zz[g], zz[g]+rho) for rho in range(-4, 5))
            p0 *= (comb(y[g], y[g]//2) if y[g] % 2 == 0 else 0) * C2(c, c + 2*u) * (comb(zz[g], zz[g]//2) if zz[g] % 2 == 0 else 0)
        tot += p - p0
    return tot
comps7 = [c for c in itertools.product(range(5), repeat=7) if sum(c) == 4]
LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
mx = []; n512 = 0
for L in LISTS7:
    best = 0; nbest = 0; nl = 0; npos = 0
    for y in comps7:
        for zz in comps7:
            if any(y[g] + zz[g] > L[g] for g in range(7)): continue
            nl += 1
            w = W(L, y, zz); w13 = W13(L, y, zz)
            assert w == w13, (L, y, zz, w, w13)
            if w > 0: npos += 1
            if w > best: best, nbest = w, 1
            elif w == best: nbest += 1
            if w >= 512: n512 += 1
    mx.append(best)
    print('(3) %s: %d layings, %d with W > 0, largest W = %d in %d layings; my W equals the formula of Statement 13 on every laying' % (L, nl, npos, best, nbest))
assert mx == [128, 256, 256, 512, 480, 264, 232] and n512 == 1
print('    layings with W >= 512 over the seven lists: %d' % n512)
# (4) the twenty multisets of the author's run (h), built as run_h.py builds them, counted by my counter; against the lines of run_h.out
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646]*4; Z0 = [8021]*4
CASES = [((4,4,4,4,4,2,2), (0,0,0,2,2,0,0), (0,0,0,2,2,0,0)), ((4,4,4,4,4,2,2), (0,0,2,2,0,0,0), (0,0,0,2,2,0,0)), ((6,4,4,4,2,2,2), (2,0,0,2,0,0,0), (4,0,0,0,0,0,0)),
         ((6,6,4,2,2,2,2), (2,2,0,0,0,0,0), (4,0,0,0,0,0,0)), ((6,6,4,2,2,2,2), (0,4,0,0,0,0,0), (2,2,0,0,0,0,0)), ((6,6,4,2,2,2,2), (2,0,2,0,0,0,0), (4,0,0,0,0,0,0)),
         ((8,4,4,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ((8,6,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ((10,4,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0)), ((12,2,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0))]
lines = [ln for ln in open('/home/agent3/lean/lift-check/even/round24e/r1644/run_h.out', encoding='utf-8').read().split('\n') if ' at 7' in ln and '|R| =' in ln]
assert len(lines) == 20
k = 0; top = 0; t0 = time.time()
for eleven in (False, True):
    for t7, y7, z7 in CASES:
        left = [t - a - b for t, a, b in zip(t7, y7, z7)]
        c7 = [g for g in range(7) for _ in range(left[g])]; yy = [g for g in range(7) for _ in range(y7[g])]; zz = [g for g in range(7) for _ in range(z7[g])]
        if eleven:
            n = 8505*11; mods = [1215, 7, 11]; c11 = [1 + j // 2 for j in range(16)]; y11 = [9, 9, 10, 10]; z11 = [0, 0, 0, 0]
            Cc = [crt([b % 1215, r, q], mods) for b, r, q in zip(C0, c7, c11)]; Yc = [crt([b % 1215, r, q], mods) for b, r, q in zip(Y0, yy, y11)]; Zc = [crt([b % 1215, r, q], mods) for b, r, q in zip(Z0, zz, z11)]
        else:
            n = 8505; mods = [1215, 7]
            Cc = [crt([b % 1215, r], mods) for b, r in zip(C0, c7)]; Yc = [crt([b % 1215, r], mods) for b, r in zip(Y0, yy)]; Zc = [crt([b % 1215, r], mods) for b, r in zip(Z0, zz)]
        r = analyse(Cc + Yc + Zc, n)
        m = re.search(r'\|R\| = (\d+), W = (\d+); \|A\(B\)\| = (\d+); together (\d+); outside sum 0 (\d+) = (\d+) \+ (\d+) \+ (\d+) \+ (\d+)', lines[k])
        theirs = tuple(int(x) for x in m.groups())
        w = W(t7, y7, z7)
        mine = (r['R'], w, r['AB'], r['R'] + r['AB'], r['out'], r['E'], r['SpN'], r['IIIo'], r['Np'])
        assert mine == theirs, (k, mine, theirs)
        assert r['heavy'] and r['s'] == (8,4,4,4,4) and r['y'] == (4,0,0,0,0) and r['z'] == (4,0,0,0,0) and r['list7'] == t7 and r['cover_ok']
        assert r['R'] == r['A_R'] == r['A2_R'] and r['R'] <= w and r['A_Rnot14'] == 0 and r['out'] == 498506 + r['R'] + r['AB'] <= 500818
        top = max(top, r['out']); k += 1
        print('(4) %s%s y7=%s z7=%s: |R| = %d (W = %d), |A(B)| = %d, outside sum 0 %d: as in run_h.out' % (t7, ' with (4,2^10) at 11' if eleven else '', y7, z7, r['R'], w, r['AB'], r['out']), flush=True)
print('    twenty multisets of run (h) recounted by my counter: every number of every line of run_h.out agrees; the largest count is %d; seconds %.0f' % (top, time.time() - t0))
assert top == 500818
print('second_ref.py: every assertion passed')
