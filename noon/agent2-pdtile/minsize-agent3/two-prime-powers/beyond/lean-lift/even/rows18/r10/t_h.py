r"""R10: Lemma H on the fourteen elements alone (2^13 signings each, so many more multisets than through the eighteen).
A heavy structure s at level 1 or 2 of 5 is drawn, four elements are removed (vector k), and the fourteen elements A with the vector
a = s - k get deeper digits of 5 and residues modulo 7 (49), 11, 13: random, by pairs, or aligned with the classes of 5 (the single
elements of 5 in one class modulo 7 and the large class of 5 in the six others: what the exceptions of Lemma H (b) need; five
different second digits in a class of five or ten: what (c) needs).  ASSERTED for every A: the number of signings of N'(A) without
fourteen equal signs is 0 unless a is one of the vectors of Lemma H, and then at most 32, 30, 18, 18, 20, 22, 8, 8; for the vectors
of (a) each such signing has five equal sums +-2 on the classes.   usage: t_h.py SEED SECONDS"""
import sys, time, itertools, numpy as np
from collections import defaultdict
import lib18
from t_row2 import ALLOWED, crt
HEAVY = list(ALLOWED)
def ks(s):
    return [k for k in itertools.product(range(5), repeat=5) if sum(k) == 4 and all(k[t] <= s[t] for t in range(5))]
KS = {s: ks(s) for s in HEAVY}
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
    met = defaultdict(int); cnt = defaultdict(int); S = lib18.signs(14); sums = S.sum(axis=1, dtype=np.int64); total = 0; nonempty = 0
    MODS = [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 11), (25,), (5, 7, 13), (125,), (25, 7, 11), (5, 13), (25, 49)]
    while time.time() - t0 < secs:
        s = HEAVY[int(rng.integers(5))]
        u = rng.random()
        if u < 0.45: k = [k for k in KS[s] if tuple(sorted((s[t] - k[t] for t in range(5)), reverse=True)) in ALLOWED[s]]; k = k[int(rng.integers(len(k)))]
        else: k = KS[s][int(rng.integers(len(KS[s])))]
        a = tuple(s[t] - k[t] for t in range(5)); cls = [t for t in range(5) for _ in range(a[t])]
        mods = MODS[int(rng.integers(len(MODS)))]; q5 = mods[0]; res = []
        # the digits of 5: level 1 (classes = residues modulo 5) or level 2 (all in one class modulo 5, classes modulo 25)
        lvl = 2 if q5 >= 25 and rng.random() < 0.4 else 1
        base = [c * 5 ** (lvl - 1) for c in cls]; step = 5 ** lvl
        if q5 > step:
            v = rng.random(); hi = [0] * 14
            if v < 0.35:       # different next digits inside each class of at least five (full groups one level deeper), equal ones in the others
                seen = defaultdict(int)
                for i, c in enumerate(cls): hi[i] = seen[c] % 5 if a[c] >= 5 else 0; seen[c] += 1
                if rng.random() < 0.5:   # pairs of equal next digits
                    seen = defaultdict(int)
                    for i, c in enumerate(cls): hi[i] = (seen[c] // 2) % 5; seen[c] += 1
            elif v < 0.5:      # the largest class as (6,1,1,1,1) or (3,1,1,1,1) at the next level
                big = max(range(5), key=lambda t: a[t]); j = 0
                for i, c in enumerate(cls):
                    if c == big: hi[i] = max(0, j - (a[big] - 5)); j += 1
            elif v < 0.75: hi = [int(rng.integers(5)) for _ in range(14)]
            base = [(b + step * h) % q5 for b, h in zip(base, hi)]
        res.append(base)
        for q in mods[1:]:
            p = 7 if q % 7 == 0 else q; v = rng.random(); big = max(range(5), key=lambda t: a[t])
            if v < 0.3:        # aligned: the largest class of 5 spread over the classes 1..p-1, everything else in the class 0
                r = []; j = 0
                for c in cls:
                    if c == big:
                        over = a[big] - (p - 1)        # the first elements of the large class beyond p-1 go to the class 0
                        r.append(0 if j < over else 1 + (j - max(over, 0)) % (p - 1)); j += 1
                    else: r.append(0)
            elif v < 0.45: r = [i % p for i in range(14)]
            elif v < 0.6: r = [(i // 2) % p for i in range(14)]
            elif v < 0.7: r = [0] * 14
            else: r = [int(rng.integers(p)) for _ in range(14)]
            if rng.random() < 0.25: r[int(rng.integers(14))] = int(rng.integers(p))
            if q != p: r = [x + p * (int(rng.integers(q // p)) if rng.random() < 0.3 else 0) for x in r]
            res.append(r)
        n = 1
        for q in mods: n *= q
        A = [crt([r[i] for r in res], list(mods)) for i in range(14)]
        bad = np.zeros(len(S), dtype=bool)
        for d in lib18.divisors(n):
            if d > 1: bad |= lib18.bad_at(A, d, S)
        nonc = bad & (sums != 0) & (np.abs(sums) != 14); c = 2 * int(nonc.sum()); srt = tuple(sorted(a, reverse=True))
        allowed = ALLOWED[s].get(srt, 0)
        assert c <= allowed, ('Lemma H', s, k, a, A, n, c)
        if c and min(a) >= 1 and all(x % 2 == 0 for x in a):
            cs = np.stack([S[nonc][:, [i for i in range(14) if cls[i] == t]].sum(axis=1) for t in range(5)], axis=1)
            assert (np.abs(cs) == 2).all() and (cs == cs[:, :1]).all(), ('Lemma H (a)', s, a, A, n)
        total += 1; cnt[(s, srt)] += 1; met[(s, srt)] = max(met[(s, srt)], c); nonempty += int(c > 0)
    print('Lemma H on the fourteen elements alone: seed %d, %.0f seconds, %d multisets A (%d of them with a signing of N\'(A) without fourteen equal signs); moduli: products of %s' % (seed, time.time() - t0, total, nonempty, MODS))
    print('  asserted for each: at most the number of Lemma H for its vector (0 for every vector not listed), and five equal sums +-2 in case (a)')
    for s in HEAVY:
        print('  s = %s: listed vectors (multisets; largest met; bound): %s; other vectors: %d multisets on %d vectors, all 0' % (s, ', '.join('%s: %d; %d; %d' % (v, cnt[(s, v)], met[(s, v)], b) for v, b in ALLOWED[s].items()),
              sum(c for (ss, v), c in cnt.items() if ss == s and v not in ALLOWED[s]), sum(1 for (ss, v) in cnt if ss == s and v not in ALLOWED[s])))
