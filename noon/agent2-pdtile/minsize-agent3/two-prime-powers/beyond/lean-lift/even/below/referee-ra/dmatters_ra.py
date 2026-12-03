"""Referee: where does rule D change the bound for S' with the numbers of T24's "Given" alone?
Rows of three classes of one parity in which every pair of classes has at most 24 elements
(so NP of every pair is among T24's numbers), any total. Uses sprime() of rows_ra.py (its definitions only)."""
src = open("rows_ra.py", encoding="utf-8").read()
cut = src.index("claimed_rows = ")
exec(src[:cut])
tot_rows = 0; changed = []; dsmaller = []
for lo in (1, 2):
    for x in range(lo, 24, 2):
        for y in range(lo, x + 1, 2):
            for z in range(lo, y + 1, 2):
                if x + y > 24: continue          # the largest pair
                new, old, delta, mint = sprime(x, y, z)
                tot_rows += 1
                if delta < mint: dsmaller.append((x + y + z, (x, y, z), delta, mint))
                if new < old: changed.append((x + y + z, (x, y, z), new, old, x + y))
print("rows of three classes of one parity with every pair of at most 24 elements: %d" % tot_rows)
print("rows with total <= 24 among them where the bound changes: %d" % sum(1 for c in changed if c[0] <= 24))
print("delta < min(t_X,t_Y,t_Z) in %d rows; the smallest totals: %s" % (len(dsmaller), sorted(dsmaller)[:6]))
print("the bound for S' changes (rule D gives a smaller number) in %d rows:" % len(changed))
for c in sorted(changed):
    print("  total %d, row %s: with D %s, without D %s (ratio %.3f); largest pair %d elements" % (c[0], c[1], c[2], c[3], float(c[2]) / float(c[3]), c[4]))
if changed:
    print("smallest total with a change: %d; smallest 'largest pair' with a change: %d" % (min(c[0] for c in changed), min(c[4] for c in changed)))
    ev = [c for c in changed if c[0] % 2 == 0]; od = [c for c in changed if c[0] % 2 == 1]
    print("changed rows of an even total: %d (totals %s); of an odd total: %d (totals %s)" % (len(ev), sorted(set(c[0] for c in ev)), len(od), sorted(set(c[0] for c in od))))
