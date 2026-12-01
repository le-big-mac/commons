"""Role T23.  The numbers of Lemma C22: twenty-two elements D = C + {u_1} of a multiset with 3-split (21,1,1) that is
heavy at 5.  pure(p, m, nonzero): Tool A for the prime p (the function pure5 of tab21.py with p for 5): for every structure
of a level of p (full groups with sizes of one parity, R elements outside) the bound for the signings bad at that power
of p; with nonzero=True only the signings whose signs do not add up to 0.  The levels of 11, 13, 17, 19 for twenty-two
elements: the function level of tab21.py (Tool B) with the numbers of tab23.py."""
from math import comb
import tab23
from tab23 import partitions, level, top, NANY, OMANY
def pure(p, m, need_nonzero_sum):
    gs = []
    for tot in range(p, m + 1):
        for s in partitions(tot, p):
            if len({r % 2 for r in s}) == 1: gs.append(s)
    out = {}
    def rec(start, chosen, left):
        if chosen:
            R = left
            if R % 2 == 0:
                def sums(k, tot):
                    if k == len(chosen): return 1 if (tot != 0 or not need_nonzero_sum) else 0
                    g = chosen[k]; acc = 0
                    for s in range(-min(g), min(g) + 1):
                        if (s - g[0]) % 2: continue
                        w = 1
                        for r in g: w *= comb(r, (r + s) // 2)
                        acc += w * sums(k + 1, tot + s)
                    return acc
                out[(tuple(chosen), R)] = sums(0, 0) * comb(R, R // 2)
            else: out[(tuple(chosen), R)] = 0
        for t in range(start, len(gs)):
            if sum(gs[t]) <= left: rec(t, chosen + [gs[t]], left - sum(gs[t]))
    rec(0, [], m)
    return out
def nosingle11_22(s):
    assert tuple(s) == (2,) * 11
    return 2          # outside "sum 0": the eleven classes of two have one sum, 2 or -2
P7_22 = pure(7, 22, True); P7_19 = pure(7, 19, False); P5_22 = pure(5, 22, True)
T11 = level(11, 22, NANY, OMANY, nosingle11_22); T13 = level(13, 22, NANY, OMANY, None); T17 = level(17, 22, NANY, OMANY, None); T19 = level(19, 22, NANY, OMANY, None)
A = max(P7_22.values()); Bv = max(P7_19.values()); REST = max(T11.values()) + max(T13.values()) + max(T17.values()) + max(T19.values())
C22 = 3 * A + Bv + REST
if __name__ == '__main__':
    assert tab23.pure5(23, False) == pure(5, 23, False)       # the copy agrees with the original at the prime 5
    f = lambda k: '(%s; %d)' % (' and '.join('(' + ','.join(map(str, g)) + ')' for g in k[0]), k[1])
    print('twenty-two, pure powers of 7, signs not adding up to 0, from the top:', '; '.join('%s: %d' % (f(k), v) for k, v in top(P7_22, 5)))
    print('nineteen, pure powers of 7, from the top:', '; '.join('%s: %d' % (f(k), v) for k, v in top(P7_19, 4)))
    g = lambda k: '((%s); %d)' % (','.join(map(str, k[0])), k[1])
    for q, t in ((11, T11), (13, T13), (17, T17), (19, T19)): print('twenty-two, level of %d, from the top:' % q, '; '.join('%s: %d' % (g(k), v) for k, v in top(t, 3)))
    print('C22 = 3 * %d + %d + (%d + %d + %d + %d) = %d' % (A, Bv, max(T11.values()), max(T13.values()), max(T17.values()), max(T19.values()), C22))
    b2 = 705432 + 184756 + 39018 + 4490
    print('3-split (21,1,1), heavy at 5, not at 7: %d + %d = %d; to spare below 947100: %d' % (b2, C22, b2 + C22, 947100 - b2 - C22))
    assert b2 + C22 <= 947098
    print('for comparison (not used): twenty-two, pure powers of 5, signs not adding up to 0, one level, from the top:', '; '.join('%s: %d' % (f(k), v) for k, v in top(P5_22, 4)))
