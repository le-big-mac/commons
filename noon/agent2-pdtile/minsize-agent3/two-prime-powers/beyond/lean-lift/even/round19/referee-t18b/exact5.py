# Second look: Remark N18' (i), on which the first referee's road in Remark E666' rests.  For eighteen elements and
# ONE level of 5: every structure (full groups with five positive sizes each; the R other elements in subclasses of
# even size), the exact number of signings outside sum 0 with five equal sums in every group
#   sum over (s_G), sum s_G != 0, of prod_G prod_t C(r_t, (r_t + s_G)/2)  times  prod_u C(2a_u, a_u).
# Which values occur?  (A superset of the structures is harmless for "no value in 141..159, 163..168".)
from math import comb
from itertools import product


def parts(m, k, mx):
    """partitions of m into exactly k positive parts, each <= mx, nonincreasing"""
    if k == 0:
        if m == 0:
            yield ()
        return
    for a in range(min(mx, m - (k - 1)), 0, -1):
        for r in parts(m - a, k - 1, a):
            yield (a,) + r


def evenparts(R, mx):
    """partitions of R into even parts"""
    if R == 0:
        yield ()
        return
    for a in range(min(mx, R), 1, -1):
        if a % 2 == 0:
            for r in evenparts(R - a, a):
                yield (a,) + r


groups = {m: list(parts(m, 5, m)) for m in range(5, 19)}
values = {}
nstruct = 0


def rec(left, start, acc):
    """multisets of full groups (ordered by (size, tuple) nondecreasing index) using at most `left` elements"""
    yield acc
    for m in range(5, left + 1):
        for gi, g in enumerate(groups[m]):
            if (m, gi) >= start:
                yield from rec(left - m, (m, gi), acc + [g])


for gs in rec(18, (0, 0), []):
    if not gs:
        continue
    R = 18 - sum(sum(g) for g in gs)
    if R % 2:
        continue
    # the sums allowed in each full group
    ranges = []
    ok = True
    for g in gs:
        if len({x % 2 for x in g}) > 1:
            ok = False
            break
        ranges.append([s for s in range(-min(g), min(g) + 1) if (s - g[0]) % 2 == 0])
    if not ok:
        continue
    core = 0
    for ss in product(*ranges):
        if sum(ss) != 0:
            t = 1
            for g, s in zip(gs, ss):
                for r in g:
                    t *= comb(r, (r + s) // 2)
            core += t
    for ev in evenparts(R, R):
        nstruct += 1
        v = core
        for a in ev:
            v *= comb(a, a // 2)
        values.setdefault(v, []).append((tuple(gs), ev))
vals = sorted(values)
print('structures with full groups of one parity each and the other elements in even subclasses:', nstruct)
print('values between 130 and 260:', [v for v in vals if 130 <= v <= 260])
print('values above 256:', [v for v in vals if v > 256])
gap = [v for v in vals if 141 <= v <= 159 or 163 <= v <= 168]
print('values in 141..159 or 163..168:', gap)
assert not gap
for v in (140, 160, 162):
    print('  structures with', v, ':', values.get(v))
