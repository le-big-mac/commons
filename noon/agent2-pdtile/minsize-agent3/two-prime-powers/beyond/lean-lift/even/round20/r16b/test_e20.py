"""R16b: Lemma E20 against exact counts: multisets of twenty elements on moduli prime to 15.
usage: test_e20.py SEED SECONDS
For each multiset, exactly over all signings: E = the signings outside F0 bad at some divisor > 1 of the modulus;
E7 = those bad at some power of 7 (> 1); EX = E \\ E7.   ASSERTED: |E| <= 128; |EX| <= 26; EX or E7 is empty;
for the pure structures of 7 that are built: |E7| equals the number of tables20.py for the structure (when R = 0).
Kinds of multisets: 'pure7' (one or two full groups at a level of 7, on Z_7, Z_49 or Z_343), 'k11' (a full group at
the level of 11 with single elements all congruent modulo 7, the other subclasses laid modulo 7 so that signings can
exist; on Z_77 or Z_847), 'k13' (the same for 13, on Z_91), 'rand' (random, with repeated elements, on Z_77, Z_91, Z_539, Z_1001)."""
import sys, time, random, math
import numpy as np
from collections import Counter
import lib18
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
A = lib18.signs(20); S20 = A.sum(axis=1, dtype=np.int64); F0 = S20 == 0
def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def counts(B, n):
    E = np.zeros(len(A), dtype=bool); E7 = E.copy()
    for d in lib18.divisors(n):
        if d == 1: continue
        b = lib18.bad_at(B, d, A) & ~F0; E |= b
        if 7 ** round(math.log(d) / math.log(7)) == d: E7 |= b
    return 2 * int(E.sum()), 2 * int(E7.sum()), 2 * int((E & ~E7).sum())
PURE = [((4, 4, 4, 2, 2, 2, 2), 128), ((6, 4, 2, 2, 2, 2, 2), 120), ((8, 2, 2, 2, 2, 2, 2), 112), ((7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 70), ((5, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 60), ((5, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1), 60), ((3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 54)]
def build():
    kind = rnd.choice(['pure7', 'pure7', 'k11', 'k11', 'k11', 'k13', 'rand'])
    if kind == 'pure7':
        g, want = rnd.choice(PURE)
        if len(g) == 7:
            lvl = rnd.choice([1, 2]); perm = rnd.sample(range(7), 7); B = []
            for r, sz in zip(perm, g): B += [(r if lvl == 1 else 7 * r + 3) + (49 * rnd.randrange(7) if rnd.random() < 0.3 else 0)] * sz if lvl == 1 else [7 * r + 3] * sz
            n = 343 if lvl == 1 else 49
            if lvl == 1: B = [b % 343 for b in B]
        else:           # two full groups at level 2 of 7, in two classes modulo 7
            B = []; p1 = rnd.sample(range(7), 7); p2 = rnd.sample(range(7), 7)
            for r, sz in zip(p1, g[:7]): B += [7 * r + 1] * sz
            for r, sz in zip(p2, g[7:]): B += [7 * r + 2] * sz
            n = 49
        return kind, B, n, want
    if kind == 'k11':
        struct = rnd.choice([((10,), 0), ((6, 5), 0), ((8, 3), 0), ((6, 3, 3), 0), ((8,), 2), ((6, 3), 2), ((6,), 4), ((3,), 7), ((), 9)])
        big, R = struct; k = 11 - len(big); cls = rnd.sample(range(11), 11); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
        E = [(cls[len(big) + t], r0) for t in range(k)]
        for t, sz in enumerate(big):
            if sz == 3: pat = [r0, oth[0], oth[0]]
            elif sz == 5: pat = [r0, oth[0], oth[0], oth[1], oth[1]]
            elif sz == 6: pat = oth[:6]
            elif sz == 8: pat = rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
            elif sz == 10: pat = rnd.choice([[r0] * 4 + oth[:6], [r0, r0, oth[0], oth[0], oth[0]] + oth[1:6], oth[:6] + [oth[0], oth[0], oth[1], oth[1]]])
            if rnd.random() < 0.15: pat[rnd.randrange(len(pat))] = rnd.randrange(7)     # sometimes spoil the pattern
            E += [(cls[t], r) for r in pat]
        if R == 0: return kind, [crt(e, [11, 7]) for e in E], 77, None
        # R > 0: G in the class 0 modulo 11 at level 2 (Z_121), the others in the class 1 modulo 11, in subclasses of even size (or seven, or nine)
        B = [crt((11 * c, r), [121, 7]) for c, r in E]
        if R == 2: a = rnd.randrange(7); c = rnd.randrange(11); B += [crt((11 * c + 1, a), [121, 7])] * 2
        elif R == 4:
            c = rnd.randrange(11); a, b = rnd.randrange(7), rnd.randrange(7); B += [crt((11 * c + 1, a), [121, 7])] * 2 + [crt((11 * (c if rnd.random() < 0.5 else (c + 1) % 11) + 1, b), [121, 7])] * 2
        elif R == 7: c = rnd.randrange(11); B += [crt((11 * c + 1, r), [121, 7]) for r in range(7)]
        elif R == 9: c = rnd.randrange(11); B += [crt((11 * c + 1, r), [121, 7]) for r in range(7)] + [crt((11 * c + 1, 0), [121, 7])] * 2
        return kind, B, 847, None
    if kind == 'k13':
        big = rnd.choice([(8,), (6, 3)]); k = 13 - len(big); cls = rnd.sample(range(13), 13); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
        E = [(cls[len(big) + t], r0) for t in range(k)]
        for t, sz in enumerate(big):
            pat = [r0, oth[0], oth[0]] if sz == 3 else oth[:6] if sz == 6 else rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
            E += [(cls[t], r) for r in pat]
        return kind, [crt(e, [13, 7]) for e in E], 91, None
    n = rnd.choice([77, 91, 539, 1001]); m = rnd.choice([10, 12, 14, 20]); base = [rnd.randrange(n) for _ in range(m)]
    B = [base[i % m] for i in range(20)]
    return kind, B, n, None
cnt = Counter(); mx = {}; fails = 0
while time.time() - t0 < secs:
    kind, B, n, want = build()
    assert len(B) == 20, (kind, len(B))
    e, e7, ex = counts(B, n); cnt[kind] += 1
    ok = e <= 128 and ex <= 26 and (ex == 0 or e7 == 0) and (want is None or e7 == want)
    if not ok: fails += 1; print('FAIL', kind, B, n, e, e7, ex, want, flush=True)
    for key, val in ((kind + ': E', e), (kind + ': E7', e7), (kind + ': EX', ex)):
        if key not in mx or val > mx[key][0]: mx[key] = (val, B, n)
    if ex > 0: cnt[kind + ' with EX > 0'] += 1
print('seed %d: multisets counted exactly: %s; failures: %d; seconds %.0f' % (seed, dict(cnt), fails, time.time() - t0))
for key in sorted(mx): print('largest %s: %d at %s on Z_%d' % (key, mx[key][0], mx[key][1], mx[key][2]))
