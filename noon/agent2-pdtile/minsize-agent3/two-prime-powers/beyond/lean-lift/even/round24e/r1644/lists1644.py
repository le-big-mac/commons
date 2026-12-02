"""Role R1644: the arithmetic of the row (16,4,4) of twenty-four elements under the thirteen heavy lists.
For every list s, every pair of vectors (y, z) of the two classes of four (their numbers of elements in the five
classes modulo 5^i): which of A = B \\ Z, A' = B \\ Y is one full group with a heavy list of twenty; the number
F(s; y, z) of Lemma F; the number K(a) of Lemma K; the bound of Lemma S for S' outside N'(B); the bound for the
column III (36*2208 where Z20's (H) holds for the class of sixteen, else 36*2226); the sum with N24's number.
ASSERTS: |E| = 382096; every factor of F against a brute-force count over the signings of one class; K(a) against a
brute-force count for sampled a; every (list, y, z) at most 501954; the largest sum of each list.
usage: lists1644.py"""
from arith1644 import *
print('E = %d' % E)
print('B not heavy: %d + 13068 + %d + %d = %d (%d below %d)' % (E, 36 * 2226, NOTHEAVY, E + 13068 + 36 * 2226 + NOTHEAVY, TARGET - (E + 13068 + 36 * 2226 + NOTHEAVY), TARGET))
assert E + 13068 + 36 * 2226 + NOTHEAVY == 492740
worst_all = 0
worst26 = {}
print('list | largest F over the placements with A, A\' both heavy (where) | largest bound for S\' outside N\'(B): both heavy; one not heavy | largest K(a) + 882 used | largest sum (where; column III) | below 501954')
for s in lists:
    best = None; bestF = (-1, None); bb = -1; bn = -1; kmax = -1; nplace = 0
    for y in VEC:
        if any(yt > st for yt, st in zip(y, s)): continue
        for z in VEC:
            if any(yt + zt > st for yt, zt, st in zip(y, z, s)): continue
            nplace += 1
            c = tuple(st - yt - zt for st, yt, zt in zip(s, y, z))
            zc = 2208 if Hc(c) else 2226
            b, kind = sbound(s, y, z)
            tot = E + 36 * zc + b + N24[s]
            assert tot <= TARGET, (s, y, z, tot)
            t26 = E + 36 * 2226 + b + N24[s]
            assert t26 <= TARGET, (s, y, z, t26)
            if t26 > worst26.get(s, (0,))[0]: worst26[s] = (t26, y, z)
            if kind == 'both':
                f = F(s, y, z)
                if f > bestF[0]: bestF = (f, (y, z))
                bb = max(bb, b)
            else:
                bn = max(bn, b)
            if best is None or tot > best[0]: best = (tot, y, z, zc, b, kind)
    print('%s | %d (y = %s, z = %s) | %d; %d | N24 %d | %d = %d + 36*%d + %d + %d (y = %s, z = %s; %s) | %d   [%d placements]' % (
        str(s).replace(' ', ''), bestF[0], bestF[1][0], bestF[1][1], bb, bn, N24[s], best[0], E, best[3], best[4], N24[s], best[1], best[2], best[5], TARGET - best[0], nplace))
    worst_all = max(worst_all, best[0])
print('largest sum over the thirteen lists: %d (%d below %d)' % (worst_all, TARGET - worst_all, TARGET))
print('with 36*2226 for every placement (without Lemma III16 (b)), largest sum by list: ' + '; '.join('%s %d' % (str(s).replace(' ', ''), worst26[s][0]) for s in lists))
w = max(worst26.values()); print('with 36*2226 for every placement: largest sum %d (%d below %d), y = %s, z = %s' % (w[0], TARGET - w[0], TARGET, w[1], w[2]))
# the list (8,4,4,4,4) in detail: every pair (y, z) with A, A' both heavy
s = (8,4,4,4,4)
print('(8,4,4,4,4), A and A\' both heavy, by placement (y, z up to the order of the classes of four): F, the sum')
rows = {}
for y in VEC:
    for z in VEC:
        if any(yt + zt > st for yt, zt, st in zip(y, z, s)): continue
        if heavy20(s, y) and heavy20(s, z):
            c = tuple(st - yt - zt for st, yt, zt in zip(s, y, z)); zc = 2208 if Hc(c) else 2226
            key = (F(s, y, z), zc, sbound(s, y, z)[0])
            rows.setdefault(key, []).append((y, z))
for key in sorted(rows, reverse=True):
    f, zc, sb = key
    print('   F = %d, bound for S\' outside N\'(B) %d, column III 36*%d, sum %d: %d placements, e.g. y = %s, z = %s' % (f, sb, zc, E + 36 * zc + sb + N24[s], len(rows[key]), rows[key][0][0], rows[key][0][1]))
print('(8,4,4,4,4), not both heavy: at most 6*(K + 882) with K = %d: %d; sum %d' % (max(K(tuple(st - zt for st, zt in zip(s, z))) for z in VEC if all(zt <= st for zt, st in zip(z, s)) and not heavy20(s, z)), 6 * 882, E + 36 * 2226 + 6 * 882 + N24[s]))
print('all assertions passed')
