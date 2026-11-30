"""R14a: tests of Lemma V (sixteen elements) and of Statement 10+ (ten elements).  Exact counts (lib18.bad_at).
part V:  A of sixteen elements, all in one class modulo 5^(i-1), meeting all five classes modulo 5^i (i = 1 or 2), two of
         these classes with 3 or 5 elements together.  ASSERT |N'(A)| <= 10.  The residues modulo 7, 11, 13 from the templates
         of tmpl16.py or by blocks, so that N'(A) is not empty in many cases.
part 10: D of ten elements on Z_(3^k m) with a random 3-tree.  ASSERT |(II(D) u III(D)) outside F0(D)| <= 38 and |N'(D)| <= 2.
usage: small16.py SEED SECONDS V|10"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18, tmpl16
seed, secs, part = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n, n
def parts5(total):
    out = []
    def rec(left, k, cur):
        if k == 1:
            if 1 <= left <= (cur[-1] if cur else left): out.append(tuple(cur + [left]))
            return
        for x in range(min(left - (k - 1), cur[-1] if cur else left), 0, -1): rec(left - x, k - 1, cur + [x])
    rec(total, 5, []); return out
t0 = time.time(); cnt = 0
if part == 'V':
    A16 = lib18.signs(16); SUM = A16.sum(axis=1, dtype=np.int64)
    SZ = [s for s in parts5(16) if any(s[a] + s[b] in (3, 5) for a in range(5) for b in range(a + 1, 5))]
    mx = 0; hist = Counter(); bysz = Counter()
    while time.time() - t0 < secs:
        s = rng.choice(SZ); lev = rng.choice([1, 1, 2]); idx = list(range(16)); rng.shuffle(idx); r5 = [0] * 16; k = 0
        for c, sz in enumerate(s):
            for b in idx[k:k + sz]: r5[b] = c
            k += sz
        if lev == 2: r5 = [5 * x + 2 for x in r5]; q5 = 25
        elif rng.random() < 0.4: r5 = [x + 5 * rng.randrange(5) for x in r5]; q5 = 25
        else: q5 = 5
        mods = [q5]; res = [r5]
        t = tmpl16.draw(rng); perm = list(range(16)); rng.shuffle(perm)
        for q in sorted(t):
            if q % 5 == 0: continue
            if rng.random() < 0.8:
                pm = perm if rng.random() < 0.5 else idx
                mods.append(q); res.append([t[q][pm[b]] for b in range(16)])
        if rng.random() < 0.5 and all(q % 7 for q in mods):
            st = rng.choice([(4, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (16,)]); pm = list(range(16)); rng.shuffle(pm); r7 = [0] * 16; k = 0
            for c, sz in enumerate(st):
                for b in pm[k:k + sz]: r7[b] = c % 7
                k += sz
            mods.append(7); res.append(r7)
        A, n = zip(*[crt([res[i][b] for i in range(len(mods))], mods) for b in range(16)]); A = list(A); n = n[0]
        assert len(set(a % (q5 // 5) for a in A)) == 1 and tuple(sorted(Counter(a % q5 for a in A).values(), reverse=True)) == s if q5 == 5 or lev == 2 else True
        Nv = np.zeros(len(A16), dtype=bool)
        for d in lib18.divisors(n):
            if d > 1: Nv |= lib18.bad_at(A, d, A16)
        npr = 2 * int((Nv & (SUM != 0)).sum()); cnt += 1; hist[npr] += 1; mx = max(mx, npr); bysz[s] = max(bysz[s], npr)
        assert npr <= 10, ('Lemma V', A, n, s, npr)
    print('seed %d part V: %d multisets of sixteen elements (one full group at a level of 5, two classes with 3 or 5 elements together), %.0f seconds; asserted |N\'| <= 10 for each' % (seed, cnt, time.time() - t0))
    print('values of |N\'| met (value: multisets): %s; largest by sizes (those above 0): %s' % (sorted(hist.items()), sorted((k, v) for k, v in bysz.items() if v)))
elif part == 'V5':
    # Lemma V': sixteen elements, one group (5,5,2,2,2) at level 1 of 5 (elements 0..4, 5..9 the fives; 10..15 the three pairs).
    # second digits: the fives as full groups (1^5) and the pairs congruent (the 16 signings of Lemma R16 (i)), or random;
    # modulo 7: both fives on the residues 0..4 and every pair on 5, 6 (the 2 signings of the case k = i), or (4,2^6) (8 signings), or others
    A16 = lib18.signs(16); SUM = A16.sum(axis=1, dtype=np.int64); hist = Counter()
    while time.time() - t0 < secs:
        r5 = [0] * 5 + [1] * 5 + [2, 2, 3, 3, 4, 4]; mods = []; res = []
        h = rng.random()
        if h < 0.5: r5 = [r5[b] + 5 * (b % 5 if b < 10 else rng.choice([0, 0, 0, 1])) for b in range(16)]; mods.append(25)
        elif h < 0.7: r5 = [r5[b] + 5 * rng.randrange(5) for b in range(16)]; mods.append(25)
        else: mods.append(5)
        res.append(r5)
        h = rng.random()
        if h < 0.35: r7 = [0, 1, 2, 3, 4] * 2 + [5, 6] * 3
        elif h < 0.6: pm = rng.sample(range(16), 16); r7 = [0] * 16; st = (4, 2, 2, 2, 2, 2, 2); k = 0
        else: r7 = None
        if h >= 0.35 and h < 0.6:
            for c, sz in enumerate(st):
                for b in pm[k:k + sz]: r7[b] = c
                k += sz
        if r7 is not None:
            if rng.random() < 0.2: r7[rng.randrange(16)] = rng.randrange(7)
            mods.append(7); res.append(r7)
        if rng.random() < 0.3:
            t = tmpl16.draw(rng)
            for q in sorted(t):
                if q % 5 and all(q % x and x % q for x in mods): mods.append(q); res.append(list(t[q]))
        A, n = zip(*[crt([res[i][b] for i in range(len(mods))], mods) for b in range(16)]); A = list(A); n = n[0]
        assert tuple(sorted(Counter(a % 5 for a in A).values(), reverse=True)) == (5, 5, 2, 2, 2)
        Nv = np.zeros(len(A16), dtype=bool)
        for d in lib18.divisors(n):
            if d > 1: Nv |= lib18.bad_at(A, d, A16)
        npr = 2 * int((Nv & (SUM != 0)).sum()); cnt += 1; hist[npr] += 1
        assert npr <= 28, ('Lemma V prime', A, n, npr)
    print('seed %d part V5: %d multisets of sixteen elements that are one group (5,5,2,2,2) at level 1 of 5, %.0f seconds; asserted |N\'| <= 28 for each' % (seed, cnt, time.time() - t0))
    print('values of |N\'| met (value: multisets): %s' % sorted(hist.items()))
else:
    A10 = lib18.signs(10); SUM = A10.sum(axis=1, dtype=np.int64); F0 = SUM == 0
    def v3(d):
        v = 0
        while d % 3 == 0: d //= 3; v += 1
        return v
    def tree(size, depth, maxd):
        if size <= 1 or depth >= maxd or rng.random() < 0.08: return [0] * size
        r = rng.random()
        if size >= 6 and size % 2 == 0 and r < 0.5: parts = [size - 4, 2, 2]
        else:
            opts = [(a, b, size - a - b) for a in range(size + 1) for b in range(size - a + 1) if max(a, b, size - a - b) < size]
            parts = list(rng.choice(opts))
        digs = [0, 1, 2]; rng.shuffle(digs); out = []
        for p, dg in zip(parts, digs): out += [dg + 3 * x for x in tree(p, depth + 1, maxd)]
        return out
    mx = Counter(); hist = Counter()
    while time.time() - t0 < secs:
        k3 = rng.choice([2, 3, 4]); r3 = [x % 3 ** k3 for x in tree(10, 0, k3)]
        if rng.random() < 0.5:   # pairs stay together where the tree allows
            pass
        mods = [3 ** k3]; res = [r3]
        if rng.random() < 0.85:
            st = rng.choice([(2, 2, 2, 2, 2), (6, 1, 1, 1, 1), (4, 2, 2, 2), (4, 2, 2, 1, 1), (10,), (5, 5), (3, 3, 2, 1, 1), (2, 2, 2, 2, 1, 1), (4, 4, 2), (6, 4)]); pm = sorted(range(10), key=lambda b: (r3[b], rng.random())) if rng.random() < 0.6 else rng.sample(range(10), 10)
            r5 = [0] * 10; k = 0
            for c, sz in enumerate(st):
                for b in pm[k:k + sz]: r5[b] = c % 5
                k += sz
            mods.append(5); res.append(r5)
        if rng.random() < 0.5:
            mods.append(7); res.append([rng.randrange(3) if rng.random() < 0.6 else rng.randrange(7) for _ in range(10)])
        D, n = zip(*[crt([res[i][b] for i in range(len(mods))], mods) for b in range(10)]); D = list(D); n = n[0]
        j0 = None; j = 1
        while n % 3 ** j == 0:
            c = Counter(b % 3 ** j for b in D)
            if len(c) > 1: j0 = j; cl = c; break
            j += 1
        if j0 is None: continue
        Nv = np.zeros(len(A10), dtype=bool); X = Nv.copy()
        for d in lib18.divisors(n):
            v = v3(d)
            if 0 < v < j0: continue
            b = lib18.bad_at(D, d, A10)
            if v == 0: Nv |= b
            else: X |= b
        x = 2 * int((X & ~F0).sum()); npr = 2 * int((Nv & ~F0).sum()); s = tuple(sorted(cl.values(), reverse=True)); cnt += 1
        assert x <= 38 and npr <= 2, ('Statement 10+', D, n, s, x, npr)
        mx[s] = max(mx[s], x); hist[x] += 1
    print('seed %d part 10: %d multisets of ten elements with a 3-split, %.0f seconds; asserted |(II u III) outside F0| <= 38 and |N\'| <= 2 for each' % (seed, cnt, time.time() - t0))
    print('largest |(II u III) outside F0| met, by 3-split: %s' % sorted(mx.items(), key=lambda kv: -kv[1]))
