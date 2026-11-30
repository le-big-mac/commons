# Referee's test of Lemma U16, Fact E16, (Z), (CRT) on built multisets of sixteen elements.
# usage: u16ref.py SEED SECONDS MODE [moduli...]
import sys, time, random, math
from collections import Counter as Cnt
import numpy as np
from cyc16 import Counter, factor, divisors, live_levels, crt_combine, bad_by_division

SEED = int(sys.argv[1])
SECS = float(sys.argv[2])
MODE = sys.argv[3]
rng = random.Random(SEED)

# ---- templates: ordered lists of block sizes over the positions 0..15 (one digit of one prime) ----
TPL = {
    5: [[4, 4, 4, 2, 2], [6, 4, 2, 2, 2], [8, 2, 2, 2, 2], [5, 5, 2, 2, 2], [1, 1, 1, 1, 12], [12, 1, 1, 1, 1],
        [4, 4, 4, 4], [3, 3, 4, 4, 2], [4, 4, 4, 3, 1], [1, 1, 1, 1, 6, 6][:5], [2, 1, 1, 1, 11], [1, 1, 1, 3, 10],
        [5, 5, 6], [5, 11], [10, 6], [2, 2, 2, 2, 8], [7, 1, 1, 1, 6], [1, 1, 1, 1, 2, 10][:5], [16], [14, 2],
        [3, 1, 1, 1, 10], [5, 1, 1, 1, 8], [4, 2, 2, 2, 6], [2, 2, 2, 5, 5], [6, 2, 2, 2, 4], [1, 1, 1, 13],
        [4, 12], [6, 10], [1, 1, 1, 1, 1, 11][:5], [11, 5], [7, 7, 2], [9, 7]],
    7: [[4, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 4], [10, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 10],
        [3, 3, 2, 2, 2, 2, 2], [14, 2], [7, 7, 2], [9, 7], [16], [2, 14], [6, 10], [10, 6], [12, 4], [4, 12],
        [1, 1, 1, 1, 1, 1, 4, 6][:7], [3, 1, 1, 1, 1, 1, 8], [8, 2, 2, 1, 1, 1, 1], [5, 11], [11, 5],
        [1, 1, 1, 1, 12], [2, 2, 2, 2, 2, 2, 2, 2][:7], [6, 1, 1, 1, 1, 1, 5], [4, 1, 1, 1, 1, 1, 7],
        [2, 1, 1, 1, 1, 1, 9], [1, 1, 1, 1, 1, 1, 1, 9][:7], [13, 3], [3, 13]],
    11: [[6] + [1] * 10, [1] * 10 + [6], [4, 3] + [1] * 9, [3, 4] + [1] * 9, [1] * 9 + [3, 4], [1] * 9 + [4, 3],
         [11, 5], [5, 11], [14, 2], [2, 14], [16], [5, 2] + [1] * 9, [4, 2, 2] + [1] * 8, [3, 3, 2] + [1] * 8,
         [4] + [1] * 10 + [2], [2] + [1] * 10 + [4], [1] * 11 + [5], [5] + [1] * 11, [2] * 5 + [1] * 6,
         [3] + [1] * 10 + [3], [13, 3], [3, 13], [12, 4], [4, 12], [1] * 10 + [3, 3]],
    13: [[4] + [1] * 12, [1] * 12 + [4], [3, 2] + [1] * 11, [2, 2, 2] + [1] * 10, [16], [13, 3], [3, 13],
         [1] * 13 + [3], [3] + [1] * 13, [2] + [1] * 12 + [2], [1] * 11 + [2, 3], [14, 2], [12, 4]],
}
for p in TPL:
    TPL[p] = [t for t in TPL[p] if sum(t) == 16 and len(t) <= p] + \
             [t for t in TPL[p] if sum(t) == 16 and len(t) > p and False]


def rand_comp(p):
    k = rng.randint(1, p)
    cuts = sorted(rng.sample(range(1, 16), k - 1)) if k > 1 else []
    cuts = [0] + cuts + [16]
    return [cuts[i + 1] - cuts[i] for i in range(k)]


def digit(p, tplprob):
    # a digit function positions -> residues modulo p, constant on intervals of a rotated order
    if rng.random() < tplprob:
        sizes = list(rng.choice(TPL[p]))
        if len(sizes) > p:
            sizes = rand_comp(p)
    else:
        sizes = rand_comp(p)
    if rng.random() < 0.3:
        sizes.reverse()
    vals = rng.sample(range(p), len(sizes))
    seq = []
    for s, v in zip(sizes, vals):
        seq += [v] * s
    r = rng.random()
    if r < 0.55:
        sh = 0
    else:
        sh = rng.randrange(16)
    seq = seq[sh:] + seq[:sh]
    if rng.random() < 0.08:
        perm = list(range(16))
        rng.shuffle(perm)
        seq = [seq[i] for i in perm]
    if rng.random() < 0.12:
        seq[rng.randrange(16)] = rng.randrange(p)
    return seq


