# proofwalk.py -- referee z20b.  Random walks around starts in which Z(U) meets N'(U) (3-split (10,6) kept, the residues
# modulo the power of 3 kept); for every multiset proofset.run ASSERTS that Z(U) lies in the set P_A that R1064's proof
# counts, and this program prints how often Z met N', the largest |P_A| and |Z(U)|, and every value above 828.
# usage: proofwalk.py SEED SECONDS
import sys, time, random, io, contextlib
sys.path.insert(0, 'counts')
import proofset
from zc20 import factor

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
starts = [
 (13365, [0, 10935, 11475, 9045, 4635, 2205, 12645, 10215, 1485, 6831], [8830, 6400, 12880, 7777, 8668, 649]),
 (93555, [0, 51030, 91665, 49140, 44730, 2205, 39375, 90405, 41580, 60291], [35560, 86590, 12880, 7777, 88858, 14014]),
 (31185, [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009], [1540, 12475, 6160, 17095, 30625, 1870]),
]
def crt_set(b, n, q, r):
    # the element congruent to b modulo n/q and to r modulo q (q a prime power factor of n, prime to n/q)
    m = n // q
    for t in range(q):
        c = b % m + m * t
        if c % q == r: return c
    raise ValueError
t0 = time.time(); total = 0; meets = 0; bigP = 0; bigZ = 0; bigZmeet = 0; above = []; fails = 0
maxmeet = 0
while time.time() - t0 < secs:
    n, X, Y = starts[rng.randrange(len(starts))]
    X = list(X); Y = list(Y)
    qs = [p**k for p, k in factor(n) if p != 3]
    for step in range(25):
        if time.time() - t0 >= secs: break
        # one move: an element (or two equal elements together) takes a new residue modulo one prime power q
        U = X + Y
        i = rng.randrange(16); q = rng.choice(qs)
        kind = rng.random()
        if kind < 0.5:
            r = rng.randrange(q)
        else:
            r = U[rng.randrange(16)] % q          # the residue of another element: makes congruences
        nb = crt_set(U[i], n, q, r)
        twins = [k for k in range(16) if U[k] == U[i]] if rng.random() < 0.5 else [i]
        for k in twins: U[k] = nb
        X2, Y2 = U[:10], U[10:]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pa, z = proofset.run(n, X2, Y2)        # asserts Z in P_A
        line = buf.getvalue()
        total += 1
        zn = int(line.split('|Z n N\'| = ')[1].split(';')[0])
        if zn > 0:
            meets += 1; bigZmeet = max(bigZmeet, z); maxmeet = max(maxmeet, zn)
        bigP = max(bigP, pa); bigZ = max(bigZ, z)
        if pa > 828 or z > 828: above.append((n, X2, Y2, pa, z))
        # keep the move if Z still meets N' or with probability 0.3
        if zn > 0 or rng.random() < 0.3: X, Y = X2, Y2
print(f"seed {seed}, {secs:.0f} s: {total} multisets with 3-split (10,6); in every one Z(U) lies in P_A (asserted by proofset.run); "
      f"Z(U) met N'(U) in {meets} of them (largest number of signings of Z in N': {maxmeet}; largest |Z| among them: {bigZmeet}); "
      f"largest |P_A| {bigP}, largest |Z(U)| {bigZ}; values above 828: {above}")
