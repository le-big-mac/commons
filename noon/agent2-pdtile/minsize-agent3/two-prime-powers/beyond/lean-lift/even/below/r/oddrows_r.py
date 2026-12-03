# Role R: the odd rules as a table for m = 5, ..., 23 with the numbers of T24's "Given" for the classes;
# the largest row must not be below the exact value b(m). Also: rule D against (R4) for the rows of three
# classes of one parity up to 24 elements (does it change a number there?).
from rules_r import *

print("odd m: largest row by the odd rules (N + II + III), the exact value b(m), and the rule for os")
for m in range(3, 24, 2):
    best = (-1, None); osb = (-1, None); below = []
    for sp in splits(m):
        II, III, IIo, kind = odd_row(sp)
        row = NUo[m] + II + III; orow = NUo[m] + IIo + III
        if row > best[0]: best = (row, sp)
        if orow > osb[0]: osb = (orow, sp)
    ok = best[0] >= B[m]
    ost = OS_TEXTS.get(m)
    print(f"m={m:2d}: rows {len(splits(m)):3d}; largest row {best[0]:7d} at {best[1]}; exact b(m) {B[m]:7d}; not below: {ok};"
          f" os by the rule {min(osb[0], best[0]):7d} at {osb[1]}; os in the texts' lists: {ost}")

print()
print("rule D against (R4), (R4'): rows of three classes of one parity, each at least 2, at most 24 elements")
n_rows = 0; n_changed = 0
for m in range(6, 25):
    for sp in splits(m):
        if len(sp) != 3 or sp[2] < 2: continue
        x, y, z = sp
        if not (x % 2 == y % 2 == z % 2): continue
        n_rows += 1
        a = sp_bound(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z, useD=False)
        d = sp_bound(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z, useD=True)
        assert d <= a
        if d < a:
            n_changed += 1; print("  changed:", sp, a, "->", d)
print(f"rows: {n_rows}; rows where rule D makes the bound for S' smaller: {n_changed}")

# the rule for os with Remark O7 (rows (a, c), c in {2, 4}: III with a sum other than +-3 is at most b(c) * os(a)),
# formed recursively from os'(1) = os'(3) = 0 with the rule's own numbers; and the row (m-2,1,1) of the rule for os
print()
print("os with Remark O7, recursively (os7), beside the rule without it, and the os number of the row (m-2,1,1)")
os7 = {1: 0}
for m in range(3, 24, 2):
    best = (-1, None)
    for sp in splits(m):
        II, III, IIo, kind = odd_row(sp)
        if kind == 'two classes':
            a, c = sp
            od, ev = (a, c) if a % 2 else (c, a)
            if ev in (2, 4): III = B[ev] * os7[od]
        orow = NUo[m] + IIo + III
        if orow > best[0]: best = (orow, sp)
    os7[m] = min(best[0], B[m])
    II, III, IIo, kind = odd_row((m - 2, 1, 1)) if m >= 3 else (0, 0, 0, '')
    print(f"m={m:2d}: os with O7 {os7[m]:7d} at {best[1]}; row (m-2,1,1): os number {NUo[m] + IIo + III}; os in the texts' lists: {OS_TEXTS.get(m)}")
