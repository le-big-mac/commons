"""Plan for twenty-four elements: a small walk around the construction of part 3.3, for the class C of twenty alone.
C keeps the record's residues modulo 81 (C divided by 3: the tree (8,6,6), (4,2,2), (2,2,2), (2,2,2)); its residues
modulo 25 start from the construction (variant a) and are changed at random: two elements exchange their residues
modulo 25, or one element takes a new class modulo 25 inside its class modulo 5, or two elements of different classes
modulo 5 exchange places and one of them is moved inside its new class.  One class modulo 5 stays empty throughout
(C misses a class).  Counted exactly for each multiset (exactn, all 2^20 signings, the 15 divisors of 2025):
z = the signings outside sum 0 and outside N'(C) that are bad at a divisor divisible by 3 (31776 for the record's C,
31848 for the construction).  A move is kept if z does not fall.  A SMALL WALK FROM ONE START: it bounds nothing.
usage: climb25.py SEED SECONDS"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
from full24 import crt
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
REC = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]          # the ten pairs of C
r25a = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15, (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,
        (45270, 0): 20, (45270, 1): 22, (66912, 0): 20, (66912, 1): 22, (55557, 0): 3, (55557, 1): 3, (42759, 0): 3, (42759, 1): 3,
        (17205, 0): 4, (17205, 1): 4, (79602, 0): 4, (79602, 1): 4}
keys = sorted(r25a)
r81 = [((p // 3) % 81) for p, k in keys]                 # C divided by 3 (all of C is 0 modulo 3)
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
cur = [r25a[k] for k in keys]
rec = [p % 5 for p, k in keys]
z0, np0 = zcount(rec); z, npc = zcount(cur)
print('seed %d: the record\'s C (residues modulo 5 only): z = %d, |N\'(C)| = %d; the construction: z = %d, |N\'(C)| = %d' % (seed, z0, np0, z, npc), flush=True)
best = z; t0 = time.time(); tried = kept = 0; hist = {}
while time.time() - t0 < secs:
    new = list(cur); kind = rng.randrange(3)
    for _ in range(rng.choice((1, 1, 2, 3))):
        i, j = rng.sample(range(20), 2)
        if kind == 0: new[i], new[j] = new[j], new[i]
        elif kind == 1: new[i] = new[i] % 5 + 5 * rng.randrange(5)
        else:
            new[i], new[j] = new[j], new[i]; new[i] = new[i] % 5 + 5 * rng.randrange(5)
    if new == cur: continue
    zz, nn = zcount(new); tried += 1; hist[zz] = hist.get(zz, 0) + 1
    if zz >= z:
        cur, z = new, zz; kept += 1
        if zz > best:
            best = zz; print('   after %d multisets: z = %d, |N\'(C)| = %d, residues modulo 25: %s' % (tried, zz, nn, new), flush=True)
top = sorted(hist.items(), reverse=True)[:6]
print('seed %d: %d multisets counted in %d s, %d moves kept; the largest z: %d; the largest values met with their numbers of multisets: %s' % (seed, tried, time.time() - t0, kept, best, top), flush=True)
