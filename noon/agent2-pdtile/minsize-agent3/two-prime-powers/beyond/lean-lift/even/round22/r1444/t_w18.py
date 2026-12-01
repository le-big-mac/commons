"""R1444: Lemma W18 (2) and Lemma W7 on multisets of eighteen elements on moduli prime to 3, by exact counts over all
signings (lib22.bad_sets), for ALL 3060 positions of the marked four elements Y.
ASSERTED for every multiset A (N' = bad at some d > 1, outside F_0; P5 = bad at a power of 5 other than 1, outside F_0;
M7 = bad at some 5^a 7^b with b >= 1, outside F_0 and outside P5 (a subset of N_7 minus F_0)):
  W(A, Y) <= 2400 for every Y;
  if A is one full group at a level of 5 with sizes (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2):
     the weight of the signings with five equal sums (not 0) is, at its largest over Y, EQUAL to 2048, 2208, 2070, 2080, 1944,
     the other signings of N' number at most 32 (64 for (10,2,2,2,2)), and W(A, Y) <= that number + 192 (+ 384);
  otherwise |P5| <= 256; if |P5| > 140: |N'| <= 288 and W <= 1728; if |P5| <= 140: W <= 2304;
  Lemma W7: if |M7| > 210 then P5 is empty and A has modulo some 5^k the class sizes (14,1,1,1,1) or (9,6,1,1,1);
  side check, not used by my proofs (R16a's Fact E18+ and Lemma U18 (I)): a signing of P5 has sum +-10; a signing of N' bad at some e prime to 5
     has sum in {+-14, +-4, +-18, +-6}.
usage: t_w18.py SEED SECONDS KIND     KIND: built | rand | seven | all"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib22
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
CAP = {(4, 4, 4, 4, 2): 2048, (6, 4, 4, 2, 2): 2208, (6, 6, 2, 2, 2): 2070, (8, 4, 2, 2, 2): 2080, (10, 2, 2, 2, 2): 1944}
YS = np.array(list(itertools.combinations(range(18), 4)))
WTAB = np.zeros(9, dtype=np.int64); WTAB[[0, 2, 4, 6, 8]] = [1, 4, 6, 4, 1]      # index tau + 4
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def Wall(rows):
    """for a matrix of signings (rows) the vector over all Y of the sum of the weights"""
    if len(rows) == 0: return np.zeros(len(YS), dtype=np.int64)
    R = np.concatenate([rows, -rows]).astype(np.int64)                      # both signs: the sets are closed under negation and stored by halves
    out = np.zeros(len(YS), dtype=np.int64)
    for s in range(0, len(R), 512):
        t = R[s:s + 512][:, YS].sum(axis=2); out += WTAB[t + 4].sum(axis=0)
    return out
S5 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2), (4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (14, 1, 1, 1, 1), (9, 6, 1, 1, 1), (8, 4, 4, 2), (4, 4, 4, 2, 2, 1, 1), (5, 5, 4, 2, 2), (3, 3, 3, 3, 3, 3), (9, 3, 3, 3), (5, 5, 5, 3)]
S7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2, 2), (7, 4, 3, 1, 1, 1, 1), (7, 6, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (8, 5, 1, 1, 1, 1, 1), (5, 5, 4, 1, 1, 1, 1), (3, 3, 2, 2, 2, 2, 2, 2), (5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (18,)]
def lab(shape, q):
    """residues: shape with at most q parts -> one group; more parts -> the first q parts one full group, the rest in another class modulo q (needs q^2)"""
    out = []
    for c, s in enumerate(shape): out += [c] * s
    return out
def built():
    n5 = rng.choice([5, 5, 25]); n7 = rng.choice([7, 7, 49]); extra = rng.choice([1, 1, 1, 11, 13])
    s5 = rng.choice(S5); s7 = rng.choice(S7)
    def res(shape, q, qq):
        out = []
        for c, s in enumerate(shape):
            for _ in range(s):
                if qq == q: out.append(c % q)
                elif c < q: out.append(q * c)                         # the full group: one class modulo q, the classes c modulo q^2
                else: out.append(1 + (c - q) % (q - 1))                # the other elements: other classes modulo q
        return out
    l5 = res(s5, 5, n5); l7 = res(s7, 7, n7)
    if kind == 'seven' or rng.random() < 0.35:
        # couple the two structures as Lemma W7's extremal cases: the single elements of 7 congruent modulo 5
        order = sorted(range(18), key=lambda k: l7[k]); l7 = [l7[k] for k in order]
    else:
        rng.shuffle(l7)
    A = []
    for k in range(18):
        r = [(n5, l5[k] % n5), (n7, l7[k] % n7)]
        if extra > 1: r.append((extra, rng.choice([0, 0, 0, 1, 2]) if rng.random() < 0.8 else rng.randrange(extra)))
        A.append(crt(r))
    for _ in range(rng.choice([0, 0, 1, 2])):
        A[rng.randrange(18)] = rng.randrange(n5 * n7 * extra)
    return n5 * n7 * extra, A
def rand():
    n = rng.choice([35, 35, 175, 245, 385, 455, 55, 65, 77, 1225]); qs = [q for p, q in lib22.ppfac(n)]
    pal = {q: rng.sample(range(q), rng.randint(2, min(q, 7))) for q in qs}; A = []
    while len(A) < 18:
        x = crt([(q, rng.choice(pal[q])) for q in qs]); t = min(18 - len(A), rng.choice([1, 2, 2, 2, 4])); A += [x] * t
    return n, A
W7CASES = [  # (labels modulo 7, labels modulo 5), element by element: the structures of Lemma W7 and three with 210 or 200
    ([0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 8 + [1, 2, 3, 4] + [0] * 6),              # (12,1^6) at 7, (14,1,1,1,1) at 5
    ([0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 9 + [2, 3, 4] + [1] * 6),                 # (12,1^6) at 7, (9,6,1,1,1) at 5
    ([0] * 9 + [1] * 4 + [2, 3, 4, 5, 6], [0] * 9 + [1, 2, 3, 4] + [0] * 5),        # (9,4,1^5) at 7, (14,1,1,1,1) at 5
    ([0] * 10 + [1] * 3 + [2, 3, 4, 5, 6], [0] * 6 + [1, 2, 3, 4] + [0] * 3 + [0] * 5),   # (10,3,1^5): 210
    ([0] * 7 + [1] * 6 + [2, 3, 4, 5, 6], [0] * 7 + [0, 0, 1, 2, 3, 4] + [0] * 5),  # (7,6,1^5): 210
    ([0] * 8 + [1] * 5 + [2, 3, 4, 5, 6], [0] * 4 + [1, 2, 3, 4] + [0] * 5 + [0] * 5)]    # (8,5,1^5): 200
def w7():
    l7, l5 = rng.choice(W7CASES); extra = rng.choice([1, 1, 5, 7, 11]); n = 35 * extra; A = []
    for k in range(18):
        r = [(5, l5[k]), (7, l7[k])]
        if extra == 5: r[0] = (25, l5[k] + 5 * rng.choice([0, 0, 0, 1]))
        if extra == 7: r[1] = (49, l7[k] + 7 * rng.choice([0, 0, 0, 1]))
        if extra == 11: r.append((11, rng.choice([0, 0, 0, 1])))
        A.append(crt(r))
    if rng.random() < 0.4: A[rng.randrange(18)] = rng.randrange(n)
    return n, A
t0 = time.time(); cnt = Counter(); top = {}; k = 0; cases = Counter()
def note(key, val, n, A, info):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(A), info)
while time.time() - t0 < secs:
    fam = {'all': ['built', 'rand', 'w7'][k % 3], 'seven': 'built'}.get(kind, kind); k += 1
    n, A = {'built': built, 'rand': rand, 'w7': w7}[fam]()
    bs = lib22.bad_sets(A, n); H = lib22.half_signs(18); F0 = bs[1]
    Np = np.zeros_like(F0); P5 = Np.copy(); M7 = Np.copy(); E15 = Np.copy()
    for d, a in bs.items():
        if d == 1: continue
        Np |= a
        d5 = d
        while d5 % 5 == 0: d5 //= 5
        if d5 == 1: P5 |= a
        d7 = d5
        while d7 % 7 == 0: d7 //= 7
        if d7 == 1 and d5 > 1: M7 |= a
        if d % 5: E15 |= a
    Np &= ~F0; P5 &= ~F0; M7 &= ~F0 & ~P5; E15 &= ~F0
    nN, n5, n7 = 2 * int(Np.sum()), 2 * int(P5.sum()), 2 * int(M7.sum())
    sums = H.sum(axis=1, dtype=np.int64)
    assert set(np.abs(sums[P5]).tolist()) <= {10}, ('U18 (I)', n, A)
    assert set(np.abs(sums[E15]).tolist()) <= {14, 4, 18, 6}, ('E18+', n, A)
    W = Wall(H[Np]); wmax = int(W.max()); assert wmax <= 2400, ('W18 (2)', n, A, wmax)
    g = lib22.group5(A, n); info = {'N': nN, 'P5': n5, 'M7': n7, 'five': g[1] if g else None, 'mod7': lib22.classes(A, 7) if n % 7 == 0 else None}
    if g and g[1] in CAP:
        i = g[0]; pure = bs[5 ** i] & ~F0; w5 = int(Wall(H[pure]).max()); other = nN - 2 * int(pure.sum())
        assert w5 == CAP[g[1]], ('W_5', n, A, w5); assert other <= (64 if g[1] == (10, 2, 2, 2, 2) else 32), ('N18 (b)', n, A, other)
        assert wmax <= CAP[g[1]] + (384 if g[1] == (10, 2, 2, 2, 2) else 192), ('W18 heavy', n, A, wmax)
        cases['heavy %s' % (g[1],)] += 1; note('W under %s' % (g[1],), wmax, n, A, info)
    else:
        assert n5 <= 256, ('C18 (5)', n, A, n5)
        if n5 > 140: assert nN <= 288 and wmax <= 1728, ('N18 (d)', n, A, nN, wmax); cases['140 < P5 <= 256'] += 1; note('W with 140 < |P5| <= 256', wmax, n, A, info)
        else: assert wmax <= 2304 and nN <= 384, ('W18 low', n, A, wmax, nN); cases['P5 <= 140'] += 1; note('W with |P5| <= 140', wmax, n, A, info)
        note('|N\'| outside the five structures', nN, n, A, info)
    if n7 > 210:
        ok = False; q = 5
        while n % q == 0:
            if lib22.classes(A, q) in ((14, 1, 1, 1, 1), (9, 6, 1, 1, 1)) and len(set(a % (q // 5) for a in A)) == 1: ok = True
            q *= 5
        assert n5 == 0 and ok, ('W7', n, A, n7, n5); cases['M7 > 210'] += 1
        ok7 = False; q = 7
        while n % q == 0:
            if lib22.classes(A, q) in ((12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1)) and len(set(a % (q // 7) for a in A)) == 1: ok7 = True
            q *= 7
        assert ok7 and n7 <= 252, ('C18+', n, A, n7)
    note('|M7|', n7, n, A, info); note('|M7| + |P5|', n7 + n5, n, A, info); note('W', wmax, n, A, info); cnt[fam] += 1
print('seed %d kind %s: %s multisets of eighteen elements in %.0f seconds; by case: %s; no assertion failed' % (seed, kind, dict(cnt), time.time() - t0, dict(cases)))
for key in sorted(top): print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
