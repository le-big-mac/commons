# Multisets of the row that are NOT heavy (the cover, Lemma W, Lemma III16 and Theorem (i) do not ask for heavy):
# few residues at 5 and 7 (so that S' and N' are not empty), classes of odd size or fewer than five classes at 5,
# and the full group ((6,4,4,4,4); 2) of the second level of 5.
import sys, random, time
import refcnt as rc, rowlib as rl
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_nh24-%d.out' % seed, 'w')
D6 = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]
t0 = time.time(); n_ = 0; res = []
while time.time() - t0 < budget:
    kind = n_ % 4
    n3 = random.choice([3, 9, 81])
    if kind == 0:      # no 5: Z_(n3*7) or Z_(n3*7*11)
        mods = [n3, 7] + ([11] if n3 == 3 else [])
        sizes7 = random.choice([(4,4,4,4,4,2,2), (8,4,4,2,2,2,2), (6,6,4,2,2,2,2), (10,4,2,2,2,2,2)])
        r7 = [c for c, k in zip(random.sample(range(7), 7), sizes7) for _ in range(k)]; random.shuffle(r7)
        cols = [r7] + ([[random.randrange(11) for _ in range(24)]] if n3 == 3 else [])
    elif kind == 1:    # classes of odd size at 5
        mods = [n3, 5, 7]
        sizes5 = random.choice([(5,5,5,5,4), (7,5,4,4,4), (9,5,4,3,3), (5,5,5,5,3,1)[:5], (11,5,4,2,2), (8,8,8), (12,12), (6,6,6,6)])
        r5 = [c for c, k in zip(random.sample(range(5), len(sizes5)), sizes5) for _ in range(k)]; r5 = (r5 + [0] * 24)[:24]; random.shuffle(r5)
        r7 = [random.choice(random.sample(range(7), 3)) for _ in range(24)]
        cols = [r5, r7]
    elif kind == 2:    # ((6,4,4,4,4); 2): twenty-two elements one full group at the second level of 5, two elements elsewhere
        mods = [n3, 25]
        r25 = [0 + 5 * c for c, k in zip(range(5), (6,4,4,4,4)) for _ in range(k)] + [1, 1]
        random.shuffle(r25); cols = [r25]
    else:              # random with few residues
        mods = [n3, 5, 7]
        p5 = random.sample(range(5), 3); p7 = random.sample(range(7), 3)
        cols = [[random.choice(p5) for _ in range(24)], [random.choice(p7) for _ in range(24)]]
    c3 = [(3 * b) % n3 for b in D6] if (n3 == 81 and random.random() < .6) else [3 * random.randrange(n3 // 3) for _ in range(16)]
    y3 = [1 + 3 * random.randrange(n3 // 3)] * 4; z3 = [2 + 3 * random.randrange(n3 // 3)] * 4
    if random.random() < .3: y3 = [1 + 3 * random.randrange(n3 // 3) for _ in range(4)]
    r3 = c3 + y3 + z3
    n = 1
    for m in mods: n *= m
    el = [rc.crt([r3[k]] + [c[k] for c in cols], mods) for k in range(24)]
    if rl.heavy_info(el, n) is not None: continue
    r = rl.analyze(n, el[:16], el[16:20], el[20:], 'not heavy kind %d' % kind, out)
    assert not r['heavy']
    res.append(r); n_ += 1
print('multisets that are not heavy:', len(res), '; seconds', round(time.time() - t0, 1), '; no assertion failed')
print('S\' not empty:', sum(1 for r in res if r['S'] > 0), '(largest', max(r['S'] for r in res), '); III° not empty:', sum(1 for r in res if r['IIIo'] > 0), '(largest', max(r['IIIo'] for r in res), '); N\'(B) not empty:', sum(1 for r in res if r['Np'] > 0), '(largest', max(r['Np'] for r in res), '); largest count outside sum 0:', max(r['out'] for r in res), '; largest |Z(C)|:', max(r['ZC'] for r in res), '; largest |N\'(A)|:', max(r['NA'] for r in res))
