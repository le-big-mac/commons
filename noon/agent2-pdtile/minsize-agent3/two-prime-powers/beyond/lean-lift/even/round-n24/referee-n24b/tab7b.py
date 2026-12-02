# Referee n24b: Tool 1 for the prime 7, twenty-four elements (own code): the numbers of signings outside sum 0 with
# equal sums in every full group, by structure, from the top (used in my argument for the four heavy lists).
from math import comb
def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0
def parts_exact(n, k, lo):
    def rec(n, k, hi):
        if k == 0:
            if n == 0:
                yield ()
            return
        for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
            if a * k < n:
                break
            for rest in rec(n - a, k - 1, a):
                yield (a,) + rest
    yield from rec(n, k, n)
groups = []
for tot in range(7, 25):
    groups += [g for g in parts_exact(tot, 7, 1) if len({x % 2 for x in g}) == 1]
def tool1(gs, R):
    if R % 2:
        return 0
    def rec(j, ssum):
        if j == len(gs):
            return 1 if ssum else 0
        g = gs[j]; m = min(g); t = 0
        for s in range(-m, m + 1):
            if (s - g[0]) % 2:
                continue
            w = 1
            for r in g:
                w *= comb(r, (r + s) // 2)
            t += w * rec(j + 1, ssum + s)
        return t
    return rec(0, 0) * Z(R)
rows = []
def rec(start, chosen, used):
    if chosen:
        v = tool1(chosen, 24 - used)
        if v:
            rows.append((v, tuple(chosen), 24 - used))
    for j in range(start, len(groups)):
        if used + sum(groups[j]) <= 24:
            rec(j, chosen + [groups[j]], used + sum(groups[j]))
rec(0, [], 0)
rows.sort(reverse=True)
print('Tool 1 for 7, twenty-four elements, from the top:', '; '.join(str(gs) + ';' + str(R) + ': ' + str(v) for v, gs, R in rows[:9]))
assert [v for v, gs, R in rows[:8]] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024]
assert all(len(gs) == 1 and R == 0 for v, gs, R in rows[:7])
print('the seven numbers above 1024 are those of one full group that is all of B: asserted')
