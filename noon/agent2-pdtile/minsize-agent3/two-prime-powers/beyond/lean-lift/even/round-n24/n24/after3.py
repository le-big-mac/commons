"""N24, after the second looks: Proposition P24 (iii) for the lists (14,4,2,2,2), (16,2,2,2,2) at 5 with (10,4,2^5), (12,2^6) at 7.
usage: after3.py SECONDS SEED q1,q2,...   (5 and 7 among the q, each to the first power)
First the five forced structures of the proof (cases A1, A2, B, C, D) on Z_35: |T'' minus A(B)| ASSERTED to be 32, 8, 16, 16, 14.
Then random multisets: these structures with zero to three residues modulo 7 exchanged, and multisets laid in pairs; asserted for
each: |A(B)| <= 2008 (1912 for (12,2^6)); |T'' minus A(B)| <= 48 under (10,4,2^5), <= 64 and 78 under (12,2^6); the sum <= 2056;
|N'| <= p + 2056 (on these moduli T+ is empty)."""
import sys, time, random
import numpy as np
import cnt24, tab24
from build24 import build, crt
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODS = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
assert n % 25 and n % 49 and n % 35 == 0
# (residue modulo 5, residue modulo 7, how many): modulo 5 the classes are e = 0 (D), a = 1 (Q), b = 2 (c_1), c = 3, d = 4; modulo 7 the class 0 is K*
S9 = {'A1 (14,4,2,2,2), (10,4,2^5): K* = Q, c_1, c_2, c_3': ((14, 4, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), 32, [(1, 0, 2), (2, 0, 4), (3, 0, 2), (4, 0, 2), (0, 1, 4)] + [(0, k, 2) for k in range(2, 7)]),
      'A2 (14,4,2,2,2), (10,4,2^5): K* = Q, c_2, c_3, two of c_1, two of D': ((14, 4, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), 8, [(1, 0, 2), (3, 0, 2), (4, 0, 2), (2, 0, 2), (0, 0, 2), (0, 1, 2), (2, 1, 2)] + [(0, k, 2) for k in range(2, 7)]),
      'B (14,4,2,2,2), (12,2^6)': ((14, 4, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2), 16, [(0, 0, 2), (1, 0, 2), (2, 0, 4), (3, 0, 2), (4, 0, 2)] + [(0, k, 2) for k in range(1, 7)]),
      'C (16,2,2,2,2), (10,4,2^5)': ((16, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), 16, [(1, 0, 2), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 2), (0, 1, 4)] + [(0, k, 2) for k in range(2, 7)]),
      'D (16,2,2,2,2), (12,2^6)': ((16, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2), 14, [(1, 0, 2), (2, 0, 2), (3, 0, 2), (4, 0, 2), (0, 0, 4)] + [(0, k, 2) for k in range(1, 7)])}
def lists_of(spec):
    l5 = []; l7 = []
    for r5, r7, k in spec: l5 += [r5] * k; l7 += [r7] * k
    assert len(l5) == 24; return l5, l7
def sizes(l, p): return tuple(sorted((l.count(c) for c in set(l)), reverse=True))
def measure(B, nn):
    bs = cnt24.bad_sets(B, nn); F0 = bs[1]; P = bs[5] if 5 in bs else np.zeros_like(F0); A = np.zeros_like(F0); X = np.zeros_like(F0)
    for d in bs:
        if d == 1 or d == 5: continue
        if d % 5: A |= bs[d]
        else: X |= bs[d]
    a = 2 * int((A & ~F0).sum()); out = 2 * int((X & ~F0 & ~P & ~A).sum()); npr = 2 * int(((P | A | X) & ~F0).sum()); pure = 2 * int((P & ~F0).sum())
    return a, out, npr, pure
for name, (s5, s7, want, spec) in S9.items():
    l5, l7 = lists_of(spec); assert sizes(l5, 5) == s5 and sizes(l7, 7) == s7, name
    B, nn = build([l5, l7], [5, 7]); a, out, npr, pure = measure(B, nn)
    assert out == want and pure == tab24.HEAVYNUM[s5][0] and a + out <= 2056, (name, out, a)
    print('case %s on Z_35: |T″ minus A(B)| = %d (asserted), |A(B)| = %d, |N′| = %d' % (name, out, a, npr), flush=True)
