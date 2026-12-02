"""N24, after the referees' reports: random tests of what referee n24b drew (written out as Fact P24, Propositions T24 and P24) and of
referee n24a's offer (a).   usage: after2.py MODE SECONDS SEED q1,q2,...
MODE = P : Fact P24: multisets of 14, 16, 18 elements on a modulus prime to 105: every bad signing has sum 0;
MODE = T : Proposition T24: multisets of 14 and of 16 elements on a modulus with 5: the signings outside sum 0 that are bad at some
           5^k m with k a LIVE level of 5 and m prime to 5 are at most 32 and 128;
MODE = S : heavy multisets of twenty-four elements with a class of 12, 14 or 16 at 5 and a full group of 7 from the top lists, the
           elements laid in pairs so that signings bad at 5 e'' (and not at 5) exist: the numbers of Lemma N24 (b) as they stand now;
           Proposition P24 (i): under the three lists of 7 with even classes of at most six every such signing is bad at a divisor
           prime to 5; t'' as a bound otherwise; Proposition A24' (referee n24a's (a)): (a) <= 1688 for (8,6,2^5)."""
import sys, time, random
import numpy as np
import cnt24, tab24
from build24 import build
MODE = sys.argv[1]; SEC = float(sys.argv[2]); SEED = int(sys.argv[3]); MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
def prime_of(q):
    for p in (5, 7, 11, 13, 17, 19, 23):
        if q % p == 0: return p
