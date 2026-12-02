"""Second map: a small walk for the class C of twenty alone when C misses one class modulo 5 and has a given list of
sizes in the four others (for instance 8,4,4,4: C inside a full group (8,4,4,4,4); or 10,4,4,2: inside (10,4,4,4,2)).
C keeps the record's residues modulo 81 (the tree (8,6,6), (4,2,2), (2,2,2), (2,2,2)); its residues modulo 25 start at
random (the classes modulo 5 dealt at random with the given sizes; the second digit 0 or random) and are changed at
random: two elements exchange their residues, one element takes a new second digit, or four or five elements of one
class are fanned out over different second digits.  Counted exactly for each multiset (exactn, all 2^20 signings, the
15 divisors of 2025): z = the signings outside sum 0 and outside N'(C) that are bad at a divisor divisible by 3
(z <= |Z(C)|; 31776 is the tree's number).  A move is kept if z does not fall; several starts.  IT BOUNDS NOTHING.
usage: zwalk.py SIZES SEED SECONDS STARTS      (SIZES like 8,4,4,4)"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
from full24 import crt
sizes = [int(x) for x in sys.argv[1].split(',')]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); starts = int(sys.argv[4])
assert sum(sizes) == 20 and len(sizes) <= 4
rng = random.Random(seed)
REC = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]
r81 = [((p // 3) % 81) for p in REC for _ in (0, 1)]
S = exactn.Signings(20); n = 81 * 25; DS = exactn.divisors(n)
def zcount(r25):
    B = [crt([a, b], [81, 25]) for a, b in zip(r81, r25)]
    F0 = np.zeros(S.N, dtype=bool); Np = np.zeros(S.N, dtype=bool); B3 = np.zeros(S.N, dtype=bool)
    for d in DS:
        idx = S.bad_at(B, d)
        if len(idx) == 0: continue
        if d == 1: F0[idx] = True
        if d % 3: Np[idx] = True
        else: B3[idx] = True
    return int((B3 & ~F0 & ~Np).sum()), int((Np & ~F0).sum())
t0 = time.time(); allbest = 0; total = 0; hist = {}
for st in range(starts):
    order = list(range(20)); rng.shuffle(order); cur = [0] * 20; k = 0
    spread = rng.random() < 0.5
    for cls, s in enumerate(sizes):
        for _ in range(s):
            cur[order[k]] = cls + (5 * rng.randrange(5) if spread else 0); k += 1
    z, npc = zcount(cur); best = z; tried = 0
    print('seed %d start %d (list %s, second digits %s): z = %d, |N\'(C)| = %d' % (seed, st, sizes, 'random' if spread else '0', z, npc), flush=True)
    while time.time() - t0 < secs * (st + 1) / starts:
        new = list(cur); kind = rng.randrange(4)
        if kind == 0:
            i, j = rng.sample(range(20), 2); new[i], new[j] = new[j], new[i]
        elif kind == 1:
            i = rng.randrange(20); new[i] = new[i] % 5 + 5 * rng.randrange(5)
        elif kind == 2:
            i, j = rng.sample(range(20), 2); new[i], new[j] = new[j], new[i]; new[i] = new[i] % 5 + 5 * rng.randrange(5)
        else:
            cls = rng.randrange(len(sizes)); members = [i for i in range(20) if new[i] % 5 == cls]
            if len(members) >= 5:
                pick = rng.sample(members, rng.choice((4, 5))); digs = rng.sample(range(5), len(pick))
                for i, dg in zip(pick, digs): new[i] = cls + 5 * dg
        if new == cur: continue
        zz, nn = zcount(new); tried += 1; total += 1; hist[zz] = hist.get(zz, 0) + 1
        if zz >= z:
            cur, z = new, zz
            if zz > best:
                best = zz; print('   after %d multisets: z = %d, |N\'(C)| = %d, residues modulo 25: %s' % (tried, zz, nn, new), flush=True)
    allbest = max(allbest, best)
top = sorted(hist.items(), reverse=True)[:8]
print('seed %d, list %s: %d multisets counted in %d s over %d starts; the largest z: %d; the largest values met with their numbers of multisets: %s' % (seed, sizes, total, time.time() - t0, starts, allbest, top), flush=True)
