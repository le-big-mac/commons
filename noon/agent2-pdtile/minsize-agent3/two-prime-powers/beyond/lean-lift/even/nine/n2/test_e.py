"""Test of the last step of Theorem 7 (e) of result.md, from the definition (all 512 signings, every divisor):
if the live level of 7 has the structure (2,2,1,1,1,1,1), R = 0, and some signing is bad at a divisor 3^i 5^j' 7^k,
then the first split of the 3-tree has sizes (5,2,2).  usage: test_e.py seed seconds
Nine elements on Z_(3^a 5^b 7), a <= 3, b <= 2.  The tree of 3 is random, or has a directed first split, or (kind
'aligned') is built so that the event is NOT empty: the five single elements of 7 in one class modulo 3^i and each
pair of 7 spread over the two other classes; the test can therefore fail."""
import sys, time, random
from lib import *
seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); m = 9; t0 = time.time()
tab = {}; nall = 0
TOPS = [(5, 2, 2), (5, 2, 2), (7, 1, 1), (5, 3, 1), (3, 3, 3), (6, 3), (4, 3, 2)]
while time.time() - t0 < limit:
    perm = list(range(m)); rng.shuffle(perm); ds = list(range(7)); rng.shuffle(ds); r7 = [0] * m
    for q, e in enumerate(perm): r7[e] = ds[[0, 0, 1, 1, 2, 3, 4, 5, 6][q]]
    pairs = (perm[0:2], perm[2:4]); singles = perm[4:]
    a3 = rng.randint(1, 3); lead = rng.randrange(a3); kind = rng.choice(['aligned', 'aligned', 'top', 'top', 'random'])
    r3 = [0] * m; const = rng.randrange(3 ** lead) if lead else 0
    if kind == 'aligned':
        dig = {e: 0 for e in singles}
        for pr in pairs:
            o = rng.sample((1, 2), 2); dig[pr[0]] = o[0]; dig[pr[1]] = o[1]
    elif kind == 'top':
        top = rng.choice(TOPS); p2 = list(range(m)); rng.shuffle(p2); dig = {}; j = 0
        for q, size in enumerate(top):
            for e in p2[j:j + size]: dig[e] = q
            j += size
    else: dig = {e: rng.randrange(3) for e in range(m)}
    for e in range(m):
        r3[e] = const + 3 ** lead * dig[e] + sum(rng.randrange(3) * 3 ** t for t in range(lead + 1, a3))
    a5 = rng.randint(1, 2); r5 = [rng.choice((0, 0, 0, 1, 2, 3, 4)) + (5 * rng.randrange(5) if a5 == 2 else 0) for _ in range(m)]
    mods = [3 ** a3, 5 ** a5, 7]; n = mods[0] * mods[1] * 7
    B = [crt((r3[e], r5[e], r7[e]), mods)[0] for e in range(m)]
    assert full_structure(B, 7, 1) == ((2, 2, 1, 1, 1, 1, 1), 0)
    bd = bad_all(B, n); L7 = union([bd[3 ** i * 5 ** j * 7] for i in range(a3 + 1) for j in range(a5 + 1)], m)
    s3 = first_split(B, 3, a3)[1]; c7 = int(L7.sum())
    if c7: assert s3 == (5, 2, 2), (B, n)
    assert c7 <= 2
    key = (kind, s3, c7); tab[key] = tab.get(key, 0) + 1; nall += 1
print('seed', seed, 'multisets of nine elements with the structure (2,2,1,1,1,1,1), R = 0 of 7:', nall)
print('[how the tree of 3 was built; first split found; signings bad at a divisor with the factor 7]: multisets')
for key, v in sorted(tab.items(), key=lambda kv: (-kv[0][2], str(kv[0]))): print('   ', key, v)
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
