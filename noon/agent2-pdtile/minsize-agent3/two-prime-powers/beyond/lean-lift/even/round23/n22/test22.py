"""N22: the statements of result.md against exact counts (cnt22.analyse: all signings, every divisor prime to 3).
usage: test22.py SECONDS SEED FAMILY q1,q2,...
FAMILY: few (few classes modulo each prime power, half of the time in pairs), heavy (one of the ten heavy lists at 5,
the rest few), top7 (one of the five largest structures of 7 as well), single (one big class and p - 1 single elements at
some of the primes, the rest few), two (two levels: a class is split again modulo p^2).
Every clause listed in ASSERTED below is asserted for every multiset; the largest values met are printed."""
import sys, time, random
from collections import Counter
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); FAM = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
HEAVYLISTS = {(6, 4, 4, 4, 4): (7692, 0, 0), (6, 6, 4, 4, 2): (7200, 0, 0), (8, 4, 4, 4, 2): (7168, 0, 0), (6, 6, 6, 2, 2): (6750, 0, 0), (8, 6, 4, 2, 2): (6720, 0, 0),
              (8, 8, 2, 2, 2): (6272, 0, 0), (10, 4, 4, 2, 2): (6720, 288, 0), (10, 6, 2, 2, 2): (6300, 320, 0), (12, 4, 2, 2, 2): (6336, 384, 8), (14, 2, 2, 2, 2): (6006, 544, 80)}
TOP7 = [(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)]
def prime_of(q):
    p = 3
    while q % p: p += 2
    return p
def few(q):
    p = prime_of(q)
    def one_level(m):
        k = rng.randint(1, min(p, 13)); cl = rng.sample(range(p), min(k, p))
        if rng.random() < 0.5:
            l = [rng.choice(cl) for _ in range((m + 1) // 2)]; return [l[t // 2] for t in range(m)]
        return [rng.choice(cl) for _ in range(m)]
    l = one_level(22)
    if q > p:
        l2 = one_level(22); l = [a + p * b for a, b in zip(l, l2)]
    return l
def sized(sizes, q):
    p = prime_of(q); l = build22.from_sizes(sizes, p, rng)
    if q > p:
        l2 = [rng.randrange(p) if rng.random() < 0.7 else 0 for _ in range(22)]; l = [a + p * b for a, b in zip(l, l2)]
    return l
def single(q):
    p = prime_of(q)
    if p > 22: return few(q)
    extra = rng.choice((0, 0, 1, 2)) if p + extra_ok(p) <= 22 else 0
    sizes = [22 - (p - 1) - extra] + [1] * (p - 1)
    if extra: sizes[1] += extra
    if min(sizes) < 1: return few(q)
    return sized(tuple(sizes), q)
def extra_ok(p): return 2
def make():
    lists = []
    for q in MODS:
        p = prime_of(q)
        if FAM == 'heavy' and p == 5: lists.append(sized(rng.choice(list(HEAVYLISTS)), q))
        elif FAM == 'top7' and p == 5: lists.append(sized(rng.choice(list(HEAVYLISTS)[:3]), q))
        elif FAM == 'top7' and p == 7: lists.append(sized(rng.choice(TOP7), q))
        elif FAM == 'top7' and p == 11 and rng.random() < 0.5: lists.append(sized((2,) * 11, q))
        elif FAM == 'single' and rng.random() < 0.6: lists.append(single(q))
        else: lists.append(few(q))
    return build22.build(lists, MODS)[0]
def one_full_group(B, p, amax):
    """(level i, sizes) if B lies in one class modulo p^(i-1) and has exactly p classes modulo p^i; else None"""
    for i in range(1, amax + 1):
        c = Counter(b % p ** i for b in B)
        if len(c) > 1:
            return (i, tuple(sorted(c.values(), reverse=True))) if len(c) == p else None
    return None
def amax(p):
    a = 0
    for q in MODS:
        if q % p == 0:
            while q % p == 0: q //= p; a += 1
    return a
ASSERTED = ["|N'| <= 8206", "(a) <= 514; (a) > 512 only for one full group (4,4,4,4,2,2,2) of 7", "|N_5 minus F_0| <= 7692; above 4100 only for a heavy list",
            "for a heavy list: pure5 between its number and its number + T; |N'| <= number + T + T'' + 514", "not heavy: |N'| <= 7998",
            "|N_7| <= 3466, |N_11| <= 330, |N_13| <= 92, |N_17| <= 8, |N_19| <= 2, N_23 empty (outside F_0)", "kinds at divisors prime to 15: 7: <= 512, 11: <= 70, 13: <= 22, 17: <= 2, 19: 0",
            "|N'| = 8206 only for (6,4,4,4,4) at 5 with (4,4,4,4,2,2,2) at 7; under (6,4,4,4,4): 8206 or at most 8204"]
t0 = time.time(); k = 0; mx = Counter(); seen = Counter(); nheavy = 0; arg = {}
while time.time() - t0 < SEC:
    B = make(); res, bs = cnt22.analyse(B, n); k += 1
    NPR = res['Nprime']; A = res['a']
    h5 = one_full_group(B, 5, amax(5)) if n % 5 == 0 else None
    heavy = h5 is not None and h5[1] in HEAVYLISTS
    h7 = one_full_group(B, 7, amax(7)) if n % 7 == 0 else None
    assert NPR <= 8206, (B, res)
    assert A <= 514 and (A <= 512 or (h7 is not None and h7[1] == (4, 4, 4, 4, 2, 2, 2))), (B, res)
    N5 = res.get('N5', 0)
    assert N5 <= 7692 and (N5 <= 4100 or heavy), (B, res)
    if heavy:
        nheavy += 1; num, T, T2 = HEAVYLISTS[h5[1]]
        assert num <= res['pure5'] <= num + T and NPR <= num + T + T2 + 514, (B, res, h5)
        seen[h5[1]] += 1; mx[('heavy', h5[1])] = max(mx[('heavy', h5[1])], NPR)
        if h5[1] == (6, 4, 4, 4, 4): assert NPR == 8206 or NPR <= 8204, (B, res)
    else:
        assert NPR <= 7998, (B, res); mx['not heavy'] = max(mx['not heavy'], NPR)
    if NPR == 8206: assert heavy and h5[1] == (6, 4, 4, 4, 4) and h7 is not None and h7[1] == (4, 4, 4, 4, 2, 2, 2), (B, res)
    for q, lim, lim15 in ((7, 3466, 512), (11, 330, 70), (13, 92, 22), (17, 8, 2), (19, 2, 0), (23, 0, 0)):
        if 'N%d' % q in res:
            assert res['N%d' % q] <= lim and res['a%d' % q] <= lim15, (B, res, q)
    for key in ('Nprime', 'a', 'N5', 'N7', 'N11', 'N13', 'N17', 'N19', 'N23', 'a7', 'a11', 'a13', 'a17', 'a19', 'pure5', 'pure7'):
        if key in res and res[key] > mx[key]: mx[key] = res[key]; arg[key] = B
print('family %s, modulus %d, seed %d, %.0f s: %d multisets of twenty-two elements, %d of them heavy at 5; no assertion failed' % (FAM, n, SEED, time.time() - t0, k, nheavy))
print('asserted for each:', '; '.join(ASSERTED))
print('largest values met:', {str(a): b for a, b in sorted(mx.items(), key=str)})
print('heavy lists met:', dict(seen))
for key in ('Nprime', 'a', 'N7', 'N11', 'N13', 'N17', 'N19', 'a11', 'a13'):
    if key in arg: print('  largest', key, mx[key], 'at', arg[key])
