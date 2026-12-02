# Referee u22a: Statement 2 (C), the number 8, by enumeration of the structures (from the conditions, not from the text's lists).
# v = +.  eta_z has + on twenty-one elements and - on z.
from itertools import combinations_with_replacement as cwr

def partitions(n, k, lo=1):
    """partitions of n into exactly k parts >= lo, as non-increasing tuples"""
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(n - lo * (k - 1), lo - 1, -1):
        for rest in partitions(n - first, k - 1, lo):
            if not rest or rest[0] <= first:
                yield (first,) + rest

def all_parts(n):
    """all partitions of n (any number of parts >= 1)"""
    if n == 0:
        yield ()
        return
    for k in range(1, n + 1):
        yield from partitions(n, k)

# (1) level c of 13: G = thirteen subclasses (at least one single element), R elements outside in subclasses;
# necessary: every subclass T of G has sigma(T) = 1 modulo 7, every outside U has sigma(U) = 0 modulo 7, |U| != 1, 3.
print('(1) structures of level c of 13 that allow a place z (sizes of G; outside subclasses; size of the subclass of z, in G or outside):')
found = set()
for R in range(0, 10):
    for G in partitions(22 - R, 13):
        if 1 not in G:
            continue
        for O in all_parts(R):
            if any(u in (1, 3) for u in O):
                continue
            # z in a subclass of G of size t (not a single element) or in an outside subclass of size u
            for where, sizes, other in (('G', G, O), ('out', O, G)):
                for t in set(sizes):
                    if where == 'G' and t == 1:
                        continue
                    okG = True
                    okO = True
                    Gs = list(G)
                    Os = list(O)
                    if where == 'G':
                        Gs.remove(t)
                        zsum = t - 2
                        okG = (zsum - 1) % 7 == 0
                    else:
                        Os.remove(t)
                        zsum = t - 2
                        okO = zsum % 7 == 0
                    okG = okG and all((x - 1) % 7 == 0 for x in Gs)
                    okO = okO and all(x % 7 == 0 for x in Os)
                    if okG and okO:
                        found.add((G, O, where, t))
for f in sorted(found):
    print('   ', f)
print('   number of (structure, place) kinds:', len(found), '; different subclasses for z within one structure:',
      max(sum(1 for g in found if g[:2] == f[:2]) for f in found))

# (2) Y of nine elements outside G (eight + and z), bad at a power of 7 with sum 7: one live level for Y, one full group H
# with seven equal sums 1, classes outside H with sum 0.  Count the places z for each structure.
def places(n, minus_fixed):
    """n elements; minus_fixed = 1 if a marked element b0 with sign - is among them (else 0); structure = (sizes of H; outside classes);
    returns dict structure -> largest number of places z over the positions of b0"""
    out = {}
    for R in range(0, n - 6):
        for H in partitions(n - R, 7):
            for O in all_parts(R):
                classes = [('H', s) for s in H] + [('O', s) for s in O]
                best = 0
                b0_options = range(len(classes)) if minus_fixed else [None]
                detail = []
                for ib in b0_options:
                    cnt = 0
                    for iz in range(len(classes)):
                        ok = True
                        for i, (kind, s) in enumerate(classes):
                            minus = (1 if i == ib else 0) + (1 if i == iz else 0)
                            if minus > s:
                                ok = False
                                break
                            sm = s - 2 * minus
                            if sm != (1 if kind == 'H' else 0):
                                ok = False
                                break
                        if ok:
                            # z is any element of class iz other than b0
                            cnt += classes[iz][1] - (1 if iz == ib else 0)
                    if cnt:
                        detail.append((classes[ib] if ib is not None else None, cnt))
                    best = max(best, cnt)
                if best:
                    out[(H, O)] = (best, sorted(set(detail)))
    return out

print('(2) nine elements (Y outside G), structures (sizes of H; classes outside H) with the number of places z:')
r9 = places(9, 0)
for k, v in sorted(r9.items()):
    print('   ', k, ': places', v[0])
print('   largest:', max(v[0] for v in r9.values()))
print('(3) eleven elements (Y of ten with b0), structures (sizes of H; classes outside H): largest number of places z; by the class of b0:')
r11 = places(11, 1)
for k, v in sorted(r11.items()):
    print('   ', k, ': places', v[0], '; (class of b0, places):', v[1])
print('   largest:', max(v[0] for v in r11.values()))
