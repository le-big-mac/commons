"""R1244, second row (8,8,4): test by exact counts over all 2^20 signings (fast20.bad_sets) and over all signings of the
sub-multisets A = X u X' (sixteen), U = X u Z, U' = X' u Z (twelve each).
ASSERTED for every multiset B with first split (8,8,4) (classes X, X', Z at the split level):
  (R0); |E| = 26656 and E inside II;
  for every signing of S': it is of case 1 (sigma(X) = sigma(X'): theta in N'(U), theta' in N'(U')), of case 2
  (sigma(X) differs from both others: eta in N'(A), theta in N'(U)) or of case 3 (else: eta in N'(A), theta' in N'(U'));
  the numbers n1 <= 32, n2 <= T_X, n3 <= T_X', with T_X = the number of pairs (eta, theta) that agree on X (T_X' alike);
  T_X <= min(4 |N'(A)|, |N'(U)| K_X), K_X the largest number of signings of N'(A) with one restriction to X; |N'(U)|, |N'(U')| <= 8;
  |N'(A)| <= 96 if N_5(A) is empty, <= |N_5(A)| + 8 if not;
  |S'| <= 800, and |S'| <= 656 if N_5(A) is not empty;
  |III outside F_0| <= 4896; |N'(B)| <= 2178, and <= 2076 unless B is one full group (4,4,4,4,4) at a level of 5;
  |S'| + |N'(B)| <= 2876; bad outside F_0 <= 34428.
Added in this second version (t_884b.py), for Remark R884': if |N'(U)| <= 6 or |N'(U')| <= 6 then |S'| <= 704; if both are 8 and
N_5(A) is empty then B is one full group at its first live level of 5 (and the kind of its list of sizes is counted);
the family u8: U and U' both one full group (4,2,2,2,2) at level 1 of 5, Z by a random vector z below both.
Added in this third version (t_884c.py, after the reports): if level i_1 of A is one full group (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2):
|S'| <= 256, 352, 552 (the second report's F1; they imply the 320, 416, 616 of Lemma S884 (2)); if B is (4,4,4,4,4) at 5: |S'| <= 256
(so <= 320), and |S'| <= 112 unless Z has two elements in each of two classes (Lemma S884 (3)).
usage: t_884c.py SEED SECONDS KIND     KIND: near | gen | built | u8 | all"""
import sys, time, random
import numpy as np
from collections import Counter
import lib20, fast20, p20
from p20 import full_signs, v3, split3, code, Nprime, bad_sub
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def struct5(B, n):
    i = 1
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        full = sorted((tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5), reverse=True)
        if full: return i, tuple(full), len(B) - sum(sum(f) for f in full)
        i += 1
    return None, (), len(B)