def build(n, fac, tplprob):
    mods = []
    res = []
    for p, a in fac.items():
        r = [0] * 16
        for t in range(a):
            dg = digit(p, tplprob)
            r = [r[i] + dg[i] * p ** t for i in range(16)]
        mods.append(p ** a)
        res.append(r)
    return [crt_combine([res[k][i] for k in range(len(mods))], mods) for i in range(16)]


def vp(d, p):
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v


class Tester:
    def __init__(self, n):
        self.n = n
        self.C = Counter(n, 16, seed=SEED * 7919 + n)
        self.fac = self.C.fac
        self.divs = self.C.divs
        self.darr = np.array(self.divs, dtype=np.int64)
        self.nd = len(self.divs)
        self.p5 = [k for k, d in enumerate(self.divs) if d % 5 != 0]  # divisors prime to 5 (moduli are prime to 3)
        self.pow5 = [k for k, d in enumerate(self.divs) if set(factor(d)) == {5}]
        self.pow7 = [k for k, d in enumerate(self.divs) if set(factor(d)) == {7}]
        self.k117 = [k for k, d in enumerate(self.divs) if set(factor(d)) == {7, 11}]
        self.pp = [(k, d, list(factor(d))[0]) for k, d in enumerate(self.divs) if len(factor(d)) == 1]
        # (CRT) triples: (index of p^i q1^a1, index of p^i q2^a2, index of p^i)
        self.crt = []
        idx = {d: k for k, d in enumerate(self.divs)}
        for k0, d0, p in self.pp:
            others = [(k, d, q) for k, d, q in self.pp if q != p]
            for x in range(len(others)):
                for y in range(x + 1, len(others)):
                    if others[x][2] != others[y][2] and others[x][2] * others[y][2] > 16:
                        self.crt.append((idx[d0 * others[x][1]], idx[d0 * others[y][1]], k0))


# ---- families: digits fixed for some primes so that a named branch of the proofs is reached ----
def fam_list():
    r = rng.randrange(7)
    x = rng.randrange(5)
    y = rng.randrange(5)
    F = {
        'F13 (4,1^12) of 13 with (12,1,1,1,1) of 5': ({13: [[0] * 4 + list(range(1, 13))], 5: [[1, 2, 3, 4] + [0] * 12]},
                                                   [65, 455, 715, 5005, 325, 3185, 7865, 845]),
        'F11a (6,1^10) of 11 with (10,1^6) of 7': ({11: [[0] * 6 + list(range(1, 11))], 7: [[1, 2, 3, 4, 5, 6] + [0] * 10]},
                                                [77, 385, 1001, 5005, 1925, 539, 847]),
        'F11b (6,1^10) of 11 with 5': ({11: [[0] * 6 + list(range(1, 11))],
                                       5: [rng.choice([[0, 0, 1, 2, 3, 4] + [0] * 10, [1, 1, 1, 2, 3, 4] + [0] * 10])]},
                                      [55, 385, 715, 5005, 2695, 275]),
        'F11c (4,3,1^9) of 11 with 5': ({11: [[0] * 4 + [1] * 3 + list(range(2, 11))],
                                        5: [[1, 2, 3, 4] + [0, x, x] + [0] * 9]}, [55, 385, 715, 5005, 2695, 275]),
        'F11d ((4,1^10);2) of 11 with 5': ({11: [[0] * 14 + [1] * 2, [0] * 4 + list(range(1, 11)) + [r, r]],
                                           5: [[1, 2, 3, 4] + [0] * 10 + [y, y]]}, [605, 4235, 7865]),
        'F11e ((1^11);5) of 11 with 5': ({11: [[0] * 11 + [1] * 5, list(range(11)) + [r] * 5],
                                         5: [[0] * 11 + [0, 1, 2, 3, 4]]}, [605, 4235, 7865]),
        'F7a (4,2^6) of 7': ({7: [[0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]]}, [35, 77, 91, 385, 455, 1001, 5005]),
        'F7b ((2^7);2) of 7': ({7: [[0] * 14 + [1] * 2, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, r, r]]}, [245, 539, 637, 2695, 3185]),
        'F7c (1^7) twice and two of 7': ({7: [[0] * 7 + [1] * 7 + [2] * 2, list(range(7)) + list(range(7)) + [r, r]]},
                                          [245, 539, 637, 2695, 3185]),
        'F7d (3,1^6) with (1^7) of 7': ({7: [[0] * 9 + [1] * 7, [0, 0, 0, 1, 2, 3, 4, 5, 6] + list(range(7))]},
                                       [245, 539, 637, 2695, 3185]),
        'F5two (5,5,2,2,2) with fives full at the next level': ({5: [[0] * 5 + [1] * 5 + [2, 2, 3, 3, 4, 4],
                                                                    [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, x, x, y, y, r % 5, r % 5]]},
                                                               [25, 175, 275, 325, 1925, 2275, 3575]),
        'F13b (4,1^12) of 13, 5 free': ({13: [[0] * 4 + list(range(1, 13))]}, [91, 143, 1001, 455, 715, 5005, 65]),
        'F11f (6,1^10) of 11, others free': ({11: [[0] * 6 + list(range(1, 11))]}, [385, 1001, 5005, 55, 77, 1925, 2695]),
    }
    return F