def struct(m, q):
    """residues modulo q (a prime power) for m elements: a big class and single elements, or lists of small classes, or few classes; split again for a square"""
    p = prime_of(q); u = rng.random()
    if u < 0.4 and m - (p - 1) >= 1:
        sizes = [m - (p - 1)] + [1] * (p - 1)
        for _ in range(rng.choice((0, 0, 1, 2, 3))):
            if sizes[0] > 1: sizes[0] -= 1; sizes[rng.randrange(1, p)] += 1
    elif u < 0.75:
        k = min(p, rng.choice((5, 7, p))); sizes = [1] * k
        for _ in range(m - k): sizes[rng.randrange(k)] += 1
        if rng.random() < 0.6: sizes = [2 * (s // 2) for s in sizes]; sizes[0] += m - sum(sizes)
    else:
        k = rng.randint(1, min(p, 4)); sizes = [1] * k
        for _ in range(m - k): sizes[rng.randrange(k)] += 1
    cls = rng.sample(range(p), len(sizes)); l = []
    for c, s in zip(cls, sizes): l += [c] * s
    if rng.random() < 0.6: rng.shuffle(l)
    mm = p
    while mm < q:
        dig = {}; new = []
        for r in l:
            if r not in dig: dig[r] = rng.sample(range(p), rng.choice((1, 1, 2, p)))
            new.append(r + mm * (dig[r].pop() if len(dig[r]) == p or (len(dig[r]) > 1 and rng.random() < 0.3) else dig[r][0]) if dig[r] else r)
        l = new; mm *= p
    return l
t0 = time.time(); k = 0
if MODE == 'P':
    withbad = 0; by = {14: 0, 16: 0, 18: 0}
    while time.time() - t0 < SEC:
        m = rng.choice((14, 16, 18)); B, _n = build([struct(m, q) for q in MODS], MODS); bs = cnt24.bad_sets(B, n); anyb = False
        for d in bs:
            if d > 1:
                assert not (bs[d] & ~bs[1]).any(), ('Fact P', d, B); anyb = anyb or bs[d].any()
        k += 1; by[m] += 1; withbad += anyb
    print('Fact P24, modulus %d, seed %d, %.0f s: %d multisets (%d of fourteen, %d of sixteen, %d of eighteen elements); asserted for each: every signing bad at a divisor above 1 has sum 0; no assertion failed; %d multisets had a signing bad at a divisor above 1' % (n, SEED, time.time() - t0, k, by[14], by[16], by[18], withbad))
elif MODE == 'T':
    mx = {14: 0, 16: 0}; mxall = {14: 0, 16: 0}; live = {14: 0, 16: 0}; cnt = {14: 0, 16: 0}; BEST5 = {14: [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (10, 1, 1, 1, 1), (5, 5, 2, 1, 1)], 16: [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (12, 1, 1, 1, 1), (8, 2, 2, 2, 2)]}
    a5 = max(e for e in range(1, 6) if n % 5 ** e == 0)
    while time.time() - t0 < SEC:
        m = rng.choice((14, 16)); lists = []
        for q in MODS:
            if q % 5 == 0 and rng.random() < 0.6:
                s = rng.choice(BEST5[m]); cls = rng.sample(range(5), 5); l = []
                for c, u in zip(cls, s): l += [c] * u
                rng.shuffle(l)
                if q > 5:
                    lv = rng.random() < 0.5; l = [r + 5 * (rng.randrange(5) if not lv else 0) for r in l] if rng.random() < 0.5 else [5 * r for r in l]
                    l = [x % q for x in l]
                lists.append(l)
            else: lists.append(struct(m, q))
        B, _n = build(lists, MODS); lv5 = cnt24.live_levels(B, 5, a5); bs = cnt24.bad_sets(B, n); S = np.zeros_like(bs[1]); ALL = np.zeros_like(bs[1])
        for d in bs:
            if d == 1: continue
            ALL |= bs[d]; e = 0; dd = d
            while dd % 5 == 0: dd //= 5; e += 1
            if e in lv5: S |= bs[d]
        v = 2 * int((S & ~bs[1]).sum()); assert v <= {14: 32, 16: 128}[m], ('Proposition T24', m, v, B)
        k += 1; cnt[m] += 1; live[m] += bool(lv5); mx[m] = max(mx[m], v); mxall[m] = max(mxall[m], 2 * int((ALL & ~bs[1]).sum()))
    print('Proposition T24, modulus %d, seed %d, %.0f s: %d multisets of fourteen elements (%d with a live level of 5) and %d of sixteen (%d); asserted for each: the signings outside sum 0 that are bad at some 5^k m with k a live level of 5 are at most 32 (fourteen), 128 (sixteen); no assertion failed; the largest numbers met: %d and %d (the largest |N′| met: %d and %d)' % (n, SEED, time.time() - t0, cnt[14], live[14], cnt[16], live[16], mx[14], mx[16], mxall[14], mxall[16]))
else:
    L5 = [(12, 4, 4, 2, 2), (12, 6, 2, 2, 2), (14, 4, 2, 2, 2), (16, 2, 2, 2, 2)]
    L7 = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)]
    STEP1 = L7[:3]; only5 = n % 25 != 0
    mxN = {}; mxT = {}; withT = {}; cntL = {}; step1 = 0; step1T = 0; c86 = 0; mx86 = 0
    while time.time() - t0 < SEC:
        s5 = rng.choice(L5); s7 = rng.choice(L7); c5 = rng.sample(range(5), 5); l5 = []
        for c, u in zip(c5, s5): l5 += [c] * u                       # elements 0..: the big class D first, then the others; the last class is a class of two (Q)
        idx = list(range(24)); D = idx[:s5[0]]; Qc = idx[22:]; rest = idx[s5[0]:22]
        rng.shuffle(D)
        if rng.random() < 0.3: rng.shuffle(rest)
        pairs = [tuple(D[j:j + 2]) for j in range(0, len(D), 2)] + [tuple(Qc)] + [tuple(rest[j:j + 2]) for j in range(0, len(rest), 2)]
        nd = len(D) // 2 + 1; front = pairs[:nd]; back = pairs[nd:]; rng.shuffle(back)
        slots = []
        for c, u in zip(rng.sample(range(7), 7), s7): slots += [c] * (u // 2)
        if rng.random() < 0.7:                                           # the pairs of D and Q into different classes modulo 7 as far as they go
            order = []; left = list(slots)
            for c in dict.fromkeys(slots):
                order.append(c); left.remove(c)
            rng.shuffle(order); rng.shuffle(left); slots = order + left
        else: rng.shuffle(slots)
        l7 = [0] * 24
        for pr, c in zip(front + back, slots):
            for t in pr: l7[t] = c
        lists = []
        for q in MODS:
            if q == 5: lists.append(l5)
            elif q == 7: lists.append(l7)
            elif q == 11 and rng.random() < 0.5:
                cl = rng.sample(range(11), 11); l = [cl[0]] * 4
                for c in cl[1:]: l += [c] * 2
                rng.shuffle(l); lists.append(l)
            else: lists.append(struct(24, q))
        B, _n = build(lists, MODS); bs = cnt24.bad_sets(B, n); F0 = bs[1]; P = np.zeros_like(F0); A = np.zeros_like(F0); X = np.zeros_like(F0)
        for d in bs:
            if d == 1: continue
            if d % 5: A |= bs[d]
            elif d == 5: P |= bs[d]
            else: X |= bs[d]
        npr = 2 * int(((P | A | X) & ~F0).sum()); pure = 2 * int((P & ~F0).sum()); a = 2 * int((A & ~F0).sum()); p, t, t2 = tab24.HEAVYNUM[s5]
        Tc = X & ~F0 & ~P; tc = 2 * int(Tc.sum()); out = 2 * int((Tc & ~A).sum())
        assert pure == p and npr <= tab24.heavy_number(s5) and a <= 2056, ('number', s5, s7, npr, B)
        assert out <= t2, ('t″', s5, s7, out, B)
        if s7 in STEP1:
            step1 += 1; step1T += tc > 0; assert out == 0, ('Proposition P24 (i)', s5, s7, B)
        if s7 == (8, 6, 2, 2, 2, 2, 2):
            c86 += 1; mx86 = max(mx86, a); assert a <= 1688, ('(8,6,2^5)', a, B)
        k += 1; cntL[s5] = cntL.get(s5, 0) + 1; mxN[s5] = max(mxN.get(s5, 0), npr); mxT[s5] = max(mxT.get(s5, 0), out); withT[s5] = withT.get(s5, 0) + (out > 0)
    print('heavy with a class of 12, 14, 16, modulus %d, seed %d, %.0f s: %d multisets, each one full group of 7 with one of the seven lists from the top, laid in pairs; asserted for each: five equal sums exactly p; |N′| at most the number of Lemma N24 (b) as it stands now (28552, 27096, 27808, 27240); the signings bad at some 5 e″ (e″ > 1), not at 5 and at no divisor prime to 5 are at most t″ (32, 30, 192, 256), and there is none under (4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2) (%d multisets, %d of them with a signing bad at some 5 e″ and not at 5); (a) at most 1688 under (8,6,2^5) (%d multisets, largest (a) %d); no assertion failed' % (n, SEED, time.time() - t0, k, step1, step1T, c86, mx86))
    print('   by list at 5: multisets, largest |N′| (the number), multisets with such signings outside A(B), their largest number (t″): ' + '; '.join('%s: %d, %d (%d), %d, %d (%d)' % (tab24.short(s), cntL.get(s, 0), mxN.get(s, 0), tab24.heavy_number(s), withT.get(s, 0), mxT.get(s, 0), tab24.HEAVYNUM[s][2]) for s in L5))
