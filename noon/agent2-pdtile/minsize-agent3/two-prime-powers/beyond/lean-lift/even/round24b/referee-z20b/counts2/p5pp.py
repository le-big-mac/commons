# p5pp.py -- the counts copy of the second look of referee z20b.  Proposition 5++ of Z20 at the level of the unions, so that
# the test is not empty: for C of twenty elements under (H) and every union U of two classes modulo 3, the number of
# signings of U outside F_0(U) that are bad at some e > 1 prime to 15 (exact, zc20.bad_at; no count over 2^20 is needed).
# The proof of Proposition 5++ says: if no level of 7 is live for C, there is none (Fact P24 with (F2) for 14 to 18
# elements, Fact E up to 12).  Built so that such signings exist when 7 IS live (the control): sixteen as (6,1^10) at 11
# and eighteen as (6,1^12) at 13 with the six and one single element in seven classes modulo 7; fourteen with two in each
# class modulo 7; and the same with the level of 7 killed (one residue modulo 7 changed, or a modulus without 7).
# usage: p5pp.py SECONDS SEED
import sys, time, random
from collections import Counter
import numpy as np
sys.path.insert(0, '../counts')
from zc20 import bad_at, divisors, popcount
from y20 import crt, live_levels

secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed)
SPLITS = [(16,2,2), (14,4,2), (12,6,2), (12,4,4), (10,8,2), (10,6,4), (8,8,4), (8,6,6)]
MODS = [(1155, [3, 5, 7, 11]), (1365, [3, 5, 7, 13]), (165, [3, 5, 11]), (195, [3, 5, 13]), (2145, [3, 5, 11, 13]), (105, [3, 5, 7])]
t0 = time.time(); total = 0; fails = 0
unions = Counter(); withE = Counter(); maxE = Counter(); sumsE = {}
while time.time() - t0 < secs:
    sp = rng.choice(SPLITS); n, mods = rng.choice(MODS)
    r3 = [t for t in range(3) for _ in range(sp[t])]
    lab = [0]*6 + [1]*6 + [2]*4 + [3]*4; rng.shuffle(lab); rs = rng.sample(range(5), 4)
    res = {3: r3, 5: [rs[x] for x in lab]}
    pairs = [(s, t) for s in range(3) for t in range(s + 1, 3)]
    s, t = rng.choice(pairs)
    Upos = [k for k in range(20) if r3[k] in (s, t)]; rest = [k for k in range(20) if r3[k] not in (s, t)]
    rng.shuffle(Upos); m = len(Upos)
    kill = rng.random() < 0.5          # kill the level of 7 (if the modulus has a 7)
    r7 = [rng.randrange(7) for _ in range(20)]
    for q in mods[2:]:
        if q == 7: continue
        v = [rng.randrange(q) for _ in range(20)]
        big = m - (q - 1)
        if big >= 2:
            perm = rng.sample(range(q), q)
            for k, pos in enumerate(Upos): v[pos] = perm[0] if k < big else perm[k - big + 1]
            # modulo 7: the big class and the first single element in big + 1 classes (seven if big = 6), the other single ones with the first
            p7 = rng.sample(range(7), 7)
            for k, pos in enumerate(Upos):
                if k < big: r7[pos] = p7[(k + 1) % 7]
                else: r7[pos] = p7[0]
            for pos in rest:
                j = rng.choice(Upos); v[pos] = v[j]; r7[pos] = r7[j]
        res[q] = v
    if 7 in mods:
        if len(mods) == 3 or rng.random() < 0.3:
            # fourteen (or the union as it is) with equal numbers in the classes modulo 7 where it can be
            if m % 7 == 0:
                p7 = rng.sample(range(7), 7)
                for k, pos in enumerate(Upos): r7[pos] = p7[k % 7]
                for pos in rest: r7[pos] = r7[rng.choice(Upos)]
        if kill:
            # no level of 7 live for C: one residue is not used
            used = sorted(set(r7)); drop = rng.choice(used); other = rng.choice([x for x in range(7) if x != drop])
            r7 = [other if x == drop else x for x in r7]
        res[7] = r7
    C = [crt(n, mods, [res[q][k] for q in mods]) for k in range(20)]
    live7 = bool(live_levels(C, 7, n)); total += 1
    n15 = n // 15
    e15 = [e for e in divisors(n15) if e > 1]
    for (a, b) in pairs:
        U = [C[k] for k in range(20) if r3[k] in (a, b)]; mu = len(U)
        T = np.zeros(1 << mu, dtype=bool)
        for e in e15: T |= bad_at(U, e, mu // 2)
        idx = np.arange(1 << mu, dtype=np.int64); sg = 2 * popcount(idx) - mu
        hit = T & (sg != 0); c = int(hit.sum())
        key = (mu, 'a level of 7 live for C' if live7 else 'no level of 7 live for C')
        unions[key] += 1
        if c:
            withE[key] += 1; maxE[key] = max(maxE[key], c)
            sumsE.setdefault(key, set()).update(int(x) for x in np.unique(np.abs(sg[hit])))
            if not live7:
                fails += 1; print("FAIL: no level of 7 is live for C and a union has", c, "signings outside F_0 bad at some e > 1 prime to 15:", n, C, (a, b), flush=True)
print(f"seed {seed}, {secs:.0f} s: {total} multisets of twenty under (H), three unions each; unions with a failed clause: {fails}")
for key in sorted(unions):
    print(f"  unions of {key[0]} elements, {key[1]}: {unions[key]}; with signings outside F_0 bad at some e > 1 prime to 15: {withE[key]}; the most in one union: {maxE[key]}; their sums (absolute): {sorted(sumsE.get(key, []))}")