def analyse(B, n):
    j0, cls = split3(B, n); bs = fast20.bad_sets(B, n); F0 = bs[1]; z = np.zeros_like(F0); N = z.copy(); II = z.copy(); III = z.copy(); ALL = z.copy()
    for d, a in bs.items():
        ALL |= a; v = v3(d)
        if v == 0: N |= a
        elif v == j0: II |= a
        elif v > j0: III |= a
    c = lambda x: 2 * int(x.sum()); Np = N & ~F0
    assert not (ALL & ~F0 & ~Np & ~II & ~III).any(), ('R0', B, n)
    A = fast20.signsf(20).astype(np.int8); X, Xp, Z = cls
    s = [A[:, t].sum(axis=1, dtype=np.int64) for t in cls]
    eq = (s[0] == s[1]) & (s[1] == s[2]); E = eq & ~F0; Sp = II & ~F0 & ~eq
    assert c(E) == 26656 and not (E & ~II).any(), ('E', B, n)
    A16 = [B[i] for i in X + Xp]; U = [B[i] for i in X + Z]; Up = [B[i] for i in Xp + Z]
    NA = Nprime(A16, n); NU = Nprime(U, n); NUp = Nprime(Up, n)
    cA = np.nonzero(NA)[0]; cU = np.nonzero(NU)[0]; cUp = np.nonzero(NUp)[0]
    i1, full, R = struct5(A16, n)
    N5 = (bad_sub(A16, n, [5 ** i1]) & (full_signs(16).sum(axis=1, dtype=np.int64) != 0)) if i1 else np.zeros(1 << 16, dtype=bool)
    nA, n5 = len(cA), int(N5.sum())
    assert len(cU) <= 8 and len(cUp) <= 8 and nA <= 136, ('N12, N16', B, n)
    if n5 == 0: assert nA <= 96, ('N16 remark', B, n, nA)
    else: assert nA <= n5 + 8, ('N16 e', B, n, nA, n5)
    lowA = Counter((cA & 255).tolist()); highA = Counter((cA >> 8).tolist())
    TX = sum(lowA.get(int(t) & 255, 0) for t in cU); TXp = sum(highA.get(255 ^ (int(t) & 255), 0) for t in cUp)
    KX = max(lowA.values()) if lowA else 0; KXp = max(highA.values()) if highA else 0
    assert TX <= min(4 * nA, len(cU) * KX) and TXp <= min(4 * nA, len(cUp) * KXp), ('T', B, n)
    isp = np.nonzero(Sp)[0]; n1 = n2 = n3 = 0
    if len(isp):
        Rr = A[isp]; sx, sxp, sz = s[0][isp], s[1][isp], s[2][isp]
        eta = code(np.concatenate([Rr[:, X], -Rr[:, Xp]], axis=1), list(range(16)))
        th = code(np.concatenate([Rr[:, X], -Rr[:, Z]], axis=1), list(range(12))); thp = code(np.concatenate([Rr[:, Xp], -Rr[:, Z]], axis=1), list(range(12)))
        c1 = sx == sxp; c2 = ~c1 & (sx != sz); c3 = ~c1 & ~c2
        assert (NU[th[c1]].all() and NUp[thp[c1]].all()) and (NA[eta[c2]].all() and NU[th[c2]].all()) and (NA[eta[c3]].all() and NUp[thp[c3]].all()), ('cases', B, n)
        n1, n2, n3 = 2 * int(c1.sum()), 2 * int(c2.sum()), 2 * int(c3.sum())
    assert n1 <= 32 and n2 <= TX and n3 <= TXp, ('counts', B, n, n1, n2, n3, TX, TXp)
    r = dict(out=c(ALL & ~F0), S=c(Sp), N=c(Np), III=c(III & ~F0), nA=nA, n5=n5, TX=TX, TXp=TXp, n1=n1, n2=n2, n3=n3, KX=KX, KXp=KXp, st5A=(full, R))
    assert r['S'] <= 800 and (n5 == 0 or r['S'] <= 656), ('S bound', B, n, r)
    iB, fullB, RB = struct5(B, n); heavy44 = (fullB == ((4, 4, 4, 4, 4),) and RB == 0)
    assert r['III'] <= 4896 and r['N'] <= 2178 and (heavy44 or r['N'] <= 2076), ('III, N', B, n, r)
    assert r['S'] + r['N'] <= 2876 and r['out'] <= 34428, ('row', B, n, r)
    if len(cU) <= 6 or len(cUp) <= 6: assert r['S'] <= 704, ('R884p (1)', B, n, r)
    r['both8'] = None
    if len(cU) == 8 and len(cUp) == 8 and n5 == 0:
        assert len(fullB) == 1 and RB == 0, ('R884p (2)', B, n, fullB, RB)
        sz = fullB[0]; r['both8'] = '(4,4,4,4,4)' if sz == (4, 4, 4, 4, 4) else 'heavy with a class of two' if all(x % 2 == 0 for x in sz) else 'both parities'
        assert sz == (4, 4, 4, 4, 4) or 2 in sz or any(x % 2 for x in sz), ('R884p (2) list', B, n, sz)
    cap = {((4, 4, 4, 2, 2),): 256, ((6, 4, 2, 2, 2),): 352, ((8, 2, 2, 2, 2),): 552}; r['capA'] = None
    if R == 0 and full in cap:
        assert r['S'] <= cap[full], ('F1', B, n, full, r['S']); r['capA'] = full[0]
    r['zz'] = None
    if heavy44:
        kz = sorted(Counter(B[i] % 5 ** iB for i in Z).values()); r['zz'] = (kz == [2, 2])
        assert r['S'] <= 256 and (kz == [2, 2] or r['S'] <= 112), ('S884 (3)', B, n, kz, r['S'])
    r['heavy44'] = heavy44; return r
