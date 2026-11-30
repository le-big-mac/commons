# Referee's own table for Lemma Z21, written from Proposition M2 (c), (d) of the text (not from zq21.py / zq21b.py).
# |Z_q| = sum over the admissible (P; v, e), P empty or a pair of primes among 3, 5, 7, of the product over the pieces
# of the number of signings of the free elements of the piece with sum (v for a T-piece, 0 for a U-piece)
# + sum of e_p over the sets S_p (p in P) inside the piece.
import sys
from math import comb
from itertools import product, combinations

M = 21
SZ = {3: 2, 5: 4, 7: 6}


def nsum(f, s):
    if abs(s) > f or (f + s) % 2:
        return 0
    return comb(f, (f + s) // 2)


def parts(total, least, largest=None):
    """partitions of total into parts >= least (non-increasing)"""
    if largest is None:
        largest = total
    if total == 0:
        yield ()
        return
    for x in range(min(total, largest), least - 1, -1):
        for rest in parts(total - x, least, x):
            yield (x,) + rest


def parts_exact(total, count, least, largest=None):
    if largest is None:
        largest = total
    if count == 0:
        if total == 0:
            yield ()
        return
    for x in range(min(total, largest), least - 1, -1):
        if total - x < least * (count - 1):
            continue
        for rest in parts_exact(total - x, count - 1, least, x):
            yield (x,) + rest


def fsize(T, U, P, place):
    """|F_q(P)| summed over the signs; place[p] = ('T', i) or ('U', i) for p in P"""
    tot = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for i, t in enumerate(T):
                free = t
                s = v
                for p, ep in zip(P, e):
                    if place[p] == ('T', i):
                        free -= SZ[p]
                        s += ep
                pr *= nsum(free, s)
                if not pr:
                    break
            if pr:
                for i, u in enumerate(U):
                    free = u
                    s = 0
                    for p, ep in zip(P, e):
                        if place[p] == ('U', i):
                            free -= SZ[p]
                            s += ep
                    pr *= nsum(free, s)
                    if not pr:
                        break
            tot += pr
    return tot


def structures(q):
    for k in range(0, q + 1):
        r = q - k
        for tT in range(2 * r, M - k + 1):
            for T in parts_exact(tT, r, 2):
                for U in parts(M - k - tT, 1):
                    yield k, T, U


def name(q, k, T, U):
    return "((%s%s); %s)" % (",".join(map(str, T)) + ("," if T else ""), "1^%d" % k, ",".join(map(str, U)) if U else "0")


def main():
    for q in (11, 13, 17, 19):
        nstruct = 0
        nstruct_noU1 = 0
        nplace = 0
        vals = {}
        loose_best = (-1, None)
        sharp_best = (-1, None)
        sharp_vals = {}
        canon = set()
        canon2 = set()
        for k, T, U in structures(q):
            nstruct += 1
            if 1 not in U:
                nstruct_noU1 += 1
            pieces = [('T', i) for i in range(len(T))] + [('U', i) for i in range(len(U))]
            size = {('T', i): t for i, t in enumerate(T)}
            size.update({('U', i): u for i, u in enumerate(U)})
            f0 = fsize(T, U, (), {})
            # (1) pairwise disjoint: every map of the three sets to a piece or to None, with room
            for pl in product([None] + pieces, repeat=3):
                place = dict(zip((3, 5, 7), pl))
                used = {}
                for p, c in place.items():
                    if c is not None:
                        used[c] = used.get(c, 0) + SZ[p]
                if any(used[c] > size[c] for c in used):
                    continue
                nplace += 1
                v = f0
                detail = [((), f0)]
                for P in combinations((3, 5, 7), 2):
                    if place[P[0]] is not None and place[P[1]] is not None:
                        x = fsize(T, U, P, place)
                        v += x
                        detail.append((P, x))
                # canonical description of the placement: sizes of the pieces
                desc = tuple((p, None if c is None else (c[0], size[c], tuple(sorted(p2 for p2 in (3, 5, 7) if place[p2] == c))))
                             for p, c in place.items())
                vals.setdefault(v, set()).add((name(q, k, T, U), desc, tuple(detail)))
                if 1 not in U:
                    canon.add((name(q, k, T, U), desc))
                    canon2.add((name(q, k, T, U), tuple(sorted((c[0], size[c], tuple(sorted(p2 for p2 in (3, 5, 7) if place[p2] == c))) for c in used))))
            # (2) not pairwise disjoint, the text's bound: each pair placed alone
            best_pair = {}
            for P in combinations((3, 5, 7), 2):
                b = 0
                for c0 in pieces:
                    for c1 in pieces:
                        if c0 == c1:
                            if SZ[P[0]] + SZ[P[1]] > size[c0]:
                                continue
                        elif SZ[P[0]] > size[c0] or SZ[P[1]] > size[c1]:
                            continue
                        b = max(b, fsize(T, U, P, {P[0]: c0, P[1]: c1}))
                best_pair[P] = b
            lo = f0 + sum(best_pair.values())
            if lo > loose_best[0]:
                loose_best = (lo, (name(q, k, T, U), f0, dict(best_pair)))
            # (3) not pairwise disjoint, exactly: at most two pairs are admissible, they share a prime p0, and the two
            # other sets meet, so lie in ONE piece, which has room for their union (at least the larger of them)
            sh = f0 + max(best_pair.values())  # one admissible pair only
            sharp_vals.setdefault(f0, set()).add((name(q, k, T, U), 'no pair'))
            for P in combinations((3, 5, 7), 2):
                for c0 in pieces:
                    for c1 in pieces:
                        if c0 == c1:
                            if SZ[P[0]] + SZ[P[1]] > size[c0]:
                                continue
                        elif SZ[P[0]] > size[c0] or SZ[P[1]] > size[c1]:
                            continue
                        x = f0 + fsize(T, U, P, {P[0]: c0, P[1]: c1})
                        sharp_vals.setdefault(x, set()).add((name(q, k, T, U), 'one pair %s in pieces of %d, %d%s' % (P, size[c0], size[c1], ' (the same)' if c0 == c1 else '')))
            for p0 in (3, 5, 7):
                p1, p2 = [p for p in (3, 5, 7) if p != p0]
                for c0 in pieces:
                    for c1 in pieces:
                        need = max(SZ[p1], SZ[p2])
                        if c0 == c1:
                            if SZ[p0] + need > size[c0]:
                                continue
                        elif SZ[p0] > size[c0] or need > size[c1]:
                            continue
                        x = f0 + fsize(T, U, tuple(sorted((p0, p1))), {p0: c0, p1: c1}) + fsize(T, U, tuple(sorted((p0, p2))), {p0: c0, p2: c1})
                        sh = max(sh, x)
                        sharp_vals.setdefault(x, set()).add((name(q, k, T, U), 'two pairs with the common prime %d, S_%d in a piece of %d, the two others in a piece of %d%s' % (p0, p0, size[c0], size[c1], ' (the same)' if c0 == c1 else '')))
            if sh > sharp_best[0]:
                sharp_best = (sh, name(q, k, T, U))
        top = sorted(vals, reverse=True)
        print("q = %d: structures %d (without a U-piece of one element %d); with placements %d; values from the top: %s"
              % (q, nstruct, nstruct_noU1, nplace, top[:6]))
        for v in top[:2]:
            for item in sorted(vals[v], key=str):
                print("   %d at %s  placement %s  parts %s" % (v, item[0], item[1], item[2]))
        print("   not pairwise disjoint, each pair placed alone (the text's (Z0)): %d at %s" % loose_best)
        print("   not pairwise disjoint, exact rule (two pairs with a common prime, the other two sets in one piece): %d at %s" % sharp_best)
        print("   structures without a U-piece of one element, with placements up to the order of equal pieces: %d (%d)" % (len(canon), len(canon2)))
        stop = sorted(sharp_vals, reverse=True)
        print("   not pairwise disjoint, exact rule: all values from the top: %s" % stop[:8])
        for v in stop[:4]:
            for item in sorted(sharp_vals[v]):
                print("      %d at %s: %s" % (v, item[0], item[1]))
        sys.stdout.flush()


main()
