# the numbers of distributions of part 3 (5): twelve pairs (six of X, three of Y, three of Z) over five classes,
# up to the order of the classes and the exchange of Y and Z
def comps(total, k=5):
    if k == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, k - 1): yield (a,) + r
seen = set(); full = set()
for kX in comps(6):
    for kY in comps(3):
        for kZ in comps(3):
            c = min(tuple(sorted(zip(kX, kY, kZ))), tuple(sorted(zip(kX, kZ, kY))))
            seen.add(c)
            if all(a + b + cc > 0 for a, b, cc in c): full.add(c)
print("distributions up to the order of the classes and the exchange of Y and Z:", len(seen), "; meeting all five classes:", len(full), "; every third of all:", len(range(0, len(seen), 3)))
LIST5 = {(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2)}
tab = {}
for c in full:
    s = tuple(sorted((2 * (a + b + cc) for a, b, cc in c), reverse=True))
    lxy = tuple(sorted((2 * (a + b) for a, b, cc in c), reverse=True)) in LIST5
    lxz = tuple(sorted((2 * (a + cc) for a, b, cc in c), reverse=True)) in LIST5
    tab[(s, lxy and lxz)] = tab.get((s, lxy and lxz), 0) + 1
print("both unions large among those meeting all five classes:", sum(v for (s, b), v in tab.items() if b))
print("by list and 'both unions large':", sorted(tab.items(), key=lambda kv: (kv[0][1] is False, kv[0][0])))
