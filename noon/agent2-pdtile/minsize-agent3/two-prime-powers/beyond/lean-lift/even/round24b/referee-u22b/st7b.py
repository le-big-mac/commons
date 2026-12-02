# Referee u22b, second look: the branch of Statement 7 (b1) that my other runs did not meet: e = 5^i 7^l with sum +-14
# (fourteen equal signs on the class of fourteen, opposite signs on each class of two).  Built: (14,2,2,2,2) at 5 with
# the classes (7,5,2^5) at 7: the fourteen as (3,1,2^5), each class of two with one element in the class of the three
# and one in the class of the one.  Then residues changed at random; every multiset through st7.check7.
import sys, time, random
import st7, fam2 as F
seed = int(sys.argv[1]); maxsec = float(sys.argv[2])
rnd = random.Random(seed); t0 = time.time()
r5 = [0] * 14 + [1, 1, 2, 2, 3, 3, 4, 4]
r7 = [0, 0, 0, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6] + [0, 1] * 4
bases = [{5: r5, 7: r7}, {25: [5 * r for r in r5], 7: r7}, {5: r5, 49: [7 * r for r in r7]}, {5: r5, 7: r7, 11: [t % 11 for t in range(22)]}]
for res in bases:
    A, n = F.crt(res); s = st7.check7(A, n)
    m5 = [(k, len(v)) for k, v in s["bs"].items()]
    print("built on Z_%d: A = %s: |N'| = %d, |Exc| = %d, list %s at level %s" % (n, sorted(A), s["nprime"], s["exc"], s["list5"], s["level5"]))
while time.time() - t0 < maxsec:
    res = F.perturb(rnd.choice(bases), rnd, rnd.choice([1, 1, 2]))
    A, n = F.crt(res); st7.check7(A, n)
print("MODE st7b seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
for k in sorted(st7.ST):
    print("  %s: %d" % (k, st7.ST[k]))
