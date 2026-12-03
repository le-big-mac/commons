# Role R, rule D against (R4), (R4'): on which rows was it computed, and where does it make the bound for S' smaller.
# Numbers: NP(r) for even r <= 24 of T24's "Given" only, so every row of three classes of one parity whose
# largest pair has at most 24 elements can be formed.
from math import comb, isqrt
from rules4_r import *

def rows_one_parity(maxpair, minclass):
    out = []
    for x in range(1, maxpair):
        for y in range(1, x + 1):
            if x + y > maxpair: continue
            for z in range(minclass, y + 1):
                if x % 2 == y % 2 == z % 2 and y >= minclass: out.append((x, y, z))
    return out

print("(1) rows of at most 24 elements in all (three classes of one parity)")
for minclass in (2, 1):
    rows = [r for r in rows_one_parity(24, minclass) if sum(r) <= 24]
    ch = [r for r in rows if sp_bound(NPt(r[0] + r[1]), NPt(r[0] + r[2]), NPt(r[1] + r[2]), *r, useD=True) < sp_bound(NPt(r[0] + r[1]), NPt(r[0] + r[2]), NPt(r[1] + r[2]), *r, useD=False)]
    ev = sum(1 for r in rows if r[0] % 2 == 0)
    print(f"  each class of at least {minclass}: {len(rows)} rows ({ev} of three even classes, {len(rows) - ev} of three odd classes); rule D makes the bound for S' smaller in {len(ch)}")
print("(2) rows whose pairs of classes all have at most 24 elements (so formed with the numbers of T24's \"Given\" alone)")
for minclass in (2, 1):
    rows = rows_one_parity(24, minclass); below = []; changed = []
    for r in rows:
        x, y, z = r
        tX, tY, tZ, uX, uY, uZ, dl = sp_parts(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z)
        a = sp_bound(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z, useD=False); d = sp_bound(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z, useD=True)
        if dl < min(tX, tY, tZ): below.append((sum(r), r, dl, min(tX, tY, tZ)))
        if d < a: changed.append((sum(r), r, a, d))
    print(f"  each class of at least {minclass}: {len(rows)} rows, of {min(sum(r) for r in rows)} to {max(sum(r) for r in rows)} elements; delta below every t in {len(below)}; the bound for S' smaller in {len(changed)}")
    for s, r, dl, t in sorted(below): print(f"    delta < min t: {r} ({s} elements): delta = {dl}, min t = {t}")
    for s, r, a, d in sorted(changed): print(f"    CHANGED: {r} ({s} elements; pairs {r[0] + r[1]}, {r[0] + r[2]}, {r[1] + r[2]}): S' at most {a} without rule D, {d} with it")
print("(3) the row (12,12,12) of thirty-six with the numbers of T24's \"Given\" (b(12), NP(24))")
r = (12, 12, 12); m = 36
E = e_sum(r); III = B[12] ** 3 - Z(12) ** 3
a = sp_bound(NPt(24), NPt(24), NPt(24), *r, useD=False); d = sp_bound(NPt(24), NPt(24), NPt(24), *r, useD=True)
target = (1 << m) // 6          # bad signings must be fewer than 2^36/6 = 2^36/sqrt(36)
room_a = target - comb(36, 18) - E - a - III; room_d = target - comb(36, 18) - E - d - III
print(f"  E = {E}; III outside F_0 by (R2) = {III}; S' at most {a} without rule D, {d} with it; C(36,18) = {comb(36, 18)}; floor(2^36/6) = {target}")
print(f"  left for N'(B) below 2^36/6: {room_a} without rule D ({room_a / comb(36, 18):.4f} of C(36,18)), {room_d} with it ({room_d / comb(36, 18):.4f} of C(36,18))")
print("(4) U(m) against NU(m) of T24's \"Given\", m = 5, ..., 23")
import re
uv = {int(a): int(b) for a, b in re.findall(r'm=\s*(\d+): patterns\s+\d+; U\(m\) =\s+(\d+);', open('psi3_r.out', encoding='utf-8').read())}
rat = [(m, uv[m], NUo[m], uv[m] / NUo[m]) for m in range(5, 24, 2)]
print("  " + "; ".join(f"{m}: {u}/{n} = {q:.3f}" for m, u, n, q in rat))
print(f"  smallest and largest ratio for m = 7, ..., 23: {min(q for m, u, n, q in rat if m >= 7):.3f}, {max(q for m, u, n, q in rat if m >= 7):.3f}")
