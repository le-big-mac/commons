"""R10104: the row's best structure with single elements and a second level of 5 and of 7.  The best multiset known
of the row (10,10,4) (the coordinator's of twenty-four/recount-ends-1.out: twelve pairs on Z_8505, 3182924 bad
signings) keeps its residues modulo 243, 5 and 7; each of its twenty-four elements, singly, gets a digit at the second
level of 5 (its residue modulo 25) and/or of 7 (modulo 49).  Starts: 'flat' (all digits 0: the multiset itself, on the
larger modulus) and, for 25, 'spread' (in each class modulo 5 of six elements one pair keeps the digit 0 and the four
other elements take the digits 1, 2, 3, 4: the construction that added 288 in the main row, by the head of the
planner's climb25.py).  Then a walk: one element takes a new digit, or the two elements of a pair take one new digit,
or two elements exchange digits; a move is kept if the number of bad signings does not fall.  A third kind of walk,
'first', stays on Z_8505 and moves single elements at the FIRST levels: one element takes a new residue modulo 5 or
modulo 7, or a new residue modulo 243 inside its class modulo 27, or two elements exchange their residues modulo 5
(the list of class sizes at 5 stays) or modulo 7 (the list at 7 stays).
Every multiset is counted EXACTLY over all 16777216 signings by total() below (the meeting of the classes of cnt24.py,
without the pieces); the start and the end of each walk are counted again with the pieces by cnt24.row (all its
assertions).  A WALK FROM ONE START BOUNDS NOTHING.
THIS FILE is single24.py with a faster total() (the sixteen parts on Z met at once); nothing else differs.  The start
and the end of each walk are still counted again by cnt24.row, and the two totals are asserted equal.
usage: single24b.py kind seed seconds      kind: 25flat | 25spread | 49flat | 2549flat | 2549spread | first"""
import sys, random, time
import numpy as np
import r10lib as L
import cnt24 as C

PAIRS = [54, 731, 1468, 1540, 3322, 3404, 3429, 4620, 4636, 4861, 6318, 6567]
BASE = [p for p in PAIRS for _ in (0, 1)]
SGX = L.signs(10).astype(np.int64); SGZ = L.signs(4).astype(np.int64); SX = SGX.sum(axis=1); SZ = SGZ.sum(axis=1)


def total(B, n, order):
    """the number of bad signings of B (elements in the order X, Y, Z given by `order`), exactly"""
    BB = [B[i] for i in order]; got = []
    for d in L.divisors(n):
        if d == 1: continue
        M = L.lmatrix(BB, d)
        uX = SGX @ M[:10]; uY = SGX @ M[10:20]; uZ = SGZ @ M[20:]
        # the same meeting as cnt24.matches, for all sixteen parts on Z at once (this is the only change against
        # single24.py: one sort and one search for each divisor instead of sixteen)
        r = C.RNG.integers(1, 2 ** 40, size=M.shape[1], dtype=np.int64)
        hX = uX @ r; hT = (-((uY @ r)[:, None] + (uZ @ r)[None, :])).ravel()          # index: 16 * kappa + zeta
        o = np.argsort(hX, kind='stable'); hs = hX[o]
        lo = np.searchsorted(hs, hT, 'left'); hi = np.searchsorted(hs, hT, 'right'); c = hi - lo
        tot = int(c.sum())
        if tot == 0: continue
        t = np.repeat(np.arange(len(hT), dtype=np.int64), c)
        st = np.repeat(lo - (np.cumsum(c) - c), c); xs = o[np.arange(tot) + st]
        ks = t >> 4; zs = t & 15
        keep = (SX[xs] + SX[ks] + SZ[zs]) != 0
        xs, ks, zs = xs[keep], ks[keep], zs[keep]
        ok = np.ones(len(xs), dtype=bool)
        for a in range(0, M.shape[1], 32):
            ok &= (uX[xs, a:a + 32] + uY[ks, a:a + 32] + uZ[zs, a:a + 32] == 0).all(axis=1)
        got.append(xs[ok] + (ks[ok] << 10) + (zs[ok] << 20))
    return 2704156 + len(np.unique(np.concatenate(got)))


