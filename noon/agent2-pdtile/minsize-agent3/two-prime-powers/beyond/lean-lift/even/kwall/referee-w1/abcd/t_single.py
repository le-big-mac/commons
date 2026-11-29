"""Lemmas A, B, C and Theorem 5 of w1/result.md against exact counts (referee's program, from the definitions).
usage: t_single.py exh M n      (every multiset of n elements containing 0 on Z_M)
       t_single.py rnd M n K seed   (K multisets of each kind)"""
import sys, random, itertools, numpy as np
from collections import Counter
from dlib import *
mode = sys.argv[1]; M = int(sys.argv[2]); n = int(sys.argv[3])
mod = Mod(M); a = mod.a; P3 = 3 ** a; M0 = M // P3
v5 = 0
while M % 5 ** (v5 + 1) == 0: v5 += 1
floorT = np.array([int(bb(n - r) * cfr(r) * 2 ** n) if True else 0 for r in range(n + 1)], dtype=np.int64)   # floor of bb(n-r) c_r 2^n
exactT = [bb(n - r) * cfr(r) * 2 ** n for r in range(n + 1)]
assert all(floorT[r] <= exactT[r] < floorT[r] + 1 for r in range(n + 1))
hcap = int(cfr(n - 2) / 2 * 2 ** n) if n >= 4 else 0
ycap = Fr(14671, 10 ** 6) * 2 ** n
stat = Counter(); xvals = Counter(); fails = []
def shapes6(Bs):
    K = len(Bs); al = np.zeros(K, bool); be = np.zeros(K, bool); ga = np.zeros(K, bool)
    for i in range(1, a + 1):
        lo = 3 ** (i - 1); hi = 3 ** i
        u = Bs % lo; t = (Bs % hi) // lo
        one = (u == u[:, :1]).all(1)
        cnt = np.stack([(t == k).sum(1) for k in range(3)], 1)
        al |= one & (cnt == 2).all(1)
        key = np.sort(u * 3 + t, axis=1); p = key[:, 0] // 3; q = key[:, 3] // 3
        want = np.stack([3 * p, 3 * p + 1, 3 * p + 2, 3 * q, 3 * q + 1, 3 * q + 2], 1)
        be |= (p != q) & (key == want).all(1)
        for j in range(1, v5 + 1):
            l5 = 5 ** (j - 1); h5 = 5 ** j
            one5 = ((Bs % l5) == (Bs[:, :1] % l5)).all(1)
            w = (Bs % h5) // l5
            cw = (w[:, :, None] == w[:, None, :]).sum(2)          # K x 6: size of each element's subclass
            sizes_ok = (np.sort(cw, axis=1) == np.array([1, 1, 1, 1, 2, 2])).all(1) & (np.stack([(w == k).sum(1) for k in range(5)], 1) > 0).all(1)
            single = (cw == 1); first = single.argmax(1); b0 = Bs[np.arange(K), first]
            rel = (Bs - b0[:, None]) % hi
            singles_ok = ((rel == 0) | ~single).all(1)
            pr = np.where(single, -1, rel); prs = np.sort(pr, axis=1)[:, -2:]        # the two pair values
            pair_ok = (prs[:, 0] == lo) & (prs[:, 1] == 2 * lo)
            ga |= one5 & sizes_ok & singles_ok & pair_ok
    return al, be, ga
def check(Bs, kind):
    o = analyse(Bs, mod); K = len(Bs); d = o['delta']
    stat['multisets ' + kind] += K
    stat['x>0'] += int((o['x'] > 0).sum()); stat['y>0'] += int((o['y'] > 0).sum()); stat['h>0'] += int((o['h'] > 0).sum())
    stat['depth>=1'] += int((d >= 1).sum()); stat['depth>=2'] += int((d >= 2).sum())
    stat['max x'] = max(stat['max x'], int(o['x'].max())); stat['max xbar'] = max(stat['max xbar'], int(o['xbar'].max()))
    stat['max y'] = max(stat['max y'], int(o['y'].max())); stat['max h'] = max(stat['max h'], int(o['h'].max()))
    def rep(mask, what):
        for k in np.where(mask)[0][:5]: fails.append((what, M, [int(v) for v in Bs[k]]))
        stat['FAIL ' + what] += int(mask.sum())
    rep(~o['okA'], 'Lemma A')
    if n <= 8: rep(o['y'] > 0, 'Lemma B y=0')
    rep(o['y'] >= ycap, 'Lemma B number')
    br = d < a
    r = o['r']
    rep(br & ~(o['h'][:, None] <= floorT[r]).all(1), 'Lemma C h <= bb c')
    rep(br & ((r > 0).sum(1) < 2), 'two classes occupied')
    rep(~br & (o['h'] > 0), 'h = 0 at depth a')
    rep(o['h'] > hcap, 'h <= c_(n-2)/2')
    stat['h = c_(n-2)/2 met'] += int((o['h'] == hcap).sum()) if n >= 4 else 0
    stat['Lemma C equality for some u (h>0)'] += int((br & (o['h'] > 0) & (o['h'][:, None] == floorT[r]).any(1)).sum())
    if n in (6, 8):
        rep(o['x'] * 32 > 2 ** n, 'Theorem 5 x <= 1/32'); rep(o['x'] != o['xbar'], 'Theorem 5 x = xbar')
        for v, cnt in zip(*np.unique(o['x'], return_counts=True)): xvals[int(v)] += int(cnt)
    if n == 6:
        al, be, ga = shapes6(Bs)
        rep((o['x'] == 2) != (al | be | ga), 'Theorem 5 shapes iff')
        rep(~np.isin(o['x'], [0, 2]), 'Theorem 5 x in {0,1/32}')
        stat['shape alpha'] += int(al.sum()); stat['shape beta'] += int(be.sum()); stat['shape gamma'] += int(ga.sum())
        stat['two shapes at once'] += int(((al.astype(int) + be + ga) > 1).sum())
    return o
