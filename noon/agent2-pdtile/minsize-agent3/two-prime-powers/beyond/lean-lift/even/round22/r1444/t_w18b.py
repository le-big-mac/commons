"""R1444, after the reports: Lemma W7+ (more than 180 signings at 7 leave none at 5) and Remark E2 (the signings of N'(A) outside Pure_i(A)
weigh at most 138) on multisets of eighteen elements on moduli prime to 3, exact counts, ALL 3060 positions of Y.
N_7(A) is taken from its DEFINITION: bad at some 5^a 7^b, b >= 1, with level b of 7 live for A and, if a >= 1, level a of 5 live for A.
ASSERTED for every multiset: W(A, Y) <= 2346 for every Y;
  if |N_7 minus F_0| > 180: no signing outside F_0 at a power of 5, and for some k: A in one class modulo 5^(k-1), exactly five classes
     modulo 5^k, one of them of exactly one element;
  if A is one full group at 5 with one of the five lists: the signings of N' outside Pure_i weigh at most 138 (330 for (10,2,2,2,2)) for every Y,
     and W <= 2186, 2346, 2208, 2218, 2274;
  otherwise: |P5| <= 256; |N'| <= 288 if |P5| > 168; |N'| <= 382 and W <= 2292 if |P5| <= 168 (the numbers WITHOUT Remark N18' (ii)).
usage: t_w18b.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib22
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
CAP = {(4, 4, 4, 4, 2): 2048, (6, 4, 4, 2, 2): 2208, (6, 6, 2, 2, 2): 2070, (8, 4, 2, 2, 2): 2080, (10, 2, 2, 2, 2): 1944}
YS = np.array(list(itertools.combinations(range(18), 4))); WTAB = np.zeros(9, dtype=np.int64); WTAB[[0, 2, 4, 6, 8]] = [1, 4, 6, 4, 1]
def Wall(rows):
    if len(rows) == 0: return np.zeros(len(YS), dtype=np.int64)
    R = np.concatenate([rows, -rows]).astype(np.int64); out = np.zeros(len(YS), dtype=np.int64)
    for s in range(0, len(R), 512): out += WTAB[R[s:s + 512][:, YS].sum(axis=2) + 4].sum(axis=0)
    return out
def live(A, p, i):
    cls = {}
    for a in A: cls.setdefault(a % p ** (i - 1), set()).add(a % p ** i)
    return any(len(s) == p for s in cls.values())
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
S = [1, 2, 3, 4, 5, 6]
W7P = [  # (name, labels modulo 7, labels modulo 5): the seven structures of 7 above 180, each with the structures of 5 that the proof finds
    ('12a', [0] * 12 + S, [0] * 8 + [1, 2, 3, 4] + [0] * 6), ('12b', [0] * 12 + S, [0] * 9 + [2, 3, 4] + [1] * 6),
    ('12c', [0] * 12 + S, [0] * 6 + [1] * 3 + [2, 3, 4] + [0] * 6), ('12d', [0] * 12 + S, [0] * 7 + [1] * 2 + [2, 3, 4] + [1] * 6),
    ('12e', [0] * 12 + S, [0] * 7 + [1] * 3 + [3, 4] + [2] * 6), ('12f', [0] * 12 + S, [0] * 4 + [1] * 5 + [2, 3, 4] + [0] * 6),
    ('12g', [0] * 12 + S, [0] * 5 + [1] * 5 + [3, 4] + [2] * 6),
    ('94', [0] * 9 + [1] * 4 + S[1:], [0] * 9 + [1, 2, 3, 4] + [0] * 5),
    ('103a', [0] * 10 + [1] * 3 + S[1:], [0] * 6 + [1, 2, 3, 4] + [0] * 3 + [0] * 5), ('103b', [0] * 10 + [1] * 3 + S[1:], [0] * 7 + [2, 3, 4] + [1] * 3 + [1] * 5),
    ('76a', [0] * 7 + [1] * 6 + S[1:], [0] * 7 + [0, 0, 1, 2, 3, 4] + [0] * 5), ('76b', [0] * 7 + [1] * 6 + S[1:], [1] * 7 + [0, 0, 0, 2, 3, 4] + [1] * 5),
    ('743', [0] * 7 + [1] * 4 + [2] * 3 + S[2:], [0] * 7 + [1, 2, 3, 4] + [0] * 3 + [0] * 4),
    ('85a', [0] * 8 + [1] * 5 + S[1:], [0] * 4 + [1, 2, 3, 4] + [0] * 5 + [0] * 5), ('85b', [0] * 8 + [1] * 5 + S[1:], [0] * 5 + [2, 3, 4] + [1] * 5 + [1] * 5),
    ('554', [0] * 5 + [1] * 5 + [2] * 4 + S[2:], [0] * 5 + [0] * 5 + [1, 2, 3, 4] + [0] * 4)]
for name, l7, l5 in W7P: assert len(l7) == 18 == len(l5), name
L5 = list(CAP); L7 = [(6, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 2), (4, 2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, 4), (5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (18,)]
def w7p():
    name, l7, l5 = rng.choice(W7P); extra = rng.choice([1, 1, 1, 5, 7, 11]); n = 35 * extra; A = []
    for k in range(18):
        r = [(5, l5[k]), (7, l7[k])]
        if extra == 5: r[0] = (25, l5[k] + 5 * rng.choice([0, 0, 0, 1]))
        if extra == 7: r[1] = (49, l7[k] + 7 * rng.choice([0, 0, 0, 1]))
        if extra == 11: r.append((11, rng.choice([0, 0, 0, 1])))
        A.append(crt(r))
    moved = rng.random() < 0.35
    if moved: A[rng.randrange(18)] = rng.randrange(n)
    return n, A, name + ('~' if moved or extra > 1 else '')
def heavy():
    s5 = rng.choice(L5); s7 = rng.choice(L7); l5 = [c for c, s in enumerate(s5) for _ in range(s)]; l7 = [c % 7 for c, s in enumerate(s7) for _ in range(s)]
    if rng.random() < 0.5: rng.shuffle(l7)                    # else: the largest class of 5 holds the largest class of 7
    extra = rng.choice([1, 1, 1, 11, 13]); n = 35 * extra
    A = [crt([(5, l5[k]), (7, l7[k])] + ([(extra, rng.choice([0, 0, 1, 2]))] if extra > 1 else [])) for k in range(18)]
    if rng.random() < 0.15: A[rng.randrange(18)] = rng.randrange(n)
    return n, A, 'heavy'
def rand():
    n = rng.choice([35, 35, 175, 245, 385, 455, 55, 65, 77, 1225]); qs = [q for p, q in lib22.ppfac(n)]
    pal = {q: rng.sample(range(q), rng.randint(2, min(q, 7))) for q in qs}; A = []
    while len(A) < 18:
        x = crt([(q, rng.choice(pal[q])) for q in qs]); t = min(18 - len(A), rng.choice([1, 2, 2, 2, 4])); A += [x] * t
    return n, A, 'rand'
t0 = time.time(); cnt = Counter(); top = {}; k = 0; big = Counter(); exact7 = {}
def note(key, val):
    if val > top.get(key, -1): top[key] = val
while time.time() - t0 < secs:
    n, A, fam = [w7p, heavy, rand][k % 3](); k += 1
    bs = lib22.bad_sets(A, n); H = lib22.half_signs(18); F0 = bs[1]
    Np = np.zeros_like(F0); P5 = Np.copy(); N7 = Np.copy()
    for d, a in bs.items():
        if d == 1: continue
        Np |= a; e5 = 0; d5 = d
        while d5 % 5 == 0: d5 //= 5; e5 += 1
        if d5 == 1: P5 |= a
        e7 = 0; d7 = d5
        while d7 % 7 == 0: d7 //= 7; e7 += 1
        if d7 == 1 and e7 >= 1 and live(A, 7, e7) and (e5 == 0 or live(A, 5, e5)): N7 |= a
    Np &= ~F0; P5 &= ~F0; N7 &= ~F0
    nN, n5, n7 = 2 * int(Np.sum()), 2 * int(P5.sum()), 2 * int(N7.sum())
    W = Wall(H[Np]); wmax = int(W.max()); assert wmax <= 2346, ('W', n, A, wmax)
    if fam[:2].isdigit() and not fam.endswith('~'): exact7[fam] = n7
    if n7 > 180:
        ok = False; q = 5
        while n % q == 0:
            c = Counter(a % q for a in A)
            if len(set(a % (q // 5) for a in A)) == 1 and len(c) == 5 and 1 in c.values(): ok = True
            q *= 5
        assert n5 == 0 and ok, ('W7+', n, A, n7, n5); big[n7] += 1; big['from %s' % fam.rstrip('~')[:3]] += 1
    g = lib22.group5(A, n)
    if g and g[1] in CAP:
        pure = bs[5 ** g[0]] & ~F0; other = int(Wall(H[Np & ~pure]).max()); lim = 330 if g[1] == (10, 2, 2, 2, 2) else 138
        assert other <= lim and wmax <= CAP[g[1]] + lim, ('E2', n, A, other, wmax)
        note('weight outside Pure under %s' % (g[1],), other); note('W under %s' % (g[1],), wmax); cnt['list %s' % (g[1],)] += 1
    else:
        assert n5 <= 256 and nN <= (288 if n5 > 168 else 382), ('c', n, A, n5, nN)
        if n5 <= 168: assert wmax <= 2292, ('c W', n, A, wmax)
        note('|N\'| outside the five lists', nN); note('W outside the five lists', wmax); cnt['other'] += 1
    note('|N_7 minus F_0|', n7); cnt[fam.rstrip('~')[:1].isdigit() and 'w7p' or fam] += 1
print('seed %d: %d multisets of eighteen elements in %.0f seconds: %s; no assertion failed' % (seed, k, time.time() - t0, dict(cnt)))
print('   multisets with more than 180 signings at 7 (N_7 by its definition), by the number and by the family: %s' % dict(sorted(big.items(), key=str)))
print('   the sixteen built structures, unmoved, on Z_35: |N_7 minus F_0| = %s' % dict(sorted(exact7.items())))
for key in sorted(top): print('   largest %s: %d' % (key, top[key]))
