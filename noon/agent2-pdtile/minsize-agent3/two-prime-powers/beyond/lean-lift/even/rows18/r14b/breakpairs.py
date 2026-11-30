"""R14b: breaking the pairs of the best structures.  For a base multiset of nine pairs on Z_n, n = 3^a * 35 (seven pairs
for the class of fourteen, P = {p, p}, Q = {q, q}), the second elements p', q' run over ALL residues modulo 5 and 7
(35 * 35 = 1225 choices, the 3-parts kept; one choice is the base itself, the only one with (K)).  Exact counts of the
bad signings outside sum 0 (pairs7.count7).  Prints the base count, the largest count over the 1224 broken choices,
and the ten largest values with their numbers of choices.
usage: breakpairs.py n:b1,...,b18 [n:... ...]"""
import sys
import lib18, pairs7
for arg in sys.argv[1:]:
    n, L = arg.split(':'); n = int(n); L = sorted(int(x) for x in L.split(','))
    assert all(L[2 * i] == L[2 * i + 1] for i in range(9)), 'nine pairs'
    D = L[::2]; cl = {r: [x for x in D if x % 3 == r] for r in (0, 1, 2)}
    big = [r for r in cl if len(cl[r]) == 7][0]; small = [r for r in cl if len(cl[r]) == 1]
    assert len(small) == 2
    C7 = cl[big]; p = cl[small[0]][0]; q = cl[small[1]][0]
    q3 = n // 35; assert n % 35 == 0 and q3 % 3 == 0 and all(q3 % s for s in (5, 7))
    divs = lib18.divisors(n)
    u5 = (n // 5) * pow(n // 5, -1, 5); u7 = (n // 7) * pow(n // 7, -1, 7)
    def move(x, a, b): return (x + u5 * a + u7 * b) % n          # changes the residues modulo 5 and 7 by a and b, nothing else
    base = pairs7.count7(C7 + [p, p, q, q], n, divs); hist = {}; best = (0, None)
    for a in range(5):
        for b in range(7):
            for c in range(5):
                for d in range(7):
                    if (a, b, c, d) == (0, 0, 0, 0): continue
                    Lx = C7 + [p, move(p, a, b), q, move(q, c, d)]
                    v = pairs7.count7(Lx, n, divs); hist[v] = hist.get(v, 0) + 1
                    if v > best[0]: best = (v, pairs7.full(Lx))
    print('Z_%d base %s: base count outside sum 0: %d; broken choices counted: %d; largest: %d (with 48620: %d) at %s' % (n, L, base, sum(hist.values()), best[0], best[0] + 48620, best[1]))
    print('   the ten largest values with their numbers of choices: %s' % sorted(hist.items(), reverse=True)[:10], flush=True)
    assert best[0] <= 8984
