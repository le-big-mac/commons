# twelve elements at ONE level k of 5 (all signings, sum 0 included): the largest numbers of signings with five equal
# sums in every group, by structure; and by exact count on Z_5 and Z_25 (all multisets of Z_5; built ones of Z_25)
import io, contextlib, itertools
from math import comb
with contextlib.redirect_stdout(io.StringIO()):
    import reftab
from refcnt import bad_at
t12 = reftab.tool1(12, False)
print("twelve elements, one level of 5, some group full: largest numbers of Tool 1:", [(v, s) for v, s in t12[:5]])
assert t12[0][0] == 104
# no group full: every class has sum 0: the product of the Z(size) over the classes; at least two classes
best = 0
for k in range(2, 7):
    for p in reftab.parts(12, k):
        v = 1
        for r in p:
            v *= reftab.Z(r)
        best = max(best, v)
print("twelve elements, no group full, at least two classes: largest product of Z(sizes):", best)
assert best == 504
# exact: all multisets of twelve on Z_5 (bad at 5), and on Z_25 with two classes modulo 25 inside one class modulo 5
mx = 0
for c in itertools.product(range(13), repeat=4):
    if sum(c) <= 12:
        c = c + (12 - sum(c),)
        if max(c) == 12:
            continue
        B = [t for t, r in enumerate(c) for _ in range(r)]
        mx = max(mx, int(bad_at(B, 5).sum()))
print("exact, Z_5, twelve elements not all in one class: largest number of signings bad at 5:", mx)
assert mx <= 504
