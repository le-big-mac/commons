# Second look: (1) every number of three or more digits of the text as returned: is it still in the text as at the second look?
# (2) the old lines of the statements (part 1): which of them changed, and which numbers left them;
# (3) Proposition X's multiset against T21's third referee's: invariants under x -> u*x + t (u a unit).
import re, math, difflib
from collections import Counter as Cn
A = open('/home/agent3/lean/lift-check/even/round21/o21/result.as-returned.md').read()
B = open('/home/agent3/lean/lift-check/even/round21/o21/result.as-at-second-look.md').read()
na = set(re.findall(r'\d{3,}', A)); nb = set(re.findall(r'\d{3,}', B))
print("numbers of three or more digits in the text as returned:", len(na), "; missing from the text as at the second look:", sorted(na - nb))
al = A.split('\n'); bl = set(B.split('\n'))
i1 = next(i for i, s in enumerate(al) if s.startswith('## 1.')); i2 = next(i for i, s in enumerate(al) if s.startswith('## 2.')); i3 = next(i for i, s in enumerate(al) if s.startswith('## 3.'))
for name, lo, hi in (("part 1 (the statements)", i1, i2), ("part 2 (the proofs and the table)", i2, i3)):
    ch = [i for i in range(lo, hi) if al[i] not in bl]
    print(name, ": old lines", lo + 1, "to", hi, "; changed:", [i + 1 for i in ch])
    for i in ch:
        pool = [s for s in B.split('\n') if s.startswith(al[i][:32])] or B.split('\n')  # the new line that begins like the old one
        cand = max(pool, key=lambda s: difflib.SequenceMatcher(None, al[i][:300], s[:300], autojunk=False).ratio())
        oldn = Cn(re.findall(r'\d+', al[i])); newn = Cn(re.findall(r'\d+', cand))
        print("   old line", i + 1, ": numbers that left it:", sorted((oldn - newn).elements()))
n = 4849845
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
T = [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084, 662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379]
def pairs(Bm): return Cn(math.gcd((Bm[i] - Bm[j]) % n, n) for i in range(21) for j in range(i))
px, pt = pairs(X), pairs(T)
print("pairs of elements by the gcd of their difference with the modulus (an invariant of x -> u*x + t): equal:", px == pt)
print("   values where the two differ (gcd: pairs in Proposition X's, pairs in the other):", sorted((g, px[g], pt[g]) for g in set(px) | set(pt) if px[g] != pt[g])[:12])
