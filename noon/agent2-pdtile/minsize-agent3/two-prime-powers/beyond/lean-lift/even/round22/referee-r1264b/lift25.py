"""Referee: the planner's multiset of the row (Z_8505, (10,4,4,2,2) modulo 5) lifted to Z_42525 = Z_(8505*5) so that the
class of ten modulo 5 (it is Y u Z) is one full group (2,2,2,2,2) modulo 25 and every other class modulo 5 lies in one
class modulo 25; then also lifted by 11 (pairs in the eleven classes modulo 11).  Exact counts by row22.analyse."""
import sys, itertools, random, time
import row22

Pl = [1107, 2244, 2826, 3129, 3335, 4550, 5256, 5868, 6115, 6520, 6925]
n0 = 8505
by5 = {}
for p in Pl:
    by5.setdefault(p % 5, []).append(p)
ten = [c for c, v in by5.items() if len(v) == 5]
assert len(ten) == 1
ten = ten[0]
print('pairs by class modulo 5:', {c: v for c, v in by5.items()}, '; the class of five pairs:', ten)
print('classes modulo 3 of the pairs:', {p: p % 3 for p in Pl})


def lift(perm, others_same=True):
    """perm: for the five pairs of the class of ten, the multiple t of 8505 added (b + 8505 t = b + 5 t modulo 25)"""
    out = []
    for c, v in by5.items():
        if c == ten:
            # want the five pairs in the five classes modulo 25 above c: residues c + 5*k, k = perm
            for p, k in zip(v, perm):
                t = next(t for t in range(5) if (p + n0 * t) % 25 == c + 5 * k)
                out.append(p + n0 * t)
        else:
            for p in v:
                t = next(t for t in range(5) if (p + n0 * t) % 25 == c) if others_same else 0
                out.append(p + n0 * t)
    return sorted(out)


mode = sys.argv[1]
T0 = time.time()
if mode == 'one':
    P25 = lift((0, 1, 2, 3, 4))
    B = [p for p in P25 for _ in (0, 1)]
    r = row22.analyse(B, n0 * 5, want_hist=True)
    B11 = [row22.crt(p, n0 * 5, a, 11) for p, a in zip(P25, range(11)) for _ in (0, 1)]
    r = row22.analyse(B11, n0 * 55, want_hist=True)
elif mode == 'perms':
    best = (0, None)
    seen = {}
    for perm in itertools.permutations(range(5)):
        if perm[0] != 0:
            continue      # a shift of all five residues by a multiple of 5 is a translation of the class... not of B; keep 24
        if time.time() - T0 > 600:
            print('time limit; stopped'); break
        P25 = lift(perm)
        B = [p for p in P25 for _ in (0, 1)]
        r = row22.analyse(B, n0 * 5, verbose=False)
        key = (r['bad'], r['III'], r['S'], r['N'], r['kinds'])
        seen[key] = seen.get(key, 0) + 1
        if r['viol']:
            print('VIOLATION', r['viol'], B)
        if r['bad'] > best[0]:
            best = (r['bad'], B)
            print('best so far', r['bad'], 'perm', perm, key); sys.stdout.flush()
    print('values (bad, III°, S\', N\', kinds) with the number of permutations:')
    for k in sorted(seen, reverse=True):
        print('  ', k, seen[k])
    print('best', best)
