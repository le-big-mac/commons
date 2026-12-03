# cells0.py -- referee sab, second look: Proposition A7 (0), the count of cells, for every fully live d
# (no signings): k >= G(d*) with the ranks from the live levels; and that v_p(d) is a live level of p
# for every prime of a fully live d (so that the rank is defined).  Multisets built to have live
# levels above the first for two primes at once.
import sys, random
from ndcount import structure, live_levels, primes_of, divisors, vp

rnd = random.Random(int(sys.argv[1]))
stats = {}
nm = 0
low = None
for n in (175, 245, 1225, 6125, 3025, 13475, 21175):
    ps = primes_of(n)
    for t in range(400):
        B = []
        kind = t % 4
        if kind == 0:
            m = rnd.randint(20, 80)
            B = [rnd.randrange(n) for _ in range(m)]
        else:
            # a few classes modulo a divisor e of n/rad(n)-type, each filled with a block of places
            e = rnd.choice([x for x in divisors(n) if x < n])
            for _ in range(rnd.randint(1, 8)):
                cc = rnd.randrange(e)
                step = e
                cnt = rnd.randint(2, 14)
                ys = rnd.sample(range(n // e), min(cnt, n // e))
                if kind == 2:
                    # a full arithmetic block: all residues of one prime
                    p = rnd.choice(ps)
                    y0 = rnd.randrange(n // e)
                    ys = [(y0 + i * ((n // e) // p if (n // e) % p == 0 else 1)) % (n // e) for i in range(p)]
                B += [(cc + step * y) % n for y in ys]
            B += [rnd.randrange(n) for _ in range(rnd.randint(0, 20))]
            if kind == 3:
                B = B + B
        m = len(B)
        nm += 1
        lv = {p: live_levels(B, n, p) for p in ps}
        for d in divisors(n):
            if d == 1:
                continue
            st = structure(B, n, d)
            if not st['fully_live']:
                continue
            pat = []
            for p in st['ps']:
                a = vp(d, p)
                assert a in lv[p], ('the level v_p(d) of a fully live d is not live', B, n, d, p)
                pat.append((p, lv[p].index(a) + 1))
            G = max(1 + (j - 1) * (p - 1) for p, j in pat)
            k = st['k']
            assert k >= G, ('k < G', B, n, d, pat, k, G)
            key = (len(pat), max(j for p, j in pat), sum(1 for p, j in pat if j >= 2))
            s = stats.setdefault(key, [0, None])
            s[0] += 1
            if s[1] is None or k - G < s[1]:
                s[1] = k - G
print('multisets:', nm)
print('primes of d | largest rank | primes with rank >= 2 | fully live pairs (B, d) | least k - G')
for key in sorted(stats):
    print('%d | %d | %d | %d | %d' % (key + tuple(stats[key])))
print('ASSERTED for every fully live d: each v_p(d) is a live level of p; k >= G(d*)')