NAMED = [(2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307])]
def near():
    n, B = rng.choice(NAMED); B = list(B)
    for _ in range(rng.randint(1, 3)):
        i = rng.randrange(20); r = rng.random()
        if r < 0.4: x = 3 * rng.randrange(n // 3) + B[i] % 3
        elif r < 0.7:
            p = rng.choice([5, 7]); x = (B[i] + (n // p) * rng.randrange(1, p)) % n
        else:
            j = rng.randrange(20); x = B[j] if (B[j] - B[i]) % 3 == 0 else B[i]
        for jx in [jj for jj in range(20) if B[jj] == B[i]][:rng.choice([1, 2, 2, 2])]: B[jx] = x
    return n, B
def gen():
    n = rng.choice([105, 315, 525, 735, 1155, 945, 2835]); qs = [q for p, q in lib20.ppfac(n)]; q3 = qs[0]; B = []
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs if q % 3}
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 6)))] if q3 > 3 else [0]
    for r, k in zip(rng.sample(range(3), 3), (8, 8, 4)):
        left = k
        while left:
            x = crt([(q3, (r + rng.choice(pal3)) % q3)] + [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in pal])
            t = 2 if left >= 2 and rng.random() < 0.8 else 1
            B += [x] * t; left -= t
    return n, B
