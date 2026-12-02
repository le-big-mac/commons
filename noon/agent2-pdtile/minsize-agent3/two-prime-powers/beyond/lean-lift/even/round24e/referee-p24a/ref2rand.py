# Referee, second look: clause (ii') on random and seeded pairs of twelve and ten with j_K < j_C, every 3-split of K
# that the draws meet; each pair held against (ii') with its step, both parts and the total (ref2p1210.one).
# Also the arithmetic of two numbers of my own remark (the exchange of (ii') in P166 (2) and P148 (2), j_K < j_C).
import sys, time, random
import ref2p1210 as r
import refpairs as rp
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
cnt = 0
mods = [81, 243, 135, 405, 189, 567, 1215, 945, 315]
while time.time() - t0 < secs:
    n = rng.choice(mods)
    k = rng.choice([1, 1, 2])
    if n % 3 ** (k + 1):
        continue
    if n % 45 == 0 and rng.random() < 0.25:
        u = rng.choice([1, 2, 4, 7, 8, 11, 13])
        K = sorted((x * u) % n for x in r.N10)
    else:
        K = rp.palette_class(rng, n, 10, ['tree'])
    if n % (45 * 3 ** k) == 0 and rng.random() < 0.3:
        u = rng.choice([1, 2, 4, 7, 8])
        Cs = [(c * u) % (n // 3 ** k) for c in r.T12]
    else:
        Cs = rp.palette_class(rng, n // 3 ** k, 12, ['tree'])
    sh = rng.choice(K) if rng.random() < 0.6 else rng.randrange(n)
    C = sorted((3 ** k * c + sh) % n for c in Cs)
    r.one(C, K, n)
    cnt += 1
print("ref2rand.py: seed %d, moduli %s: %d pairs counted in %d seconds; those with j_K < j_C held against (ii') with its step, both parts and the total; no assertion failed" % (seed, mods, cnt, time.time() - t0))
for k, st in sorted(r.stats.items(), key=lambda kv: str(kv[0])):
    print('   %s: %d pairs; the largest %d%s' % (k, st['n'], st['best'], '' if k == 'not j_K < j_C' else ' of %d' % r.IIP[k]))
print('the exchange in P166 (2), j_K < j_C: 12870*|O_K| + (2348 - 136)*m(K) + 136*22: (2,2,2):', 12870 * 2 + 2212 * 8 + 136 * 22, '; (3,3):', 12870 * 2 + 2212 * 4 + 136 * 22, '; (4,1,1):', 12870 * 2 + 136 * 22)
print('the exchange in P148 (2), j_K < j_C: 3432*|O_K| + (614 - 34)*m(K) + 34*78: (4,2,2):', 3432 * 8 + 580 * 24 + 34 * 78, '; (6,2):', 3432 * 4 + 580 * 44 + 34 * 78, '; (5,3):', 3432 * 8 + 580 * 16 + 34 * 78,
      '; (6,1,1):', 3432 * 8 + 34 * 78, '; (3,3,2):', 3432 * 6 + 580 * 8 + 34 * 78, '; (4,3,1):', 3432 * 6 + 34 * 78)
