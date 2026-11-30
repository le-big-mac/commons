"""R1244, after the reports: tests of Lemma S44+ (the second referee's E1), of Lemma III44 (the first referee's E3) and of
Theorem R44 (the two together) on multisets B of twenty elements with first split (12,4,4) that are one full group
(4,4,4,4,4) at a level of 5.  Pieces by p20.pieces(check=True) (all 2^20 signings; the assertions of Lemmas III12, W16 (1)).
ASSERTED here for every multiset: B is (4,4,4,4,4) at 5 (by its classes); |S'| <= 160; |S'| <= 44 unless Y and Z both
have two elements in each of two classes; |S'| + |N'(B)| <= 2338; |III outside F_0 and N'| <= 5216 if |O*(C)| = 146 and
<= 5184 otherwise; bad outside F_0 <= 33888 (and <= 33856 if |O*(C)| <= 144).
KIND s: moduli 3m (III empty), every kind of position of Y and Z; KIND c: whole moduli, the class of twelve from four
named classes (two with |O*| = 146: T12's and the first referee's with (3,3,2,2,2) at 5; two of the brief's multisets), Y and Z filling the five classes.
usage: t_e1.py KIND SEED SECONDS"""
import sys, time, random
from collections import Counter
import lib20, p20
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
S7 = [(4, 4, 4, 2, 2, 2, 2)] * 3 + [(8, 2, 2, 2, 2, 2, 2)] * 3 + [(6, 4, 2, 2, 2, 2, 2), (4, 4, 4, 4, 4), (10, 2, 2, 2, 2, 2), (20,)]
def lab7(pairs):
    s7 = rng.choice(S7)
    if pairs:
        lab = [c for c, s in enumerate(s7) for _ in range(s // 2)]; rng.shuffle(lab)
        if rng.random() < 0.4 and s7[0] in (4, 8):      # the two pairs of Y (positions 6, 7) in one class, the six pairs of C in six others
            big = [c for c, s in enumerate(s7) if s >= 4]; c0 = rng.choice(big); rest = list(lab); rest.remove(c0); rest.remove(c0)
            small = [c for c in rest]; rng.shuffle(small); lab = small[:6] + [c0, c0] + small[6:]
        return [x for x in lab for _ in (0, 1)]
    out = [c for c, s in enumerate(s7) for _ in range(s)]; rng.shuffle(out); return out
def gen_s():
    lev = rng.choice([1, 1, 1, 2]); q5 = 5 ** lev; m = q5 * rng.choice([1, 7, 7, 7, 7, 11, 13, 77]); n = 3 * m; pairs = rng.random() < 0.75
    if pairs:
        r = rng.random(); yz = [0, 1, 0, 1] if r < 0.3 else [0, 1, 0, 2] if r < 0.55 else [0, 1, 2, 3] if r < 0.8 else [0, 0, 1, 2] if r < 0.9 else [0, 0, 1, 1]
        rest = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        for x in yz: rest.remove(x)
        rng.shuffle(rest); l5 = [x for x in rest + yz for _ in (0, 1)]
    else:
        l5 = [c for c in range(5) for _ in range(4)]; rng.shuffle(l5)
    l7 = lab7(pairs); B = []; pal = {}
    for k in range(20):
        res = [(3, 0 if k < 12 else 1 if k < 16 else 2), (q5, l5[k] if lev == 1 else 2 + 5 * l5[k])]
        for q in (7, 11, 13):
            if m % q == 0: res.append((q, l7[k] % q if q == 7 else pal.setdefault((q, l7[k] if rng.random() < 0.5 else l5[k]), rng.randrange(q) if rng.random() < 0.3 else 0)))
        B.append(crt(res))
    return n, B
T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; R33 = [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]
BR1 = [591, 591, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467]; BR2 = [215, 276, 972, 972, 1071, 1071, 1160, 1160, 1269, 1269, 2034, 2034]
def gen_c():
    which = rng.choice(['T12', 'T12', 'R33', 'BR1', 'BR2'])
    if which in ('T12', 'R33'):
        n3 = rng.choice([27, 27, 81]); X = T12 if which == 'T12' else R33; c3 = [(3 * c) % n3 for c in X]; c5 = [(3 * c) % 5 for c in X]
    else:
        n3 = 81; X = BR1 if which == 'BR1' else BR2; c3 = [c % 81 for c in X]; c5 = [c % 5 for c in X]
    cnt = Counter(c5)
    if max(cnt.values()) > 4: return None
    free = [t for t in range(5) for _ in range(4 - cnt[t])]; rng.shuffle(free)
    if rng.random() < 0.6: free.sort(key=lambda t: (rng.random() < 0.0, t)); free = free if rng.random() < 0.5 else free[::-1]
    if rng.random() < 0.5:                                  # Y and Z both two and two where the free places allow it
        f = Counter(free); twos = [t for t in f if f[t] >= 2]
        if len(twos) >= 2:
            a, b = rng.sample(twos, 2); y = [a, a, b, b]; rest = list(free)
            for t in y: rest.remove(t)
            rest.sort(); free = y + rest
    n = n3 * 5 * 7; pairs = rng.random() < 0.7; l7 = lab7(pairs); B = []; memo = {}
    for k in range(20):
        if k < 12: r3, r5 = c3[k], c5[k]
        else:
            cls = 1 if k < 16 else 2; r5 = free[k - 12]
            d = memo.setdefault(('d', cls, r5 if rng.random() < 0.5 else 0), (rng.randrange(3), rng.randrange(3), rng.randrange(3)) if rng.random() < 0.5 else (0, 0, 0))
            r3 = (cls + 3 * d[0] + 9 * d[1] + 27 * d[2]) % n3
        key = ('7', B[-1] if False else (r3, r5)) if pairs else ('7', k)
        r7 = memo.setdefault(key, l7[k] % 7)
        B.append(crt([(n3, r3), (5, r5), (7, r7)]))
    return n, B
t0 = time.time(); cnt = Counter(); top = {}; skipped = 0
def note(key, val, n, B, r):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B), {x: r[x] for x in ('out', 'S', 'N', 'III-N', 'SuN', 'Ostar')})
while time.time() - t0 < secs:
    g = gen_s() if kind == 's' else gen_c()
    if g is None: skipped += 1; continue
    n, B = g; j0, cls = p20.split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (12, 4, 4): skipped += 1; continue
    i5 = 1
    while n % 5 ** i5 == 0 and len(set(b % 5 ** i5 for b in B)) == 1: i5 += 1
    c5 = Counter(b % 5 ** i5 for b in B)
    if n % 5 ** i5 or sorted(c5.values()) != [4, 4, 4, 4, 4] or len(set(b % 5 ** (i5 - 1) for b in B)) != 1: skipped += 1; continue
    r = p20.pieces(B, n, check=True); C, Y, Z = cls
    kY = sorted(Counter(B[i] % 5 ** i5 for i in Y).values()); kZ = sorted(Counter(B[i] % 5 ** i5 for i in Z).values()); both = kY == [2, 2] and kZ == [2, 2]
    cnt[('O* = 146' if r['Ostar'] == 146 else 'O* <= 144', 'both two and two' if both else 'other')] += 1
    assert r['Ostar'] <= 146 and (r['Ostar'] == 146 or r['Ostar'] <= 144)
    assert r['S'] <= 160 and (both or r['S'] <= 44) and r['S'] + r['N'] <= 2338 and r['N'] <= 2178, ('S44+', B, n, r['S'], r['N'], both)
    assert r['III-N'] <= (5216 if r['Ostar'] == 146 else 5184), ('III44', B, n, r['III-N'], r['Ostar'])
    assert r['out'] <= (33888 if r['Ostar'] == 146 else 33856), ('R44', B, n, r['out'])
    note('|S\'| (both two and two)' if both else '|S\'| (other positions)', r['S'], n, B, r); note('|S\'| + |N\'|', r['S'] + r['N'], n, B, r)
    note('bad outside F_0', r['out'], n, B, r)
    if r['Ostar'] == 146: note('|III outside F_0 and N\'| with |O*(C)| = 146', r['III-N'], n, B, r); note('bad outside F_0 with |O*(C)| = 146', r['out'], n, B, r)
print('kind %s, seed %d, %.0f seconds: multisets that are (4,4,4,4,4) at 5, by |O*(C)| and the positions of Y and Z: %s (%d drawn and skipped); no assertion failed' % (kind, seed, time.time() - t0, dict(cnt), skipped))
for key in top: print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
