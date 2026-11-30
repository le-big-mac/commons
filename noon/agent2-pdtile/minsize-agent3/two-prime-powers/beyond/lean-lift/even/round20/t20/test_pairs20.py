"""T20: tests of Lemmas P108, P126, P866, L173, L155 by exact counts.  usage: test_pairs20.py SEED SECONDS WHAT
WHAT: p108 | p126 | p866 | l173 | l155.  For the classes (multisets on one odd modulus) the sets of signings bad at
each divisor are formed exactly (integer vectors, lib20.elem_vecs; all 2^r signings of a class); the tuples of bad
signings, all bad at one common divisor, not all of sum 0, are counted.  For l173 and l155 the two classes are put
into two classes modulo 3 and only the divisors d with 9 | d are taken (that is III(B) of the multiset of twenty),
and the count leaves out the pairs whose sums add up to 0.  ASSERTED: the count is at most the lemma's number.
Starts: classes of (prob.) pairs with residues from small palettes; then a climb of 40 steps for the count."""
import sys, time, random
import numpy as np
import lib20
from tables20 import P108, P126, P866, L173, L155, P88S, P106S
seed, secs, what = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
SIZES, CAP, MODS, THIRD = {'p88': ((8, 8), P88S, [81, 243, 135, 405, 729, 1215], False), 'p106': ((10, 6), P106S, [81, 135, 243, 405, 189], False), 'p108': ((10, 8), P108, [81, 135, 243, 405, 189], False), 'p126': ((12, 6), P126, [81, 135, 243, 405, 189], False),
                           'p866': ((8, 6, 6), P866, [81, 243, 135, 405, 729], False), 'l173': ((17, 3), L173, [135, 405, 81, 945], True),
                           'l155': ((15, 5), L155, [135, 405, 81, 675], True)}[what]
_S = {}
def signs(r):
    if r not in _S:
        idx = np.arange(1 << r, dtype=np.int64); _S[r] = (1 - 2 * ((idx[:, None] >> np.arange(r)[None, :]) & 1)).astype(np.int64)
    return _S[r]
def table(A, n, divs):
    S = signs(len(A)); return {d: ~np.any(S @ lib20.elem_vecs(A, d) != 0, axis=1) for d in divs}
def count(cls, n):
    divs = [d for d in lib20.divisors(n) if d > 1 and (not THIRD or d % 9 == 0)]
    tabs = [table(A, n, divs) for A in cls]; sums = [signs(len(A)).sum(axis=1) for A in cls]
    if len(cls) == 2:
        M = np.zeros((1 << len(cls[0]), 1 << len(cls[1])), dtype=bool)
        for d in divs: M |= tabs[0][d][:, None] & tabs[1][d][None, :]
        if THIRD: M &= (sums[0][:, None] + sums[1][None, :]) != 0
        else: M &= ~((sums[0] == 0)[:, None] & (sums[1] == 0)[None, :])
    else:
        M = np.zeros(tuple(1 << len(A) for A in cls), dtype=bool)
        for d in divs: M |= tabs[0][d][:, None, None] & tabs[1][d][None, :, None] & tabs[2][d][None, None, :]
        M &= ~((sums[0] == 0)[:, None, None] & (sums[1] == 0)[None, :, None] & (sums[2] == 0)[None, None, :])
    return int(M.sum())
def start(n):
    qs = [q for p, q in lib20.ppfac(n)]; cls = []
    for t, r in enumerate(SIZES):
        pal = {q: rng.sample(range(q), rng.randint(1, min(q, 5))) for q in qs}; A = []
        while len(A) < r:
            res = []
            for q in qs:
                x = rng.choice(pal[q])
                if THIRD and q % 3 == 0: x = (x - x % 3 + t) % q
                res.append((q, x))
            v, Mm = 0, 1
            for q, x in res:
                tt = ((x - v) * pow(Mm, -1, q)) % q; v += Mm * tt; Mm *= q
            A += [v] * (2 if len(A) + 2 <= r and rng.random() < 0.75 else 1)
        cls.append(A)
    return cls
t0 = time.time(); best = (0, None); nb = 0; hist = {}
while time.time() - t0 < secs:
    n = rng.choice(MODS); cls = start(n); cur = count(cls, n); nb += 1; assert cur <= CAP, (cls, n, cur)
    for _ in range(40):
        if time.time() - t0 > secs: break
        new = [list(A) for A in cls]; t = rng.randrange(len(new)); i = rng.randrange(len(new[t])); old = new[t][i]
        x = rng.choice([rng.randrange(n), new[t][rng.randrange(len(new[t]))], (old + (n // rng.choice([p for p, q in lib20.ppfac(n)])) * rng.randrange(1, 3)) % n, (old + 9 * rng.randrange(n // 9)) % n])
        if THIRD: x = (x - x % 3 + t) % n
        for jx in [jj for jj in range(len(new[t])) if new[t][jj] == old][:(2 if rng.random() < 0.8 else 1)]: new[t][jx] = x
        v = count(new, n); nb += 1; assert v <= CAP, (new, n, v)
        if v >= cur: cls, cur = new, v
    if cur > best[0]: best = (cur, (n, [sorted(A) for A in cls]))
    hist[cur] = hist.get(cur, 0) + 1
print('%s: sizes %s, seed %d: %d counts in %.0f seconds, no assertion failed; the lemma\'s number %d; the largest count met %d at %s' % (what, SIZES, seed, nb, time.time() - t0, CAP, best[0], best[1]))
print('   the best count of each start (the five largest, with the number of starts): %s' % sorted(hist.items(), reverse=True)[:5])
