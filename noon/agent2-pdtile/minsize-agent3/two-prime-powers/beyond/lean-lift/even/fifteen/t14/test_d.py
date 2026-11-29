"""T14, after the referees' reports: Remark D' (the second referee's three consequences for multisets with 4046).
For a multiset B with 4046 bad signings on Z_n the program asserts: 945 | n; the 3-split is (10,2,2); the first live level
i_1 of 5 is one full group (4,4,2,2,2); the two classes of two of the 3-split together are one of the two classes of four
modulo 5^(i_1); and N'(C u P), N'(C u P') have exactly 8 signings each (counted exactly at the divisors prime to 3).
mode fam:  E2's residues modulo 189 with every placement of its seven pairs modulo 5 (5^7 multisets on Z_945), counted by
           hash; none may have more than 4046; every one with 4046 is put to the assertions; the number of placements with
           4046 is set beside the number of placements of the shape "(4,4,2,2,2) with P u P' one class of four".
mode free: E2's residues modulo 189 with the fourteen elements placed modulo 5 one by one at random (hash), the same.
mode outs: every multiset with 4046 printed in my search outputs (srch2-*.out), recounted exactly, the same assertions.
usage: test_d.py fam|free|outs SEED SECONDS"""
import sys, time, random, re, itertools, glob
import numpy as np
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import count, signs, red
from t14lib import split3, live_levels, v
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed); nrng = np.random.default_rng(seed)
m = 14; E2 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
def nprime(Aset, n):
    """N' of a multiset, exactly: the signings bad at a divisor > 1 of n prime to 3, sum not 0"""
    r = len(Aset); Sg = signs(r); s = Sg.sum(axis=1); N = np.zeros(len(s), dtype=bool)
    for d in eng.divisors(n):
        if d == 1 or d % 3 == 0: continue
        M = np.zeros((r, d))
        for i, b in enumerate(Aset): M[i, b % d] += 1
        N |= ~np.any((Sg @ (M @ red(d))) != 0, axis=1)
    return 2 * int((N & (s != 0)).sum())
def shape(B, n):
    """the assertions of Remark D'; returns the list of those that fail"""
    out = []
    if n % 945: out.append('945 does not divide %d' % n)
    j0, sp = split3(B, n)
    if sp != (10, 2, 2): return out + ['3-split %s' % (sp,)]
    cl = {}
    for b in B: cl.setdefault(b % 3 ** j0, []).append(b)
    C = max(cl.values(), key=len); P, P2 = [x for x in cl.values() if len(x) == 2]
    l5 = live_levels(B, n, 5)
    if not l5: return out + ['no live level of 5']
    i1 = min(l5)
    if l5[i1] != ([(4, 4, 2, 2, 2)], 0): out.append('level %d of 5: %s' % (i1, l5[i1]))
    c5 = Counter(b % 5 ** i1 for b in B); four = set(P + P2)
    if len(set(b % 5 ** i1 for b in P + P2)) != 1 or c5[P[0] % 5 ** i1] != 4: out.append('P u P\' is not a class of four modulo 5^%d' % i1)
    a, a2 = nprime(C + P, n), nprime(C + P2, n)
    if a != 8 or a2 != 8: out.append("N'(A) = %d, N'(A') = %d" % (a, a2))
    return out
def shaped(B, n):
    """the shape alone, without counting: (10,2,2) at 3 is given; (4,4,2,2,2) at 5 with P u P' one class of four"""
    c3 = Counter(b % 3 for b in B); small = [k for k in c3 if c3[k] == 2]
    if len(small) != 2: return False
    PP = [b for b in B if b % 3 in small]; c5 = Counter(b % 5 for b in B)
    return sorted(c5.values()) == [2, 2, 2, 4, 4] and len(set(b % 5 for b in PP)) == 1
t0 = time.time()
if mode in ('fam', 'free'):
    n = 945; idx = np.arange(1 << (m - 1), dtype=np.int64)
    A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
    for k, d in enumerate(divs):
        R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
    def cnt(B): return 2 * int(((A @ w[np.array(B)]) == 0).any(axis=1).sum())
    base = [b % 189 for b in E2]
    def place(r189, r5): return next(x for x in range(r189, n, 189) if x % 5 == r5)
    done = 0; top = Counter(); n46 = 0; nshape = 0; fails = 0; recounted = 0
    if mode == 'fam':
        vals = sorted(set(base))
        gen = (dict(zip(vals, pl)) for pl in itertools.product(range(5), repeat=7))
        it = ([place(b, pl[b]) for b in base] for pl in gen)
    else:
        def rnd():
            while time.time() - t0 < secs:
                if rng.random() < 0.5: yield [place(b, rng.randrange(5)) for b in base]
                else:                                                      # near the shape: a placement of the shape with one or two elements moved
                    cls = list(range(5)); rng.shuffle(cls); pat = [cls[0]] * 4 + [cls[1]] * 4 + [cls[2]] * 2 + [cls[3]] * 2 + [cls[4]] * 2; rng.shuffle(pat)
                    for _ in range(rng.randint(0, 2)): pat[rng.randrange(m)] = rng.randrange(5)
                    yield [place(b, k) for b, k in zip(base, pat)]
        it = rnd()
    for B in it:
        c = cnt(B); done += 1; top[c] += 1
        if shaped(B, n): nshape += 1
        if c > 4046: fails += 1; print('FAILURE: more than 4046:', sorted(B), c, 'exact', count(B, n), flush=True)
        if c == 4046:
            n46 += 1; f = shape(B, n)
            if n46 % 40 == 1:
                recounted += 1
                if count(B, n) != 4046: f.append('hash 4046, exact %d' % count(B, n))
            if f: fails += 1; print('FAILURE', sorted(B), f, flush=True)
    print('mode %s seed %d: multisets on Z_945 with E2\'s residues modulo 189: %d; with 4046 (by hash): %d, each put to the assertions; of these recounted exactly: %d; multisets of the shape: %d; failures %d; seconds %.0f' % (mode, seed, done, n46, recounted, nshape, fails, time.time() - t0))
    print('   counts met, the largest (count: multisets): %s' % sorted(top.items(), reverse=True)[:5])
else:
    seen = {}
    for f in sorted(glob.glob('/home/agent3/lean/lift-check/even/fifteen/t14/srch2-*.out')):
        for l in open(f):
            mm = re.search(r'4046 on Z_(\d+): \[([\d, ]+)\]', l)
            if mm: seen.setdefault((int(mm.group(1)), tuple(sorted(int(x) for x in mm.group(2).split(',')))), f.split('/')[-1])
    fails = 0; pairs7 = 0
    for (n, B), f in sorted(seen.items()):
        c = count(list(B), n); fl = shape(list(B), n)
        if c != 4046: fl.append('exact count %d' % c)
        if len(set(B)) == 7: pairs7 += 1
        if fl: fails += 1; print('FAILURE', n, B, f, fl, flush=True)
    print('mode outs: multisets with 4046 printed in the search outputs: %d (on the moduli %s; seven pairs: %d, others: %d), each recounted exactly and put to the assertions; failures %d; seconds %.0f' % (len(seen), sorted(set(k[0] for k in seen)), pairs7, len(seen) - pairs7, fails, time.time() - t0))