t0 = time.time(); k = 0; st = {}
keys = list(S9)
while time.time() - t0 < SEC:
    if rng.random() < 0.6:
        s5, s7, want, spec = S9[rng.choice(keys)]; l5, l7 = lists_of(spec); l7 = list(l7)
        for _ in range(rng.choice((0, 1, 1, 2, 3))):
            i, j = rng.sample(range(24), 2); l7[i], l7[j] = l7[j], l7[i]
        perm = rng.sample(range(7), 7); l7 = [perm[c] for c in l7]; p5 = rng.sample(range(5), 5); l5 = [p5[c] for c in l5]
    else:
        s5 = rng.choice([(14, 4, 2, 2, 2), (16, 2, 2, 2, 2)]); t7 = rng.choice([(10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)]); c5 = rng.sample(range(5), 5); l5 = []
        for c, u in zip(c5, s5): l5 += [c] * u
        idx = list(range(24)); rng.shuffle(idx) if rng.random() < 0.3 else None
        D = idx[:s5[0]]; rest = idx[s5[0]:]; rng.shuffle(D); pairs = [tuple(D[j:j + 2]) for j in range(0, len(D), 2)] + [tuple(rest[j:j + 2]) for j in range(0, len(rest), 2)]; rng.shuffle(pairs)
        slots = []
        for c, u in zip(rng.sample(range(7), 7), t7): slots += [c] * (u // 2)
        rng.shuffle(slots); l7 = [0] * 24
        for pr, c in zip(pairs, slots):
            for t in pr: l7[t] = c
    s7 = sizes(l7, 7)
    if s7 not in ((10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)): continue
    lists = []
    for q in MODS:
        if q == 5: lists.append(l5)
        elif q == 7: lists.append(l7)
        else:
            u = rng.random(); p = q
            if q == 11 and u < 0.4:
                cl = rng.sample(range(11), 11); l = [cl[0]] * 4
                for c in cl[1:]: l += [c] * 2
                rng.shuffle(l)
            elif u < 0.7:
                sz = [24 - (p - 1)] + [1] * (p - 1); cl = rng.sample(range(p), p); l = []
                for c, w in zip(cl, sz): l += [c] * w
                rng.shuffle(l)
            else:
                cl = rng.sample(range(p), rng.randint(1, 5)); l = [rng.choice(cl) for _ in range(24)]
            lists.append(l)
    B, nn = build(lists, MODS); a, out, npr, pure = measure(B, nn); p, t, t2 = tab24.HEAVYNUM[sizes(l5, 5)]; big = s7[0]
    amax = 2008 if big == 10 else 1912; omax = 48 if big == 10 else (64 if s5[0] == 14 else 78)
    assert pure == p and a <= amax and out <= omax and a + out <= 2056 and npr <= p + 2056, ('P24 (iii)', sizes(l5, 5), s7, a, out, npr, B)
    key = (sizes(l5, 5), s7); c = st.setdefault(key, [0, 0, 0, 0, 0]); c[0] += 1; c[1] += out > 0; c[2] = max(c[2], out); c[3] = max(c[3], a + out); c[4] = max(c[4], npr); k += 1
print('Proposition P24 (iii), modulus %d, seed %d, %.0f s: %d heavy multisets with (14,4,2,2,2) or (16,2,2,2,2) at 5 and one full group (10,4,2^5) or (12,2^6) at 7 (the five structures of the proof with up to three residues modulo 7 exchanged, and multisets laid in pairs); asserted for each: |A(B)| at most 2008 (1912 under (12,2^6)); the signings of T″ outside A(B) at most 48 under (10,4,2^5), 64 and 78 under (12,2^6); the two together at most 2056; |N′| at most p + 2056; no assertion failed' % (n, SEED, time.time() - t0, k))
print('   by the lists at 5 and at 7: multisets, of them with a signing of T″ outside A(B), the largest number of such signings, the largest |A(B)| + |T″ minus A(B)|, the largest |N′|: ' + '; '.join('%s with %s: %d, %d, %d, %d, %d' % (tab24.short(a), tab24.short(b), *v) for (a, b), v in sorted(st.items())))
