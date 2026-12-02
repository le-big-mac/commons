# Referee n24b: random multisets on Z_1925 that are mostly not heavy; asserted: not heavy => N' <= 24868 and the
# signings outside sum 0 bad at a power of 5 are at most 15384; heavy => N' <= 30928.  Counts from the definition.
import random, sys, time
import cntb, buildb, srchb
seconds, seed = float(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
def split(k, rng, even_bias):
    # split k elements into at most five subclasses
    if rng.random() < 0.2:
        return [k]
    parts = []
    left = k
    nparts = rng.choice([2, 3, 5, 5, 5])
    for j in range(nparts - 1):
        if left <= 0:
            break
        a = rng.randrange(1, left + 1)
        if rng.random() < even_bias and a % 2:
            a = a + 1 if a + 1 <= left else a - 1
        if a <= 0:
            continue
        parts.append(a); left -= a
    if left > 0:
        parts.append(left)
    return parts
t0 = time.time(); n = 0; nheavy = 0; best_nh = 0; best_p5 = 0; best_struct = None
while time.time() - t0 < seconds:
    # level 1: one to four classes
    mode = rng.random()
    if mode < 0.35:
        sizes1 = [24]
    elif mode < 0.7:
        a = rng.choice([22, 20, 19, 18, 16, 14, 12]); sizes1 = [a, 24 - a]
    elif mode < 0.85:
        a = rng.choice([20, 18, 16]); b = rng.choice([2, 4]); sizes1 = [a, b, 24 - a - b] if 24 - a - b > 0 else [a, 24 - a]
    else:
        sizes1 = split(24, rng, 0.8)
    r25 = []
    d1 = rng.sample(range(5), len(sizes1))
    for dg, s in zip(d1, sizes1):
        sub = split(s, rng, rng.choice([0.0, 0.9, 1.0]))
        d2 = rng.sample(range(5), len(sub))
        for e, u in zip(d2, sub):
            r25 += [dg + 5 * e] * u
    assert len(r25) == 24
    rng.shuffle(r25)
    r7 = buildb.classes(buildb.R7, 7, rng) if rng.random() < 0.6 else [rng.randrange(rng.choice([1, 2, 7])) for _ in range(24)]
    r11 = buildb.classes(buildb.R11, 11, rng) if rng.random() < 0.6 else [rng.randrange(rng.choice([1, 2])) for _ in range(24)]
    B, N = buildb.combine([r25, r7, r11], [25, 7, 11])
    r = cntb.analyse(B, N)
    n += 1
    if srchb.is_heavy(r25):
        nheavy += 1
        assert r['Nprime'] <= 30928
    else:
        assert r['Nprime'] <= 24868, (B, r['Nprime'])
        assert r['pure5'] <= 15384, (B, r['pure5'])
        if r['Nprime'] > best_nh:
            best_nh = r['Nprime']; best_struct = srchb.struct5(r25)
        best_p5 = max(best_p5, r['pure5'])
print('random multisets on Z_1925, seed', seed, ':', n, 'multisets,', nheavy, 'of them heavy; asserted for those not heavy: N′ <= 24868 and at most 15384 signings outside sum 0 bad at a power of 5;',
      'largest N′ not heavy', best_nh, 'at the structure', best_struct, '; largest number at powers of 5', best_p5, ': no assertion failed')
