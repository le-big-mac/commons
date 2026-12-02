"""N24: Lemma F24 (the live levels of 7 above the first) ASSERTED on random multisets of twenty-four elements whose
levels 1 and 2 of 7 are both live.   usage: testf24.py SECONDS SEED q1,q2,...   (49 among the q; 343 not)"""
import sys, time, random
from collections import Counter
import numpy as np
import cnt24, tab24
from build24 import build
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODS = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
LISTS = [(12, 2, 2, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (9, 5, 2, 2, 2, 2, 2), (7, 7, 2, 2, 2, 2, 2), (7, 5, 4, 2, 2, 2, 2), (11, 3, 2, 2, 2, 2, 2), (10, 3, 3, 2, 2, 2, 2), (9, 4, 3, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (7, 6, 3, 2, 2, 2, 2), (9, 3, 3, 3, 2, 2, 2), (7, 4, 4, 3, 2, 2, 2), (11, 2, 2, 2, 2, 2, 2, 1), (10, 6, 2, 2, 2, 2), (13, 2, 2, 2, 2, 2, 1)]
def gen49():
    sizes = rng.choice(LISTS[:9] if rng.random() < 0.8 else LISTS); cls = rng.sample(range(7), len(sizes)) if len(sizes) <= 7 else None
    if cls is None: sizes = sizes[:7]; sizes = (sizes[0] + 24 - sum(sizes),) + sizes[1:]; cls = rng.sample(range(7), 7)
    out = []
    for c, s in zip(cls, sizes):
        if s >= 7:                       # a full group at level 2 inside, with single elements, and the rest in one or two further digits
            g = rng.choice([p for tot in range(7, s + 1) for p in tab24.partitions(tot, 7) if 1 in p]); ds = rng.sample(range(7), 7); dig = []
            for d, u in zip(ds, g): dig += [d] * u
            dig += [rng.choice(ds[:2]) for _ in range(s - sum(g))] if rng.random() < 0.5 else [ds[0]] * (s - sum(g))
        else:
            d0 = rng.randrange(7); d1 = rng.randrange(7); u = rng.random()
            dig = [d0] * s if u < 0.75 else [rng.choice((d0, d1)) for _ in range(s)]
        out += [c + 7 * d for d in dig]
    out += [rng.randrange(49) for _ in range(24 - len(out))]; rng.shuffle(out); return out
def other(q):
    k = rng.randint(1, min(q, 6)); cl = rng.sample(range(q), k); l = [rng.choice(cl) for _ in range(24)]
    if q == 5 and rng.random() < 0.5:      # few classes modulo 5, with a full group now and then
        l = [rng.choice(range(5)) if rng.random() < 0.4 else cl[0] for _ in range(24)]
    return l
t0 = time.time(); k = 0; used = 0; withsig = 0; mxv = 0; mx15 = 0; seen = Counter()
while time.time() - t0 < SEC:
    B, _n = build([gen49() if q == 49 else other(q) for q in MODS], MODS); k += 1
    if cnt24.live_levels(B, 7, 2) != [1, 2]: continue
    used += 1; st = cnt24.structure(B, 7, 1); bs = cnt24.bad_sets(B, n, [1] + [d for d in cnt24.divisors(n) if d % 49 == 0])
    L = np.zeros_like(bs[1]); L15 = np.zeros_like(bs[1])
    for d in bs:
        if d % 49 == 0:
            L |= bs[d]
            if d % 5: L15 |= bs[d]
    v = 2 * int(L.sum()); v15 = 2 * int(L15.sum()); v15out = 2 * int((L15 & ~bs[1]).sum())
    if v:
        withsig += 1; assert len(st[0]) == 1 and min(st[0][0]) >= 2, ('structure', B)
        key = (st[0][0], st[1]); assert v <= tab24.F24B.get(key, 0), ('number', key, v, B); seen[key] = max(seen[key], v)
    if v15: assert st == (((7, 7, 2, 2, 2, 2, 2),), 0) and v15 == 128 and v15out == 64, ('prime to 15', B)
    mxv = max(mxv, v); mx15 = max(mx15, v15out)
print('Lemma F24, modulus %d, seed %d, %.0f s: %d multisets built, %d of them with exactly the levels 1 and 2 of 7 live; asserted for each of these: if a signing is bad at some d with 49 | d, level 1 is one full group without a single element and their number is at most the number of its structure in the list of Lemma F24; if one is bad at such a d prime to 5, B is one full group (7,7,2^5) and they are 128, of which 64 outside sum 0; no assertion failed; %d multisets had such signings, the largest number %d; the largest number outside sum 0 at divisors prime to 15: %d' % (n, SEED, time.time() - t0, k, used, withsig, mxv, mx15))
print('   by structure, the largest number met (the number of the list):', '; '.join('(%s; %d): %d (%d)' % (tab24.short(a[0]), a[1], b, tab24.F24B[a]) for a, b in sorted(seen.items(), key=lambda kv: -kv[1])))