S5 = [(4, 4, 4, 4, 4)] * 5 + [(6, 4, 4, 4, 2)] * 2 + [(6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (8, 4, 4, 4), (8, 8, 2, 2), (5, 5, 2, 2, 2, 4), (10, 10)]
S7 = [(4, 4, 4, 2, 2, 2, 2)] * 3 + [(8, 2, 2, 2, 2, 2, 2)] * 2 + [(6, 4, 2, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1, 4), (7, 4, 1, 1, 1, 1, 1, 4), (4, 4, 4, 4, 4), (20,), (10, 10)]
def built():
    n = rng.choice([105, 105, 315, 525, 735, 1155, 945, 2835, 2835]); a = v3(n); m = n // 3 ** a; pairs = rng.random() < 0.7
    def lab(shape):
        out = [c for c, sz in enumerate(shape) for _ in range(sz)]; out = (out + out)[:20]
        if pairs and all(out[2 * k] == out[2 * k + 1] for k in range(10)):
            pr = [out[2 * k] for k in range(10)]; rng.shuffle(pr); return [x for x in pr for _ in (0, 1)]
        rng.shuffle(out); return out
    l5 = lab(rng.choice(S5)); l7 = lab(rng.choice(S7)); B = []; memo = {}
    tpl = rng.choice([[(0, 0), (0, 0), (1, 0), (2, 0)], [(0, 0), (0, 1), (1, 0), (2, 0)], [(0, 0), (0, 1), (0, 2), (1, 0)], [(0, 0), (0, 0), (0, 0), (0, 0)], [(0, 0), (1, 0), (1, 1), (2, 0)]])
    for k in range(20):
        cl3 = 0 if k < 8 else 1 if k < 16 else 2; pr = k // 2 if pairs else k
        if k < 16: d = tpl[(k % 8) // 2] if rng.random() < 0.9 else (rng.randrange(3), rng.randrange(3))
        else: d = memo.setdefault(('z', pr if rng.random() < 0.3 else 0), (rng.randrange(3), rng.randrange(3)))
        d = memo.setdefault(('d', pr), d) if pairs else d
        res = [(3 ** a, (cl3 + 3 * d[0] + 9 * d[1] + 27 * memo.setdefault(('t', pr), rng.randrange(3) if rng.random() < 0.3 else 0)) % 3 ** a)]
        if m % 5 == 0: res.append((25 if m % 25 == 0 else 5, l5[k] % 5))
        if m % 7 == 0: res.append((7, l7[k] % 7))
        if m % 11 == 0: res.append((11, memo.setdefault(('e', l5[k] if rng.random() < 0.5 else l7[k]), rng.randrange(11) if rng.random() < 0.3 else 0)))
        B.append(crt(res))
    return n, B
def u8():
    n = rng.choice([105, 105, 1155, 735]); m = n // 3
    while True:
        u = [2] * 5; u[rng.randrange(5)] = 4; up = [2] * 5; up[rng.randrange(5)] = 4
        z = [0] * 5
        for _ in range(4):
            t = rng.randrange(5); z[t] += 1
        if all(z[t] <= min(u[t], up[t]) for t in range(5)): break
    r5 = []
    for t in range(5): r5 += [(0, t)] * (u[t] - z[t])
    for t in range(5): r5 += [(1, t)] * (up[t] - z[t])
    for t in range(5): r5 += [(2, t)] * z[t]
    l7 = [c for c, sz in enumerate(rng.choice(S7)) for _ in range(sz)]; l7 = (l7 + l7)[:20]; rng.shuffle(l7); B = []; memo = {}
    for k, (c3, c5) in enumerate(r5):
        res = [(3, c3), (5, c5)]
        if m % 7 == 0: res.append((49 if m % 49 == 0 else 7, l7[k] % 7))
        if m % 11 == 0: res.append((11, memo.setdefault((c5, l7[k] if rng.random() < 0.5 else 0), rng.randrange(11) if rng.random() < 0.3 else 0)))
        B.append(crt(res))
    return n, B
t0 = time.time(); cnt = Counter(); top = {}; k = 0; skipped = 0; kinds8 = Counter(); bystr = Counter()
def note(key, val, n, B, r):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B), {x: r[x] for x in ('out', 'S', 'N', 'III', 'nA', 'n5', 'TX', 'TXp', 'n1', 'n2', 'n3')})
kinds = ['near', 'gen', 'built', 'u8', 'u8'] if kind == 'all' else [kind]
while time.time() - t0 < secs:
    if k < len(NAMED): n, B = NAMED[k]; fam = 'named'
    else:
        fam = kinds[k % len(kinds)]; n, B = {'near': near, 'gen': gen, 'built': built, 'u8': u8}[fam]()
    k += 1; j0, cls = split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (8, 8, 4): skipped += 1; continue
    r = analyse(B, n); cnt[fam] += 1
    if r['capA']: note('S when level i_1 of A is one full group %s' % (r['capA'],), r['S'], n, B, r); bystr[str(r['capA'])] += 1
    if r['zz'] is not None:
        kk = '(4,4,4,4,4) at 5, Z two and two' if r['zz'] else '(4,4,4,4,4) at 5, Z otherwise'; note('S when B is ' + kk, r['S'], n, B, r); bystr[kk] += 1
    if r['n5'] == 0: note('number of signings of cases 2 and 3 when N_5(A) is empty', r['n2'] + r['n3'], n, B, r)
    if r['both8']: kinds8[r['both8']] += 1; note('S when |N\'(U)| = |N\'(U\')| = 8 and N_5(A) is empty, B ' + r['both8'], r['S'], n, B, r)
    for key in ('out', 'S', 'N', 'III', 'n1', 'n2', 'n3', 'TX', 'KX', 'nA'): note(key, r[key], n, B, r)
    note('S + N', r['S'] + r['N'], n, B, r); note('S + III + N', r['S'] + r['III'] + r['N'], n, B, r)
    if r['n5'] == 0: note('S with N_5(A) empty', r['S'], n, B, r)
    if not r['heavy44']: note('N when B is not (4,4,4,4,4)', r['N'], n, B, r)
    if k == 1: print('named: Z_%d %s: %s' % (n, sorted(B), r))
print('seed %d kind %s: %s multisets with first split (8,8,4) in %.0f seconds (%d drawn with another split and skipped); no assertion failed' % (seed, kind, dict(cnt), time.time() - t0, skipped))
print('multisets with |N\'(U)| = |N\'(U\')| = 8 and N_5(A) empty, by the list of sizes of B at 5 (asserted: B is one full group there): %s' % dict(kinds8))
print('multisets to which the assertions by structure applied: %s' % dict(bystr))
for key in top: print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
