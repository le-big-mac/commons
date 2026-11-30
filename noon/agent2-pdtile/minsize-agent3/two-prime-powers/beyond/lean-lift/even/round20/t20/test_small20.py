"""T20: tests of Fact E14, Lemma A15 and Lemma L7' by exact counts.  usage: test_small20.py SEED SECONDS e14|a15|l7
e14: multisets of fourteen elements on moduli prime to 15; ASSERTED: every signing outside F_0 that is bad at some
     divisor has fourteen equal signs.
a15: multisets of fifteen elements on Z_25, Z_125, Z_625 (and with a factor 7); ASSERTED: at most 924 signings are bad
     at a power of 5, and at most one level k has a signing bad at 5^k.
l7:  multisets of twenty elements on Z_49, Z_245, Z_343, Z_1715; ASSERTED: no signing is bad at a divisor d with
     7^l' || d for a live level l' of 7 above the first live level."""
import sys, time, random
import numpy as np
import lib20, fast20
from tables20 import T5_15, top
seed, secs, what = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); t0 = time.time(); nb = 0; note = {}
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def pal_multiset(n, m, pairs):
    qs = [q for p, q in lib20.ppfac(n)]; pal = {q: rng.sample(range(q), rng.randint(1, min(q, 8))) for q in qs}; B = []
    while len(B) < m:
        x = crt([(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in qs])
        B += [x] * (2 if pairs and len(B) + 2 <= m and rng.random() < 0.8 else 1)
    return B
def live_levels(B, p, n):
    out = []; i = 1
    while n % p ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(v) == p for v in groups.values()): out.append(i)
        i += 1
    return out
while time.time() - t0 < secs:
    r = rng.random()
    if what == 'e14':
        n = rng.choice([7, 49, 77, 91, 143, 539, 1001, 343, 119])
        if r < 0.25 and n % 7 == 0:        # (2^7), or two groups (1^7), at a level of 7, other residues by palette
            qs = [q for p, q in lib20.ppfac(n)]; q7 = [q for q in qs if q % 7 == 0][0]; rest = [q for q in qs if q % 7]
            if q7 >= 49 and rng.random() < 0.5: base = [a + 7 * j for a in rng.sample(range(7), 2) for j in range(7)]
            else: base = [j * (q7 // 7) + rng.randrange(q7 // 7) for j in range(7) for _ in (0, 1)]
            pal = {q: rng.sample(range(q), rng.randint(1, 3)) for q in rest}
            B = [crt([(q7, b)] + [(q, rng.choice(pal[q])) for q in rest]) for b in base]
            if rng.random() < 0.4: B[rng.randrange(14)] = rng.randrange(n)
        else: B = pal_multiset(n, 14, rng.random() < 0.6)
        A = lib20.signs(14); bad = np.zeros(len(A), dtype=bool)
        for d in lib20.divisors(n):
            if d > 1: bad |= lib20.bad_at(B, d, A)
        out = bad & (A.sum(axis=1, dtype=np.int64) != 0)
        assert not out[1:].any(), (B, n)
        note['outside F_0 (fourteen equal signs)'] = note.get('outside F_0 (fourteen equal signs)', 0) + int(out[0])
    elif what == 'a15':
        n = rng.choice([25, 125, 625, 175, 875])
        if r < 0.5:
            (groups, R), v = rng.choice(top(T5_15, 30)); q5 = [q for p, q in lib20.ppfac(n) if q % 5 == 0][0]; base = []; lev = rng.randrange(1, 3) if q5 > 25 else 1
            for gi, g in enumerate(groups):
                cls = rng.sample(range(5), 5)
                for c, k in zip(cls, g):
                    hi = rng.randrange(q5 // 5 ** lev)
                    for _ in range(k): base.append((gi * 5 ** (lev - 1) + c * 5 ** (lev - 1) * (1 if lev == 1 else 1) + 5 ** lev * (hi if rng.random() < 0.8 else rng.randrange(q5 // 5 ** lev))) % q5)
            base += [rng.randrange(q5) for _ in range(15 - len(base))]; base = base[:15]
            B = [crt([(q5, b)] + ([(7, rng.randrange(2))] if n % 7 == 0 else [])) for b in base]
        else: B = pal_multiset(n, 15, rng.random() < 0.5)
        A = lib20.signs(15); bad = np.zeros(len(A), dtype=bool); levels = 0; k = 1
        while n % 5 ** k == 0:
            b = lib20.bad_at(B, 5 ** k, A); levels += int(b.any()); bad |= b; k += 1
        c = 2 * int(bad.sum()); assert c <= 924 and levels <= 1, (B, n, c, levels)
        note['largest |P5|'] = max(note.get('largest |P5|', 0), c)
    else:
        n = rng.choice([49, 245, 343, 1715, 49, 245])
        q7 = [q for p, q in lib20.ppfac(n) if q % 7 == 0][0]; rest = [q for p, q in lib20.ppfac(n) if q % 7]
        if r < 0.6:                    # the three structures of the proof at level 1 (on Z_343 also at level 2), the big class a full group one level up
            s = rng.choice([(8, 2, 2, 2, 2, 2, 2), (7, 3, 2, 2, 2, 2, 2), (7, 2, 2, 2, 2, 2, 2)]); cls = rng.sample(range(7), 7); base = []
            for c, k in zip(cls, s):
                if k >= 7: hi = list(range(7)) + [rng.randrange(7)] * (k - 7)
                elif rng.random() < 0.7: hi = [rng.randrange(7)] * k
                else: hi = [rng.randrange(7) for _ in range(k)]
                base += [c + 7 * a for a in hi]
            while len(base) < 20: base.append(rng.randrange(49))
            if q7 == 343: base = [(b * 7 + rng.randrange(1)) % 343 if rng.random() < 0.9 else rng.randrange(343) for b in base] if rng.random() < 0.5 else [b + 49 * rng.randrange(7) for b in base]
            pal = {q: rng.sample(range(q), rng.randint(1, 3)) for q in rest}; memo = {}
            B = [crt([(q7, b)] + [(q, memo.setdefault((b, q), rng.choice(pal[q]))) for q in rest]) for b in base]
        else: B = pal_multiset(n, 20, rng.random() < 0.7)
        ll = live_levels(B, 7, n)
        if len(ll) >= 2:
            ds = [d for d in lib20.divisors(n) if any(d % 7 ** l == 0 and d % 7 ** (l + 1) != 0 for l in ll[1:])]
            bs = fast20.bad_sets(B, n, ds)
            assert not any(bs[d].any() for d in ds), (B, n, ll)
            note['multisets with two live levels of 7'] = note.get('multisets with two live levels of 7', 0) + 1
    nb += 1
print('%s seed %d: %d multisets in %.0f seconds, no assertion failed; %s' % (what, seed, nb, time.time() - t0, note))
