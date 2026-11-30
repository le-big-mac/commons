# Second look: the EXACT numbers of signings outside sum 0 bad at 5^i, for every structure of one level of 5 of eighteen
# elements and every way to split the R other elements into subclasses of even size (my own program, from the formula of
# Tool 1 with (F1) in both directions).  Checks the author's addition "nor 141 to 159" and the seventeen structures of (ii).
from math import comb
from tabs import structures5, tool1

def even_splits(R, largest=None):
    # partitions of R into even parts
    if largest is None: largest = R
    if R == 0: yield (); return
    for a in range(min(largest, R), 1, -1):
        if a % 2 == 0:
            for rest in even_splits(R-a, a): yield (a,)+rest

vals = {}
for gs, R in structures5(18):
    if R % 2: continue
    base = tool1(gs, 0)            # sum over (s_G) with sum not 0 of the products; Z(0) = 1
    if base == 0: continue
    for sp in even_splits(R):
        f = 1
        for a in sp: f *= comb(a, a//2)
        vals.setdefault(base*f, []).append((gs, sp))
allv = sorted(vals)
print('exact numbers (one level, outside sum 0), all:', allv)
print('exact numbers from 130 to 260:', [v for v in allv if 130 <= v <= 260])
assert not [v for v in allv if 141 <= v <= 159 or 163 <= v <= 168]
print('none in 141..159 nor in 163..168 (asserted)')
for v in (140, 160, 162):
    print('  ', v, 'comes from', vals[v])
# the seventeen structures with a first-tool number above 140 and at most 256
sev = [(gs, R, tool1(gs, R)) for gs, R in structures5(18) if 140 < tool1(gs, R) <= 256]
print('structures with a first-tool number above 140 and at most 256:', len(sev))
for gs, R, t in sev:
    p1 = len(gs) <= 2 and R <= 6 and len(gs) + R//2 <= 4
    p2 = all(g[0]+g[1] <= 12 for g in gs)
    p3 = any(min(g) == 1 for g in gs) or (len(gs) == 1 and all(r % 2 == 0 and r <= 8 for r in gs[0]))
    assert p1 and p2 and p3, (gs, R, t)
print('for each of them (asserted): at most two full groups, R <= 6, at most four classes modulo 5^(i-1) (full groups + R/2); two subclasses of a full group have at most twelve elements; a subclass of one element, or one full group with even sizes of at most eight')
# which structures can have an exact number above 140 and at most 256
src = sorted({(gs, sum(sp)) for v in allv if 140 < v <= 256 for gs, sp in vals[v]})
print('structures (full groups; R) with an exact number above 140 and at most 256:', len(src), '; all among the seventeen:', all((gs, R) in [(a, b) for a, b, c in sev] for gs, R in src))
print('exact numbers at most 140, the largest five:', [v for v in allv if v <= 140][-5:])
