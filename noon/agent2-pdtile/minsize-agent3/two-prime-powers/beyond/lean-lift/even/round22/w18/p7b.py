"""W18, Proposition 7 (b): the three triples of vectors with k_a + k_b a list (4,2,2,2,2) for every pair, counted exactly on Z_15:
|S'| (the signings outside sum 0 that are bad at 15 with three class sums not all equal), and the same for every placement of the
triples (all permutations of the five classes: the count does not depend on them; asserted)."""
import itertools
import w18lib
CRT = {(r, t): next(e for e in range(15) if e % 3 == r and e % 5 == t) for r in range(3) for t in range(5)}
TR = [((2, 1, 1, 1, 1), (2, 1, 1, 1, 1), (2, 1, 1, 1, 1)), ((3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (1, 2, 1, 1, 1)), ((2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1))]
for ks in TR:
    vals = set()
    for p in itertools.permutations(range(5)):
        C = []
        for r, k in enumerate(ks):
            for t in range(5): C += [CRT[(r, p[t])]] * k[t]
        res = w18lib.analyse(C, 15)
        n3 = [w18lib.nprime([c for c in C if c % 3 != r], 15)[0] for r in range(3)]
        assert n3 == [8, 8, 8]
        vals.add((res["S'"], res['s']))
    assert len(vals) == 1
    print('vectors', ks, 'sizes modulo 5', tuple(sorted((sum(k[t] for k in ks) for t in range(5)), reverse=True)), ": n = (8,8,8); |S'| =", list(vals)[0][0], '; s_C =', list(vals)[0][1], '(120 placements, one value)')
