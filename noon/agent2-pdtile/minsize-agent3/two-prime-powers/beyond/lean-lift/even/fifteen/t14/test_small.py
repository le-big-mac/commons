"""T14.  Lemma S6 (six elements) and Lemma 11s (eleven elements by the sum of the signs), against exact counts
(t14lib.badmasks: every divisor of the modulus, all signings with first sign +).
usage: test_small.py six|eleven SEED SECONDS MOD [MOD ...]   (six with SECONDS = 0: all multisets containing 0 on the first modulus)"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
from t14lib import badmasks, split3, v
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed); t0 = time.time(); done = 0; fails = 0; mx = Counter(); kinds = Counter()
def six(K, n):
    global done, fails
    A, bm = badmasks(K, n); s = A.sum(axis=1); j1, split = split3(K, n); done += 1; bad = []
    out = np.zeros(len(s), dtype=bool); at = np.zeros(len(s), dtype=bool)
    for d, mk in bm.items():
        o = mk & (s != 0)
        if o.any():
            out |= o
            if j1 is None or v(3, d) < j1: bad.append('(a): a signing outside F_0 bad at %d, split level %s' % (d, j1))
        if j1 is not None and v(3, d) >= j1: at |= mk & (s == 0)
    no = 2 * int(out.sum()); na = 2 * int(at.sum())
    if no > 2: bad.append('more than 2 bad signings outside F_0: %d' % no)
    if no > 0 and na > 8: bad.append('(b): %d signings of sum 0 bad at a d with 3^(j_1) | d' % na)
    if no > 0: kinds[split] += 1; mx[('sum 0 at 3^(j_1)', split)] = max(mx[('sum 0 at 3^(j_1)', split)], na)
    if bad: fails += 1; print('FAILURE six', n, K, bad, flush=True)
def eleven(K, n):
    global done, fails
    A, bm = badmasks(K, n); s = A.sum(axis=1); done += 1
    b = np.zeros(len(s), dtype=bool)
    for mk in bm.values(): b |= mk
    o = 2 * int((b & (np.abs(s) != 3)).sum()); tot = 2 * int(b.sum()); mx['other sum'] = max(mx['other sum'], o); mx['bad'] = max(mx['bad'], tot); mx['bad + other'] = max(mx['bad + other'], tot + o)
    if o > 124 or tot > 344 or tot + o > 468: fails += 1; print('FAILURE eleven', n, K, o, tot, flush=True)
def built(r, n):
    B = [0] * r; mod = 1
    for p in (3, 5, 7, 11):
        a = v(p, n)
        if not a: continue
        q = p ** a; k = rng.choice([1, 2, 3, p, p, q]); pool = rng.sample(range(q), min(k, q))
        if rng.random() < 0.5: pool = [x % p for x in pool] if rng.random() < 0.5 else pool
        res = [rng.choice(pool) for _ in range(r)]
        if rng.random() < 0.4:
            base = list(range(p)); rng.shuffle(base); res = [base[i % p] if i < rng.randint(p - 1, r) else res[i] for i in range(r)]; rng.shuffle(res)
        inv = pow(mod, -1, q); B = [(b + mod * (((x - b) * inv) % q)) % (mod * q) for b, x in zip(B, res)]; mod *= q
    return B
if mode == 'six' and secs == 0:
    n = MODS[0]
    for rest in itertools.combinations_with_replacement(range(n), 5): six([0] + list(rest), n)
else:
    while time.time() - t0 < secs:
        n = rng.choice(MODS)
        if mode == 'six': six(built(6, n) if rng.random() < 0.8 else [rng.randrange(n) for _ in range(6)], n)
        else: eleven(built(11, n) if rng.random() < 0.85 else [rng.randrange(n) for _ in range(11)], n)
print('mode %s seed %d moduli %s%s: multisets %d, failures %d, seconds %.0f' % (mode, seed, MODS, ' (all multisets containing 0)' if mode == 'six' and secs == 0 else '', done, fails, time.time() - t0))
if mode == 'six':
    print('   multisets with a bad signing outside F_0, by 3-split:', sorted(kinds.items()), '; largest number of sum-0 signings bad at a d with 3^(j_1) | d among them:', sorted((k[1], c) for k, c in mx.items()))
else: print('   largest met: bad signings with a sum other than +-3: %d (allowed 124); bad signings: %d (allowed 344); the two added: %d (allowed 468)' % (mx['other sum'], mx['bad'], mx['bad + other']))
