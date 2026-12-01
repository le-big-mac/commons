# Referee: a family with TWO live levels of 11 (the only two forms: (12,1^10) with the twelve as (2,1^10), and (11,2,1^9)
# with the eleven as (1^11)); every clause of rcheck asserted, S22 (ii) among them (no signing bad at ANY d with 121 || d).
# usage: rs22.py MODULUS(121 | it, 1331 not) SEED SECONDS
import sys, time, random
import rcount as rc, rcheck as ck, rgen as rg

n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
assert n % 121 == 0 and n % 1331
rnd = random.Random(seed)
t0 = time.time(); cnt = 0; two = 0; tops = {}
others = {p: k for p, k in rc.factorize(n).items() if p != 11}
while time.time() - t0 < secs:
    order = list(range(22)); rnd.shuffle(order)
    labs = rnd.sample(range(11), 11)
    r = [0] * 22
    if rnd.random() < 0.5:
        big = order[:12]; rest = order[12:]
        d2 = rnd.sample(range(11), 11)
        for j, t in enumerate(big):
            r[t] = labs[0] + 11 * d2[max(0, j - 1)]          # (2,1^10) at level 2
        for j, t in enumerate(rest):
            r[t] = labs[1 + j] + 11 * rnd.randrange(11)
    else:
        big = order[:11]; rest = order[11:]
        d2 = rnd.sample(range(11), 11)
        for j, t in enumerate(big):
            r[t] = labs[0] + 11 * d2[j]                       # (1^11) at level 2
        dig = rnd.randrange(11)
        for j, t in enumerate(rest):
            r[t] = labs[1 + max(0, j - 1)] + 11 * (dig if j < 2 and rnd.random() < 0.7 else rnd.randrange(11))
    res = {121: r}
    for p, k in others.items():
        res[p ** k] = rg.gen_prime(p, k, rnd, [order, list(range(22)), order[::-1]])
    B = ck.crt(res, n)
    rr = ck.check(B, n); cnt += 1
    if len(rr['live'][11]) == 2:
        two += 1
    for key in ('Nprime', 'A'):
        tops[key] = max(tops.get(key, 0), rr[key])
    tops['N11'] = max(tops.get('N11', 0), rr['Nq'].get(11, 0))
print('Lemma S22 (ii) family, modulus', n, 'seed', seed, 'seconds', round(time.time() - t0), ':', cnt, 'multisets,', two,
      'of them with two live levels of 11; every clause of rcheck asserted (no signing bad at any d with 121 || d when the second level is live); none failed; largest met:', tops)