if __name__ == '__main__':
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    j0, cls = L.split(BASE, 8505); order = cls[0] + cls[1] + cls[2]
    assert tuple(len(c) for c in cls) == (10, 10, 4)
    if kind == 'first':
        n = 8505; B = list(BASE)
        def build(): return list(B)
    else:
        q5 = 25 if kind.startswith('25') else 5; q7 = 49 if '49' in kind else 7
        n = 243 * q5 * q7
        t5 = [0] * 24; t7 = [0] * 24
        if kind.endswith('spread'):
            byc = {}
            for i, b in enumerate(BASE): byc.setdefault(b % 5, []).append(i)
            for c, idx in sorted(byc.items()):
                if len(idx) == 6:
                    for k, i in enumerate(idx[2:]): t5[i] = k + 1
        def build():
            return [L.crt([b % 243, b % 5 + 5 * a if q5 == 25 else b % 5, b % 7 + 7 * c if q7 == 49 else b % 7], [243, q5, q7]) for b, a, c in zip(BASE, t5, t7)]
    cur = build(); start = total(cur, n, order); best = start; steps = 0; kept = 0; up = 0
    r0 = C.row(cur, n, pairs=False); assert r0['total'] == start
    print('%s, seed %d, Z_%d: the start %s: %s' % (kind, seed, n, sorted(cur), C.line(r0)), flush=True)
    while time.time() - t0 < secs:
        if kind == 'first':
            old = list(B); i = rng.randrange(24); r = rng.random()
            k = rng.choice([x for x in range(24) if x != i])
            if r < 0.15: B[i] = L.crt([B[i] % 243, rng.randrange(5), B[i] % 7], [243, 5, 7])
            elif r < 0.3: B[i] = L.crt([B[i] % 243, B[i] % 5, rng.randrange(7)], [243, 5, 7])
            elif r < 0.4: B[i] = L.crt([(B[i] % 27 + 27 * rng.randrange(9)) % 243, B[i] % 5, B[i] % 7], [243, 5, 7])
            elif r < 0.7:                                # two elements exchange their residues modulo 5: the list at 5 stays
                bi, bk = B[i], B[k]
                B[i] = L.crt([bi % 243, bk % 5, bi % 7], [243, 5, 7]); B[k] = L.crt([bk % 243, bi % 5, bk % 7], [243, 5, 7])
            else:                                        # two elements exchange their residues modulo 7: the list at 7 stays
                bi, bk = B[i], B[k]
                B[i] = L.crt([bi % 243, bi % 5, bk % 7], [243, 5, 7]); B[k] = L.crt([bk % 243, bk % 5, bi % 7], [243, 5, 7])
            def undo(): B[:] = old
        else:
            which = t5 if (q5 == 25 and (q7 == 7 or rng.random() < 0.5)) else t7; q = 5 if which is t5 else 7
            old = list(which); r = rng.random()
            if r < 0.45: which[rng.randrange(24)] = rng.randrange(q)
            elif r < 0.8:
                i = 2 * rng.randrange(12); c = rng.randrange(q); which[i] = c; which[i + 1] = c
            else:
                i, k = rng.sample(range(24), 2); which[i], which[k] = which[k], which[i]
            def undo(w=which, o=old): w[:] = o
        new = build()
        if sorted(new) == sorted(cur):
            undo(); continue
        jn, cn = L.split(new, n)
        if tuple(len(c) for c in cn) != (10, 10, 4) or cn[0] + cn[1] + cn[2] != order:
            undo(); continue
        t = total(new, n, order); steps += 1
        if t >= best:
            if t > best: up += 1
            best = t; cur = new; kept += 1
        else: undo()
    r1 = C.row(cur, n, pairs=False); assert r1['total'] == best
    print('%s, seed %d, Z_%d: %d multisets counted exactly, %d moves kept, %d of them upward; the start has %d bad signings, the end %d (%+d against 3182924); the end %s: %s' % (
        kind, seed, n, steps + 1, kept, up, start, best, best - 3182924, sorted(cur), C.line(r1)), flush=True)
    print('%d s' % (time.time() - t0))
