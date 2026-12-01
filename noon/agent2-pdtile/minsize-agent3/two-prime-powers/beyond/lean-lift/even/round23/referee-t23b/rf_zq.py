# Referee's table for Lemma Z23, written from Proposition M2 (c), (d) as stated in the text (not from zq23.py).
# A standard level of q for twenty-three elements: k >= 1 single elements, q - k T-pieces of sizes >= 2,
# U-pieces (sizes >= 1 here; a U-piece of one element makes every F empty).  S_3, S_5, S_7 have 2, 4, 6 elements.
# |F_q(P; v, e)| = product over the pieces of #(signings of the free elements with sum (v or 0) + sum of e_p over the sets in the piece).
from math import comb
from itertools import product
import sys

M = 23
SZ = {3: 2, 5: 4, 7: 6}
PAIRS = [(3, 5), (3, 7), (5, 7)]


def parts(total, count, least, most=None):
    """partitions of total into exactly count parts, each >= least, nonincreasing."""
    if most is None:
        most = total
    if count == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(most, total - least * (count - 1)), least - 1, -1):
        if first * count < total:
            break
        for rest in parts(total - first, count - 1, least, first):
            yield (first,) + rest


def parts_any(total, least, most=None):
    """partitions of total into any number of parts each >= least."""
    if most is None:
        most = total
    if total == 0:
        yield ()
        return
    for first in range(min(most, total), least - 1, -1):
        for rest in parts_any(total - first, least, first):
            yield (first,) + rest


def nsum(f, s):
    if f < 0 or abs(s) > f or (f + s) % 2:
        return 0
    return comb(f, (f + s) // 2)


def fsize(T, U, P, where):
    """|F_q(P)| : union over v and e (disjoint for different (v, e) since the signs on S^q and S_p differ).
    T, U: sizes of pieces; where: dict p -> ('T', i) or ('U', i) for p in P."""
    tot = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for kind, sizes in (('T', T), ('U', U)):
                for i, s in enumerate(sizes):
                    free = s
                    target = v if kind == 'T' else 0
                    for p, ep in zip(P, e):
                        if where[p] == (kind, i):
                            free -= SZ[p]
                            target += ep
                    pr *= nsum(free, target)
                    if pr == 0:
                        break
                if pr == 0:
                    break
            tot += pr
    return tot


def structures(q, uleast):
    for k in range(1, q + 1):
        r = q - k
        for tsum in range(2 * r, M - k + 1):
            for T in parts(tsum, r, 2):
                rest = M - k - tsum
                for U in parts_any(rest, uleast):
                    yield k, T, U


def name(q, k, T, U):
    return '((%s%s1^%d); %s)' % (','.join(map(str, T)), ',' if T else '', k, ','.join(map(str, U)) if U else '0')


def run(q):
    vals = {}
    nstruct = 0
    nplace = 0
    nplace_sym = 0
    loose_best = (-1, None)
    loose_all = {}
    for k, T, U in structures(q, 2):
        nstruct += 1
        pieces = [('T', i) for i in range(len(T))] + [('U', i) for i in range(len(U))]
        size = {('T', i): s for i, s in enumerate(T)}
        size.update({('U', i): s for i, s in enumerate(U)})
        f0 = fsize(T, U, (), {})
        seen_sym = set()
        for pl in product([None] + pieces, repeat=3):
            used = {}
            ok = True
            for p, w in zip((3, 5, 7), pl):
                if w is not None:
                    used[w] = used.get(w, 0) + SZ[p]
                    if used[w] > size[w]:
                        ok = False
                        break
            if not ok:
                continue
            nplace += 1
            # a placement up to exchanging pieces of one kind and size
            key = tuple((None if w is None else (w[0], size[w])) for w in pl)
            same = tuple(tuple(pl[i] == pl[j] for j in range(3)) for i in range(3))
            seen_sym.add((key, same))
            where = {p: w for p, w in zip((3, 5, 7), pl)}
            val = f0
            comp = [f0]
            for P in PAIRS:
                if where[P[0]] is not None and where[P[1]] is not None:
                    x = fsize(T, U, P, where)
                else:
                    x = 0
                comp.append(x)
                val += x
            vals.setdefault(val, []).append((name(q, k, T, U), tuple(None if w is None else '%s%d#%d' % (w[0], size[w], w[1]) for w in pl), tuple(comp)))
        nplace_sym += len(seen_sym)
        # loose: each pair placed alone
        best = []
        for P in PAIRS:
            b = 0
            for w0 in pieces:
                for w1 in pieces:
                    need = {}
                    need[w0] = need.get(w0, 0) + SZ[P[0]]
                    need[w1] = need.get(w1, 0) + SZ[P[1]]
                    if all(need[w] <= size[w] for w in need):
                        b = max(b, fsize(T, U, P, {P[0]: w0, P[1]: w1}))
            best.append(b)
        lv = f0 + sum(best)
        loose_all[lv] = loose_all.get(lv, 0) + 1
        if lv > loose_best[0]:
            loose_best = (lv, (name(q, k, T, U), f0, best))
    # structures with a U-piece of one element: every F is empty by M2 (b); count them only
    n_all = sum(1 for _ in structures(q, 1))
    top = sorted(vals, reverse=True)
    print('q = %d: structures (no U-piece of one element): %d (with such pieces allowed: %d); placements with pieces labelled: %d; up to equal pieces: %d' % (q, nstruct, n_all, nplace, nplace_sym))
    print('   values from the top:', top[:8])
    for v in top[:2]:
        where = sorted(set(vals[v]), key=str)
        print('   %d at %d placement(s):' % (v, len(where)))
        for w in where[:12]:
            print('      ', w)
    print('   loose (each pair placed alone): largest', loose_best, '; loose values from the top', sorted(loose_all, reverse=True)[:5])
    return top, vals, loose_best


if __name__ == '__main__':
    want = {11: (3774, 3684, 3774), 13: (994, 944, 1020), 17: (76, 70, 76), 19: (20, 18, 20)}
    for q in (11, 13, 17, 19):
        top, vals, lb = run(q)
        assert top[0] == want[q][0] and top[1] == want[q][1] and lb[0] == want[q][2], (q, top[:3], lb)
    print('ASSERTED: the largest and second values and the loose largest values are those of Lemma Z23')
