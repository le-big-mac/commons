"""N24: Lemma E24 with R = 2, 4, 6 other elements, ASSERTED on random multisets of twenty-four elements on Z_(25 q ...):
a class H modulo 5 of 24 - R elements that is one full group modulo 25 with five even sizes, and R other elements in other
classes modulo 5, in classes of even size modulo 25.  For each multiset, with P = the signings outside sum 0 bad at 5 or 25,
A = those bad at a divisor > 1 prime to 5, and N' : (1) |P| <= Tool 1's number p of ((s); R); (2) the signings of N' in
neither P nor A are at most t + t'' (Lemma E24 (c), (d)); (3) none at all if the largest size is at most 8.
usage: teste24.py SECONDS SEED q1,q2,...  (25 among the q)"""
import sys, time, random
import numpy as np
import cnt24, tab24
from build24 import build
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODS = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
TOP7L = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2), (14, 2, 2, 2, 2, 2, 2), (16, 2, 2, 2, 2, 1, 1), (18, 1, 1, 1, 1, 1, 1), (15, 4, 1, 1, 1, 1, 1)]
def gen25():
    R = rng.choice((2, 2, 4, 6)); h = (24 - R) // 2
    s = tuple(2 * x for x in rng.choice(list(tab24.partitions(h, 5)))); c0 = rng.randrange(5); ds = rng.sample(range(5), 5); out = []
    for d, u in zip(ds, s): out += [c0 + 5 * d] * u
    left = R
    while left:
        u = rng.choice([x for x in (2, 4, 6) if x <= left]); c = rng.choice([x for x in range(5) if x != c0]); out += [c + 5 * rng.randrange(5)] * u; left -= u
    rng.shuffle(out); return out, s, R
def other(q):
    u = rng.random()
    if q == 7 and u < 0.6:
        sizes = rng.choice(TOP7L); cls = rng.sample(range(7), 7); l = []
        for c, k in zip(cls, sizes): l += [c] * k
        rng.shuffle(l); return l
    if q == 11 and u < 0.4:
        cls = rng.sample(range(11), 11); l = [cls[0]] * 4
        for c in cls[1:]: l += [c] * 2
        rng.shuffle(l); return l
    k = rng.randint(1, min(q, 8)); cl = rng.sample(range(q), k); l = [rng.choice(cl) for _ in range(24)]
    return [l[t // 2 * 2] for t in range(24)] if rng.random() < 0.3 else l
t0 = time.time(); k = 0; mixedmax = 0; withmixed = 0; big = 0; seen = {}
while time.time() - t0 < SEC:
    l25, s, R = gen25(); B, _n = build([l25 if q == 25 else other(q) for q in MODS], MODS)
    bs = cnt24.bad_sets(B, n); F0 = bs[1]; P = np.zeros_like(F0); A = np.zeros_like(F0); ALL = np.zeros_like(F0)
    for d in bs:
        if d == 1: continue
        ALL |= bs[d]
        if d in (5, 25): P |= bs[d]
        if d % 5: A |= bs[d]
    p, t, t2 = tab24.ruleE(s, R); vp = 2 * int((P & ~F0).sum()); mixed = 2 * int((ALL & ~F0 & ~P & ~A).sum()); npr = 2 * int((ALL & ~F0).sum())
    assert vp <= p, ('p', s, R, B); assert mixed <= t + t2, ('t', s, R, mixed, B)
    if max(s) <= 8: assert mixed == 0, ('none', s, R, B)
    else: big += 1
    k += 1; mixedmax = max(mixedmax, mixed); withmixed += mixed > 0; seen[(s, R)] = max(seen.get((s, R), 0), npr)
top = sorted(seen.items(), key=lambda kv: -kv[1])[:4]
print('Lemma E24, modulus %d, seed %d, %.0f s: %d multisets with one full group of five even sizes and two, four or six other elements at the second level of 5 (%d of them with a class of at least ten); asserted for each: the signings outside sum 0 bad at a power of 5 are at most p; the signings of N′ that are neither bad at a power of 5 nor at a divisor prime to 5 are at most t + t″, and there is none when the largest size is at most 8; no assertion failed; %d multisets had such signings, the largest number %d; the largest |N′| met: %s' % (n, SEED, time.time() - t0, k, big, withmixed, mixedmax, '; '.join('(%s; %d): %d' % (tab24.short(a[0]), a[1], b) for a, b in top)))