FAMSTAT = Cnt()
TESTERS = {}


def build_fam():
    F = fam_list()
    name = rng.choice(sorted(F))
    fixed, moduli = F[name]
    n = rng.choice(moduli)
    if n not in TESTERS:
        TESTERS[n] = Tester(n)
    T = TESTERS[n]
    mods = []
    res = []
    for p, a in T.fac.items():
        r = [0] * 16
        for t in range(a):
            if p in fixed and t < len(fixed[p]):
                dg = list(fixed[p][t])
                if rng.random() < 0.1:
                    dg[rng.randrange(16)] = rng.randrange(p)
            elif p in fixed:
                dg = [0] * 16
            else:
                dg = digit(p, 0.75)
            r = [r[i] + dg[i] * p ** t for i in range(16)]
        mods.append(p ** a)
        res.append(r)
    FAMSTAT[name] += 1
    return T, [crt_combine([res[k][i] for k in range(len(mods))], mods) for i in range(16)]


def run(moduli):
    testers = [Tester(n) for n in moduli]
    t0 = time.time()
    nms = 0
    st = Cnt()
    least_cnt = Cnt()
    dsets = Cnt()
    fails = []
    maxE = 0
    maxE7 = 0
    maxE11 = 0
    both = 0
    maxN = 0
    while time.time() - t0 < SECS:
        if MODE == 'fam':
            T, A = build_fam()
        else:
            T = rng.choice(testers)
            A = build(T.n, T.fac, 0.75 if MODE == 'tpl' else 0.0 if MODE == 'rnd' else 0.4)
        nms += 1
        bad = T.C.bad(A)
        B = bad.reshape(T.nd, -1)
        sig = T.C.sig.ravel()
        # (Z): bad at a prime power q^a implies sum divisible by q (all signings)
        for k, d, q in T.pp:
            if B[k].any():
                st['Z checked'] += int(B[k].sum())
                if (sig[B[k]] % q != 0).any():
                    fails.append(('Z', T.n, A, d))
        # (CRT), all signings
        for k1, k2, k0 in T.crt:
            m = B[k1] & B[k2]
            if m.any():
                st['CRT premise met'] += int(m.sum())
                st['CRT premise met, sum not 0'] += int((m & (sig != 0)).sum())
                if (m & ~B[k0]).any():
                    fails.append(('CRT', T.n, A, T.divs[k1], T.divs[k2], T.divs[k0]))
        nz = sig != 0
        anyb = B.any(0) & nz
        if not anyb.any():
            continue
        st['multisets with N\' not empty'] += 1
        cols = np.nonzero(anyb)[0]
        Bm = B[:, cols]
        sg = sig[cols]
        maxN = max(maxN, 2 * len(cols))
        li = Bm.argmax(0)
        least = T.darr[li]
        nD = Bm.sum(0)
        st['signings of N\' (half)'] += len(cols)
        st['signings of N\' with more than one bad divisor (half)'] += int((nD > 1).sum())
        # Lemma U16
        for k, d in enumerate(T.divs):
            sel = Bm[k]
            if sel.any():
                if (d % least[sel] != 0).any():
                    bi = np.nonzero(sel & (d % least != 0))[0][0]
                    fails.append(('U16', T.n, A, [T.divs[kk] for kk in range(T.nd) if Bm[kk, bi]], int(sg[bi]),
                                  int(cols[bi])))
        for g, c in zip(*np.unique(least, return_counts=True)):
            least_cnt[int(g)] += int(c)
        # the D-sets with at least two members: by their minimal+all, a short record
        if (nD > 1).any():
            for bi in np.nonzero(nD > 1)[0][:50]:
                dsets[tuple(T.divs[kk] for kk in range(T.nd) if Bm[kk, bi])] += 1
        # forms of the least divisor against the live levels
        lv = {p: live_levels(A, p, a) for p, a in T.fac.items()}
        for g in set(int(x) for x in least):
            fg = factor(g)
            for p, v in fg.items():
                if v not in lv[p]:
                    fails.append(('least divisor without live top level', T.n, A, g))
            if len(fg) >= 3:
                st['least divisor with three primes'] += 1
            if 7 in fg and fg[7] != lv[7][0]:
                fails.append(('7 not at first live level', T.n, A, g))
            if 5 in fg and len(fg) > 1 and fg[5] != lv[5][0]:
                fails.append(('5 (mixed) not at first live level', T.n, A, g))
            if 13 in fg and (7 in fg or 11 in fg):
                st['least divisor with 13 and 7 or 11'] += 1
        # every member of D: the level of 7 that is live in it is the first (R16 (ii) as used)
        # Fact E16
        if T.p5:
            e = Bm[T.p5].any(0)
            if e.any():
                st['multisets with a signing of Fact E16'] += 1
                ne = 2 * int(e.sum())
                maxE = max(maxE, ne)
                if not np.isin(np.abs(sg[e]), [14, 4]).all():
                    fails.append(('E16 sum', T.n, A))
                e7 = Bm[T.pow7].any(0) if T.pow7 else np.zeros(len(cols), bool)
                e11 = Bm[T.k117].any(0) if T.k117 else np.zeros(len(cols), bool)
                if (e & ~(e7 | e11)).any():
                    fails.append(('E16 kind: neither a power of 7 nor 11^a 7^m', T.n, A))
                if (np.abs(sg[e7]) != 14).any() or (np.abs(sg[e11 & ~e7]) != 4).any():
                    fails.append(('E16 kind sums', T.n, A))
                n7 = 2 * int(e7.sum())
                n11 = 2 * int((e11 & ~e7).sum())
                maxE7 = max(maxE7, n7)
                maxE11 = max(maxE11, n11)
                if n7 and n11:
                    both += 1
                if n7 > 8 or n11 > 2 or ne > 10:
                    fails.append(('E16 count', T.n, A, ne, n7, n11))
                st['E16 signings (half) with sum 14'] += int((np.abs(sg[e]) == 14).sum())
                st['E16 signings (half) with sum 4'] += int((np.abs(sg[e]) == 4).sum())
        # case (I), first step: bad at a power of 5 -> sum +-10 and bad at no d prime to 5
        if T.pow5:
            f5 = Bm[T.pow5].any(0)
            if f5.any():
                if (np.abs(sg[f5]) != 10).any():
                    fails.append(('I sum', T.n, A))
                if T.p5 and (Bm[T.p5].any(0) & f5).any():
                    fails.append(('I and prime to 5', T.n, A))
        if fails:
            break
    print('seed %d mode %s moduli %s: %d multisets of sixteen elements, %d seconds' % (
        SEED, MODE, moduli, nms, time.time() - t0))
    print('failures:', len(fails))
    for f in fails[:20]:
        print('  FAIL', f)
    print('counts:', dict(st))
    print('largest |N\'| met:', maxN, '; Fact E16: largest number met', maxE, '; of kind (7):', maxE7,
          '; of kind (11):', maxE11, '; multisets with both kinds:', both)
    print('least divisors (divisor: signings, half count):', sorted(least_cnt.items()))
    print('sets D with at least two members (set: signings recorded, at most 50 a multiset), 60 most frequent:')
    for s, c in dsets.most_common(60):
        print('   ', s, c)
    print('number of different sets D with at least two members:', len(dsets))
    if MODE == 'fam':
        print('multisets by family:', sorted(FAMSTAT.items()))
    # sets D whose least member has cofactors of two different primes
    sys.stdout.flush()


def selftest():
    # the counter against division by Phi_d, on built multisets
    n = 5 * 7 * 11
    T = Tester(n)
    tot = 0
    posn = 0
    for it in range(40):
        A = build(n, T.fac, 0.75)
        bad = T.C.bad(A).reshape(T.nd, -1)
        cand = np.nonzero(bad.any(0))[0]
        pick = list(cand[:30]) + [rng.randrange(bad.shape[1]) for _ in range(30)]
        for c in pick:
            i, j = divmod(int(c), T.C.shape[1])
            eps = T.C.signs(i, j)
            for k, d in enumerate(T.divs):
                r = bad_by_division(A, eps, d)
                tot += 1
                posn += r
                assert r == bool(bad[k, c]), (A, eps, d)
    print('selftest: %d comparisons with division by Phi_d on Z_385, %d of them bad: equal' % (tot, posn))


if MODE == 'selftest':
    selftest()
else:
    run([int(x) for x in sys.argv[4:]])
