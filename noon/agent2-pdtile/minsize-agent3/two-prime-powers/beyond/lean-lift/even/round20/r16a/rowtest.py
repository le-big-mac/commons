"""R16a: test of the statements for the row (16,2,2) on built multisets of twenty elements (exact counts; rows1622.pieces).
Indices 0..15 = C, 16, 17 = P, 18, 19 = P'.  n = 3^k * m; split level 1 or 2; the class of sixteen a random 3-tree, mostly
(6,6,4) with (2,2,2), (2,2,2), (4) below (the record's), (12,2,2), (10,4,2), (8,4,4), (8,6,2); residues modulo 5 (or 25) by a
structure of twenty (the seven with one full group of even sizes first), the two pairs of the first split placed in one
class, in two classes or split over classes; modulo 7 by a structure; now and then 11 or 13; one residue redrawn with
probability 0.1 for each prime other than 3.
ASSERTED for every multiset, beside (1) to (6) of rows1622.pieces (with (4), Hypothesis H20, asserted too):
 (7) Lemma I: |S| <= |N'(A)| + |Exc(A)| and the same for A'; the restrictions of S to C + P number at least |S| - |Exc(A)|;
     |Exc(A)| <= 34; Exc(A) is empty if A is one full group of even sizes of at most 8 at level 1 or 2 of 5 (Lemma U18h);
     |S| <= 544
 (8) Lemma N20h: if B is one full group at level 1 or 2 of 5 with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2),
     (8,6,2,2,2): NP <= 2178, 2048, 1928, 1920, 1808
 (9) the trade: under (4,4,4,4,4): if sC > 0 then C meets all five classes; if C meets all five classes then S <= 68 (<= 64 if
     each pair lies inside a class) [second version; the first, rowtest.v1.py, asserted S <= 68 only for sC > 0]; 4 sC + S <= 544;
     if P' has its elements in two classes then |N'(A)| <= 34 (and the same for P and A')
usage: rowtest.py SEED SECONDS [usual|rec|p11]"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18, rows1622
from rows1622 import sg, SM
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); MODE = sys.argv[3] if len(sys.argv) > 3 else 'usual'
H8 = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808}
def exc_of(A, n):
    """(|N'(A)|, |Exc(A)|): Exc = the signings of N'(A) without a member of D that divides all the others"""
    S = sg(len(A)); divs = [d for d in lib18.divisors(n) if d % 3 and d > 1]; bad = {d: lib18.bad_at(A, d, S) for d in divs}
    anyb = np.zeros(len(S), dtype=bool)
    for d in divs: anyb |= bad[d]
    idx = np.nonzero(anyb & (SM[len(A)] != 0))[0]; ex = 0
    for s in idx:
        D = [d for d in divs if bad[d][s]]
        if not any(all(x % d == 0 for x in D) for d in D): ex += 1
    return 2 * len(idx), 2 * ex
def tree3(size, depth, maxdepth, pairs, top=False):
    if size <= 1 or depth >= maxdepth: return [0] * size
    if pairs and size == 2: return [0, 0]
    r = rng.random()
    if r < 0.08 and not top: return [x * 3 for x in tree3(size, depth + 1, maxdepth, pairs)] if depth + 1 < maxdepth else [0] * size
    if top:
        parts = rng.choice([(6, 6, 4)] * 8 + [(12, 2, 2)] * 3 + [(10, 4, 2)] * 3 + [(8, 4, 4)] * 2 + [(8, 6, 2)] * 2 + [(10, 6), (8, 8), (14, 2), (12, 4), (16,), (7, 5, 4), (9, 7), (11, 5), (6, 5, 5), (9, 4, 3)])
        if pairs and any(x % 2 for x in parts): parts = (6, 6, 4)
    elif size >= 6 and size % 2 == 0 and r < 0.7: parts = [size - 4, 2, 2]
    else:
        opts = [p for p in ([(a, b, size - a - b) for a in range(size + 1) for b in range(size - a + 1)]) if (not pairs or all(x % 2 == 0 for x in p)) and max(p) < size]
        parts = list(rng.choice(opts)) if opts else [size]
    digs = [0, 1, 2]; rng.shuffle(digs); out = []
    for p, dg in zip(parts, digs):
        out += [dg + 3 * x for x in tree3(p, depth + 1, maxdepth, pairs)]
    return out
STRUCT5 = list(H8) + [(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2), (4, 4, 4, 2, 2, 4), (6, 4, 4, 2, 2, 2), (5, 5, 4, 4, 2), (5, 4, 4, 4, 3), (11, 1, 1, 1, 1, 5), (7, 5, 1, 1, 1, 5),
                      (3, 3, 3, 3, 3, 5), (20,), (16, 4), (8, 4, 4, 4), (6, 6, 4, 4), (5, 5, 5, 5), (14, 2, 2, 1, 1), (4, 4, 4, 4, 3, 1), (10, 10)]
STRUCT7 = [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (20,), (4, 4, 2, 2, 2, 2, 2, 2), (14, 1, 1, 1, 1, 1, 1), (12, 3, 1, 1, 1, 1, 1), (7, 1, 1, 1, 1, 1, 1, 7), (16, 4), (18, 2), (3, 3, 3, 3, 3, 3, 2), (10, 2, 2, 2, 2, 2)]
def place(sizes, p, units, forced=None):
    res = {}; cap = list(sizes[:p]) + [0] * (p - len(sizes[:p]))
    order = units[:]; rng.shuffle(order)
    if forced:
        for u, c in forced:
            for b in u: res[b] = c
            cap[c] -= len(u); order.remove(u)
    for u in order:
        cands = [c for c in range(p) if cap[c] >= len(u)]
        if not cands:
            if len(u) == 2 and rng.random() < 0.9:
                c1 = [c for c in range(p) if cap[c] >= 1]
                if len(c1) >= 2:
                    a, b_ = rng.sample(c1, 2); res[u[0]] = a; res[u[1]] = b_; cap[a] -= 1; cap[b_] -= 1; continue
            c = rng.randrange(p)
        else: c = rng.choice(cands)
        for b in u: res[b] = c
        cap[c] -= len(u)
    return res
def build():
    pairs = rng.random() < 0.6
    k3 = rng.choice([2, 3, 3, 4, 4]); j0 = 1 if rng.random() < 0.85 or k3 < 4 else 2
    if MODE == 'lev2': k3 = 4; j0 = 2          # after the reports: every multiset with split level 2
    if MODE == 'p11': k3 = rng.choice([2, 3]); j0 = 1
    n3 = 3 ** k3; base = 3 ** (j0 - 1)
    tc = tree3(16, j0, k3, pairs, top=True)
    r3 = [base * 3 * x % n3 for x in tc]
    for t in (1, 2):
        if pairs or rng.random() < 0.6: lo = rng.randrange(n3); r3 += [(base * t + base * 3 * lo) % n3] * 2
        else: r3 += [(base * t + base * 3 * rng.randrange(n3)) % n3 for _ in range(2)]
    if pairs:
        srt = sorted(range(16), key=lambda b: r3[b]); units = [srt[i:i + 2] for i in range(0, 16, 2)]
        if any(r3[u[0]] != r3[u[1]] for u in units): units = [[b] for b in range(16)]
        units += [[16, 17], [18, 19]]
    else:
        units = [[b] for b in range(20)]
        if rng.random() < 0.5: units = [[b] for b in range(16)] + [[16, 17], [18, 19]]
    mods = [n3]; res = [r3]
    r = rng.random(); lev5 = 1 if rng.random() < 0.8 else 2; q5 = 5 ** lev5
    if r < 0.95:
        s = rng.choice(STRUCT5[:5]) if rng.random() < 0.7 else rng.choice(STRUCT5)
        if MODE == 'rec': s = STRUCT5[0] if rng.random() < 0.8 else STRUCT5[1]
        forced = None; how = rng.random(); UP = [u for u in units if 16 in u or 17 in u]; UQ = [u for u in units if 18 in u or 19 in u]
        if len(UP) == 1 and len(UQ) == 1 and len(s) <= 5:
            big = [c for c in range(len(s)) if s[c] >= 4]; two = [c for c in range(len(s)) if s[c] == 2]
            if how < 0.35 and big: c = rng.choice(big); forced = [(UP[0], c), (UQ[0], c)]
            elif how < 0.6 and len(big) >= 2: a, b_ = rng.sample(big, 2); forced = [(UP[0], a), (UQ[0], b_)]
            elif how < 0.7 and two and big: forced = [(UP[0], rng.choice(two)), (UQ[0], rng.choice(big))]
        d = place(list(s), 5, units, forced)
        if forced is None and rng.random() < 0.4 and 2 <= len(s) <= 5:
            cc = rng.sample(range(len(s)), 2)
            if rng.random() < 0.6: d[16], d[17], d[18], d[19] = cc[0], cc[1], cc[0], cc[1]
            else: d[16], d[17] = cc[0], cc[1]
            cnt = Counter(d.values()); want = {c: s[c] for c in range(len(s))}
            for _ in range(8):
                over = [c for c in want if cnt[c] > want[c]]; under = [c for c in want if cnt[c] < want[c]]
                if not over or not under: break
                mv = [b for b in range(16) if d[b] == over[0]]
                if not mv: break
                b = rng.choice(mv); d[b] = under[0]; cnt = Counter(d.values())
        r5 = [d[b] for b in range(20)]
        if lev5 == 2:
            if rng.random() < 0.5: r5 = [5 * x + 1 for x in r5]
            else:
                dig = {}
                for c in set(r5):
                    mem = [b for b in range(20) if r5[b] == c]; h = rng.random()
                    for t, b in enumerate(mem): dig[b] = 0 if h < 0.4 else (t % 5 if h < 0.7 else (t // 2) % 5)
                r5 = [r5[b] + 5 * dig[b] for b in range(20)]
        mods.append(q5); res.append(r5)
    r = rng.random()
    if r < 0.8 and not (lev5 == 2 and k3 == 4):
        s = rng.choice(STRUCT7[:3]) if rng.random() < 0.65 else rng.choice(STRUCT7)
        if MODE == 'rec': s = STRUCT7[0]
        d = place(list(s), 7, units); mods.append(7); res.append([d[b] for b in range(20)])
    if MODE == 'p11':
        q = rng.choice([11, 13]); h = rng.random(); idx = rng.sample(range(20), 20); rq = [rng.randrange(q) for _ in range(20)]
        if h < 0.6:
            big = rng.choice([6, 8]) if q == 11 else 6; ns = 10 if q == 11 else 12
            for t, b in enumerate(idx): rq[b] = 0 if t < big else (t - big + 1 if t < big + ns else rng.randrange(1, 3))
        elif h < 0.85: rq = [rng.randrange(3) for _ in range(20)]
        mods.append(q); res.append(rq)
    for i in range(1, len(mods)):
        if rng.random() < 0.1: res[i][rng.randrange(20)] = rng.randrange(mods[i])
    n = 1
    for q in mods: n *= q
    B = []
    for b in range(20):
        x = 0
        for rr, q in zip(res, mods):
            m = n // q; x += rr[b] * m * pow(m, -1, q)
        B.append(x % n)
    return n, B
t0 = time.time(); cnt = 0; mx = Counter(); NV = Counter(); bestsplit = {}; bestB = None
while time.time() - t0 < secs:
    n, B = build()
    o = rows1622.pieces(B, n)
    if o is None: NV['not of the row (builder)'] += 1; continue
    cnt += 1; j = o['j0']; q3 = 3 ** j
    C = B[:16]; P = B[16:18]; Q = B[18:]
    nA, exA = exc_of(C + P, n); nA2, exA2 = exc_of(C + Q, n)
    NV['divisors 3^j e with 0 < j < j0 counted (Lemma T, first case, asserted)'] += o['skipped divisors counted']
    NV['largest |Z(C)| met'] = max(NV['largest |Z(C)| met'], o['ZC'])
    if o['splitC'] == (10, 4, 2) and not o['live5C']: NV["Remark W20'': C of 3-split (10,4,2) without a live level of 5: multisets"] += 1; NV["Remark W20'': largest |Z(C)| met (at most 2160)"] = max(NV["Remark W20'': largest |Z(C)| met (at most 2160)"], o['ZC'])
    if 'levels of the sixes' in o: NV["Remark W20''': (6,6,4) with X_W = 2208 and s_C = 0: multisets"] += 1
    # Remark I20' (the second referee's E4): |S| > 518 only if A and A' are both one full group (4,4,4,4,2) at a level of 5
    if o['S'] > 518:
        sa, sb = rows1622.struct5(C + P, n), rows1622.struct5(C + Q, n); NV["Remark I20': multisets with S > 518"] += 1
        assert sa is not None and sb is not None and sa[1] == (4, 4, 4, 4, 2) and sb[1] == (4, 4, 4, 4, 2) and sa[0] == sb[0], ("Remark I20'", B, n, o)
        s5b = rows1622.struct5(B, n); assert s5b is not None and s5b[1] in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (5, 5, 4, 4, 2), (5, 4, 4, 4, 3)), ("Remark I20', the sizes of B", B, n, o)
    assert nA == o['nA'] and nA2 == o['nA2']
    assert o['S'] <= nA + exA and o['S'] <= nA2 + exA2 and o['injS'][0] >= o['S'] - exA and o['injS'][1] >= o['S'] - exA2 and exA <= 34 and exA2 <= 34 and o['S'] <= 544, ('(7)', B, n, o, exA, exA2)
    for A_, ex_ in ((C + P, exA), (C + Q, exA2)):
        s5 = rows1622.struct5(A_, n)
        if s5 is not None and all(x % 2 == 0 and x <= 8 for x in s5[1]): assert ex_ == 0, ('(7) U18h', B, n, o); NV['(7) U18h: A or A\' one full group of even sizes at most 8'] += 1
    if exA or exA2: NV['(7) Exc not empty for A or A\''] += 1
    if o['injS'] != (o['S'], o['S']): NV['(7) eta or eta\' not injective on S'] += 1
    s5 = o['s5']
    if s5 is not None and s5[1] in H8:
        assert o['NP'] <= H8[s5[1]], ('(8)', B, n, o); NV['(8) one full group %s' % (s5[1],)] += 1
        key = '(8) largest NP met, %s' % (s5[1],); NV[key] = max(NV[key], o['NP'])
    if s5 is not None and s5[1] == (4, 4, 4, 4, 4):
        q5 = 5 ** s5[0]; cls = set(b % q5 for b in C)
        if o['sC'] > 0: assert len(cls) == 5 and o['S'] <= 68, ('(9)', B, n, o); NV['(9) sC > 0 under (4,4,4,4,4)'] += 1
        if len(set(b % q5 for b in Q)) == 2: assert nA <= 32, ('(9) V', B, n, o); NV['(9) a pair over two classes'] += 1; NV['(9) largest N\'(A) met there'] = max(NV['(9) largest N\'(A) met there'], nA)
        if len(set(b % q5 for b in P)) == 2: assert nA2 <= 32, ('(9) V', B, n, o); NV['(9) largest N\'(A) met there'] = max(NV['(9) largest N\'(A) met there'], nA2)
        NV['under (4,4,4,4,4): multisets'] += 1; NV['under (4,4,4,4,4): largest BAD'] = max(NV['under (4,4,4,4,4): largest BAD'], o['BAD'])
        if len(cls) == 5:
            NV['under (4,4,4,4,4), C meets all five: largest S'] = max(NV['under (4,4,4,4,4), C meets all five: largest S'], o['S']); NV['(9) C meets all five classes: multisets'] += 1
            assert o['S'] <= 32, ('(9) Remark H20 prime (gamma) with the first referee s parenthesis: 32 whenever C meets all five classes', B, n, o); NV['(9) a pair over two classes, C meets all five: largest S met (at most 32)'] = max(NV['(9) a pair over two classes, C meets all five: largest S met (at most 32)'], o['S'] if (len(set(b % q5 for b in P)) == 2 or len(set(b % q5 for b in Q)) == 2) else 0)
            if len(set(b % q5 for b in P)) == 1 and len(set(b % q5 for b in Q)) == 1:
                assert o['S'] <= 32, ('(9) Lemma H20 (b), after the reports: 32', B, n, o); NV['(9) each pair inside a class, C meets all five: multisets'] += 1
                NV['(9) largest S met there (at most 32)'] = max(NV['(9) largest S met there (at most 32)'], o['S'])
        assert 4 * o['sC'] + o['S'] <= 544 and o['NP'] <= 2178 and o['BAD'] <= 34434, ('(9) Lemma H20 (c), Theorem R20 (ii)', B, n, o)
    else:
        NV['outside (4,4,4,4,4): largest NP'] = max(NV['outside (4,4,4,4,4): largest NP'], o['NP']); NV['outside (4,4,4,4,4): largest 4 sC + S + NP'] = max(NV['outside (4,4,4,4,4): largest 4 sC + S + NP'], 4 * o['sC'] + o['S'] + o['NP'])
        NV['outside (4,4,4,4,4): largest BAD'] = max(NV['outside (4,4,4,4,4): largest BAD'], o['BAD'])
    if s5 is None or s5[1] not in H8:
        NV['outside the five lists (Hypothesis H): multisets'] += 1
        NV['outside the five lists (Hypothesis H): largest NP'] = max(NV['outside the five lists (Hypothesis H): largest NP'], o['NP'])
        NV['outside the five lists (Hypothesis H): largest 4 sC + S + NP'] = max(NV['outside the five lists (Hypothesis H): largest 4 sC + S + NP'], 4 * o['sC'] + o['S'] + o['NP'])
        NV['outside the five lists (Hypothesis H): largest BAD'] = max(NV['outside the five lists (Hypothesis H): largest BAD'], o['BAD'])
    for k in ('S', 'W', 'NP', 'BAD', 'XW', 'sC', 'nA', 'S1'): mx[k] = max(mx[k], o[k])
    mx['4sC+S+NP'] = max(mx['4sC+S+NP'], 4 * o['sC'] + o['S'] + o['NP'])
    sp = o['splitC']; bestsplit[sp] = max(bestsplit.get(sp, (0, 0, 0)), (o['XW'], o['BAD'], o['sC']))
    NV['split level %d' % j] += 1
    if o['sC'] > 0: NV['sC > 0'] += 1
    if o['BAD'] == 34434: NV['BAD = 34434'] += 1; bestB = (n, B)
    if o['XW'] == 2208 + o['sC']: NV['XW = 2208 + sC'] += 1
print('seed %d mode %s: %d multisets with the 3-split (16,2,2), %.0f seconds; all assertions passed' % (seed, MODE, cnt, time.time() - t0))
print('largest values met: %s' % dict(mx))
print('numbers of multisets to which each assertion applied, and largest values met: %s' % dict(sorted(NV.items())))
print('by the 3-split of C: largest (XW, BAD, sC) met: %s' % sorted(bestsplit.items(), key=lambda kv: -kv[1][0]))
print('a multiset with 34434: %s' % (bestB,))