if mode == 'exh':
    it = itertools.combinations_with_replacement(range(M), n - 1); CH = max(200, (200 * 2 ** 20) // (2 ** n * M * 2))
    while True:
        chunk = list(itertools.islice(it, CH))
        if not chunk: break
        Bs = np.zeros((len(chunk), n), dtype=np.int64); Bs[:, 1:] = np.array(chunk)
        check(Bs, 'exhaustive (containing 0)')
else:
    K = int(sys.argv[4]); seed = int(sys.argv[5]); random.seed(seed * 7919 + M * 31 + n)
    def crt(r3, r0):
        for t in range(M0):
            v = r3 + P3 * t
            if v % M0 == r0 % M0: return v % M
    def gen(kind):
        if kind == 'rand': return [random.randrange(M) for _ in range(n)]
        if kind == 'few':
            S = random.sample(range(M), random.choice([2, 3, 4, 5])); return [random.choice(S) for _ in range(n)]
        S0 = random.sample(range(M0), min(M0, random.choice([1, 1, 2])))
        if kind == 'prod': S3 = random.sample(range(P3), min(P3, random.choice([2, 3, 3, 4])))
        elif kind == 'depth1':
            t = random.randrange(3); S3 = random.sample([u for u in range(P3) if u % 3 == t], min(P3 // 3, random.choice([1, 2, 3])))
        elif kind == 'depth2':
            t = random.randrange(9); S3 = random.sample([u for u in range(P3) if u % 9 == t], min(P3 // 9, random.choice([1, 2, 3])))
        elif kind == 'full5':
            # a full group of 5 at a random level, the rest random; residues modulo 3^a from a small set
            S3 = random.sample(range(P3), min(P3, random.choice([1, 2, 3])))
            j = random.randrange(1, v5 + 1); base = random.randrange(5 ** (j - 1)); other = M0 // 5 ** v5
            res = []
            for k in range(n):
                cl = k % 5 if k < 5 or random.random() < .5 else random.randrange(5)
                r5 = (base + 5 ** (j - 1) * cl + 5 ** j * random.randrange(5 ** (v5 - j))) % 5 ** v5
                r0 = next(v for v in range(M0) if v % 5 ** v5 == r5 and v % other == 0) if other > 1 else r5
                res.append(crt(random.choice(S3), r0))
            return res
        return [crt(random.choice(S3), random.choice(S0)) for _ in range(n)]
    kinds = ['rand', 'few', 'prod', 'depth1'] + (['depth2'] if a >= 2 else []) + (['full5'] if v5 else [])
    step = max(1, (200 * 2 ** 20) // (2 ** n * M * 2))
    for kind in kinds:
        Bs = np.array([gen(kind) for _ in range(K)])
        for i in range(0, K, step):
            part = Bs[i:i + step]; o = check(part, kind)
            # H(B) = F(B~): for 1 <= delta < a compare h, chi of B with z, x of B~ on Z_(M/3^delta)
            for k in np.where((o['delta'] >= 1) & (o['delta'] < a))[0][:40]:
                dl = int(o['delta'][k]); x0 = int(part[k][0]) % 3 ** dl
                Bt = [((int(b) - x0) // 3 ** dl) % (M // 3 ** dl) for b in part[k]]
                o2 = analyse(np.array([Bt]), Mod(M // 3 ** dl)) if False else analyse(np.array([Bt]), MODS.setdefault(M // 3 ** dl, Mod(M // 3 ** dl))) if 'MODS' in globals() else None
                if o2 is None:
                    MODS = {M // 3 ** dl: Mod(M // 3 ** dl)}; o2 = analyse(np.array([Bt]), MODS[M // 3 ** dl])
                stat['H(B) = F(B~) compared'] += 1
                if not (o2['delta'][0] == 0 and o2['z'][0] == o['h'][k] and o2['x'][0] == o['chi'][k]):
                    fails.append(('H(B) = F(B~)', M, [int(v) for v in part[k]])); stat['FAIL H(B)=F(B~)'] += 1
print('Z_%d, n = %d, mode %s:' % (M, n, mode), dict(sorted(stat.items())))
if n in (6, 8): print('   values of x = xbar (as counts over 2^%d signings): %s' % (n, dict(sorted(xvals.items()))))
for f in fails[:10]: print('   FAIL', f)
print('   failures:', sum(v for k, v in stat.items() if k.startswith('FAIL')))
