"""Z20, test of Theorem 6 at full depth: a walk on Z_14175 = Z_(81*25*7) from a named multiset of builds.py.
The residues modulo 81 (the 3-tree) and the classes modulo 5 stay (so H holds with i = 1: one class modulo 5 is not met,
two classes of six, two of four); a move changes the residue modulo 25 inside the class modulo 5, or the residue modulo 7,
of one to three elements, or exchanges those of two elements.  Each multiset is counted exactly (zcnt); the program
ASSERTS |Z(C)| <= the bound of Theorem 6 for the first split (31850 for (8,6,6), 31848 for (16,2,2)).
A move is kept if |Z(C)| does not fall.  A small walk from one start: it bounds nothing.
usage: walk7.py NAME SEED SECONDS"""
import sys, time, random
import zcnt, builds
name = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed)
C0, n, z0 = builds.M[name]; assert n == 14175
split = tuple(sorted([sum(1 for x in C0 if x % 3 == r) for r in range(3)], reverse=True))
BOUND = {(8, 6, 6): 31850, (16, 2, 2): 31848}[split]
S = zcnt.Signings(20)
cur = [(x % 81, x % 25, x % 7) for x in C0]; z = z0
t0 = time.time(); tried = kept = 0; hist = {}; best = z
while time.time() - t0 < secs:
    new = list(cur)
    for _ in range(rng.choice((1, 1, 2, 3))):
        kind = rng.randrange(4); i, j = rng.sample(range(20), 2)
        a, b, c = new[i]
        if kind == 0: new[i] = (a, b % 5 + 5 * rng.randrange(5), c)
        elif kind == 1: new[i] = (a, b, rng.randrange(7))
        elif kind == 2: new[i], new[j] = (a, b, new[j][2]), (new[j][0], new[j][1], c)
        else:
            if b % 5 == new[j][1] % 5: new[i], new[j] = (a, new[j][1], c), (new[j][0], b, new[j][2])
    if new == cur: continue
    C = [zcnt.crt(list(r), [81, 25, 7]) for r in new]
    assert sorted(sum(1 for x in C if x % 5 == r) for r in range(5)) == [0, 4, 4, 6, 6]
    zz = zcnt.analyse(C, n, S)['Z']; tried += 1; hist[zz] = hist.get(zz, 0) + 1
    assert zz <= BOUND, (C, zz)
    if zz >= z:
        cur, z = new, zz; kept += 1
        if zz > best: best = zz; print('   above the start: %d at %s' % (zz, sorted(C)), flush=True)
print('%s, seed %d: start %d; %d multisets counted in %d s, %d moves kept; every |Z(C)| <= %d (asserted); the largest values met with their numbers of multisets: %s'
      % (name, seed, z0, tried, time.time() - t0, kept, BOUND, sorted(hist.items(), reverse=True)[:8]))
