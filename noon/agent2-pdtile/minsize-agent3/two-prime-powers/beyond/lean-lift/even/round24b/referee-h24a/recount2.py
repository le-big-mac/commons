# Second look, referee h24a: recounts of the multisets behind the clauses added after the reports, with my own counter,
# every expected value ASSERTED.  usage: recount2.py PART
import sys, time, random
import numpy as np
import refcount as rc
import refcount2
_orig_bad_at = rc.bad_at
rc.bad_at = refcount2.bad_at2
from reflib2 import analyse, Refuted, level_groups, structure
from refstruct import tool1
part = sys.argv[1]

def show(name, B, n, want=None, case=None, **kw):
    t = time.time()
    info = analyse(B, n)
    print('%s | Z_%d | case %s | level %s: %s | |A| = %d | |N\'| = %d | %s | %.0f s | B = %s' % (
        name, n, info['case'], info.get('i'), info.get('st'), info['A'], info['N'],
        {k: info[k] for k in ('Tpp', 'Xj', 'Thigh', 'lowlive', 'beyond', 'P') if k in info}, time.time() - t, sorted(B)), flush=True)
    if want is not None:
        assert info['N'] == want, (name, info['N'], want)
    if case is not None:
        assert info['case'] == case, (name, info['case'])
    for k, v in kw.items():
        assert info.get(k) == v, (name, k, info.get(k), v)
    return info

if part == 'a':
    # the two counters agree (the first-look counter against the second-look one) on one multiset, every divisor
    B3688 = [73, 103, 253, 310, 380, 393, 648, 668, 713, 730, 740, 810, 1165, 1208, 1218, 1295, 1300, 1325, 1343, 1413, 1513, 1683, 1695, 1763]
    for d in rc.divisors(1925):
        if d > 1:
            x, tx = _orig_bad_at(B3688, d, want_total=True); y, ty = refcount2.bad_at2(B3688, d, want_total=True)
            assert tx == ty and np.array_equal(x, y), d
    print('the two versions of my counter agree at every divisor of 1925 on the multiset of 3688')
    # Statement 4: 3688 is attained (referee h24b's multiset)
    show('h24b: 3688 of Statement 4', B3688, 1925, 3688, case='V', A=2056)
    # Statement 6 (e), prime to 77: 15384 on Z_25
    B25 = [0] * 6 + [5] * 4 + [10] * 4 + [15] * 4 + [20] * 4 + [1, 1]
    show('15384 on Z_25, ((6,4,4,4,4); 2)', B25, 25, 15384, case='E24', A=0)
    # Statement 7, the equivalence: the least number of pure signings of a heavy multiset; 22880 is a value (Z_5)
    lists = [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2)]
    n24 = [28872, 28728, 26880, 27000, 26880, 25344, 25200, 24024, 22880, 25200, 25088, 23760, 23520]
    mine = [tool1([L], ()) for L in lists]
    print('pure signings outside sum 0 of the thirteen heavy lists (Tool 1, my program):', mine)
    assert mine == n24 and min(mine) == 22880
    for L in lists:      # each heavy list alone on Z_5: the exact count is Tool 1's number, at least 22880
        B = [c for c, s in enumerate(L) for _ in range(s)]
        info = show('heavy %s on Z_5' % (L,), B, 5, tool1([L], ()), case='heavy')
        assert info['N'] >= 22880
    # the case without a pure signing: referee h24b's multisets
    show('h24b: case (a)', [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30], 35, 12870, case='no5')
    show('h24b: case (a)', [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 22, 35, 70, 95, 99, 170, 175, 176, 210, 245, 250, 253, 325], 385, 13794, case='no5')
    # referee h24b's multiset with signings at the lower live level (Statement 4c)
    BX = [0] * 7 + [27, 46, 54, 66, 86, 95, 103, 104, 106, 115, 126, 135, 152, 152, 152, 153, 155]
    show('h24b: case C with a live level below', BX, 175, 1890, case='C', Xj=210, lowlive=1)
    # the author's multiset for Statement 3 (e'): 1024 at the higher level
    B125 = [5 * d for d in range(5) for _ in range(2)] + [1 + 25 * d for d, size in enumerate([4, 4, 2, 2, 2]) for _ in range(size)]
    show("author: (2^5) with a class of fourteen, Statement 3 (e')", B125, 125, None, case='E+', Thigh=1024)
    print('part a: every expected value asserted')
if part == 'b':
    # Statement 4c: 3736 without a live level below i.  The author's multiset (its program after1.py, same seed) and two of mine.
    def build(groups, seed):
        rng = random.Random(seed)
        r5 = []
        for sizes, pre in groups:
            for dg, size in enumerate(sizes):
                r5 += [pre + 25 * dg] * size
        r7 = [c for c, size in enumerate([4, 4, 4, 4, 4, 2, 2]) for _ in range(size)]; rng.shuffle(r7)
        r11 = [c for c, size in enumerate([4] + [2] * 10) for _ in range(size)]; rng.shuffle(r11)
        return [next(t for t in range(x, 9625, 125) if t % 7 == y and t % 11 == z) for x, y, z in zip(r5, r7, r11)]
    g_author = [((7, 1, 1, 1, 1), 0), ((1, 1, 1, 1, 1), 5), ((4,), 10), ((2,), 1), ((2,), 6)]
    show('author: case C without a live level below i', build(g_author, 5), 9625, 3736, case='C', lowlive=0, A=2056)
    g_mine1 = [((1, 1, 1, 1, 1), 0), ((1, 1, 1, 1, 1), 5), ((8,), 10), ((4,), 1), ((2,), 6)]
    show('mine: (1^5)+(1^5) with (8,4,2), no live level below', build(g_mine1, 71), 9625, 3736, case='C', lowlive=0, A=2056)
    g_mine2 = [((7, 3, 1, 1, 1), 0), ((1, 1, 1, 1, 1), 5), ((2,), 10), ((2,), 1), ((2,), 6)]
    show('mine: (7,3,1^3)+(1^5) with (2,2,2), no live level below', build(g_mine2, 72), 9625, 3736, case='C', lowlive=0, A=2056)
    # case C5 without a live level below: 4072
    g_c5 = [((9, 1, 1, 1, 1), 0), ((1, 1, 1, 1, 1), 5), ((2,), 10), ((2,), 1), ((2,), 6)]
    show('mine: case C5 (9,1^4)+(1^5) with (2,2,2), no live level below', build(g_c5, 73), 9625, 4072, case='C5', A=2056)
    print('part b: every expected value asserted')
if part == 'c':
    show('h24b: case (a)', [0, 0, 0, 0, 0, 0, 0, 0, 420, 710, 1710, 1716, 1925, 1995, 2135, 2485, 2715, 2717, 3080, 3710, 3715, 3718, 4715, 4719], 5005, 14046, case='no5')
    print('part c: every expected value asserted')
if part == 'd':
    # moduli prime to 77: not heavy => at most 15384 and A(B) empty (N24's Proposition B24); structures of case E24 with
    # residues modulo 13, 17 or 19 by modes, and random multisets
    rng = random.Random(int(sys.argv[2]))
    budget = float(sys.argv[3])
    t0 = time.time(); cnt = 0; best = {}; cases = {}
    tops = [((6, 4, 4, 4, 4), (2,)), ((6, 6, 4, 4, 2), (2,)), ((8, 4, 4, 4, 2), (2,)), ((10, 4, 4, 2, 2), (2,)), ((6, 4, 4, 4, 2), (4,)), ((6, 4, 4, 4, 2), (2, 2)),
            ((4, 4, 4, 4, 4), (4,)), ((4, 4, 4, 4, 4), (2, 2)), ((12, 4, 2, 2, 2), (2,)), ((14, 2, 2, 2, 2), (2,)), ((4, 4, 4, 2, 2), (8,)),
            ((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1))]
    while time.time() - t0 < budget:
        q = rng.choice([13, 17, 19])
        n = 25 * q
        kind = rng.random()
        if kind < 0.75:
            H, rest = rng.choice(tops)
            r5 = []
            for dg, s in enumerate(H):
                r5 += [5 * dg] * s
            if sum(rest) + sum(H) == 24 and len(rest) == 5:      # a second full group
                for dg, s in enumerate(rest):
                    r5 += [1 + 5 * dg] * s
            else:
                for dg, s in enumerate(rest):
                    r5 += [1 + 5 * dg] * s
        else:
            cl = rng.sample(range(25), rng.randint(2, 9)); r5 = [rng.choice(cl) for _ in range(24)]
        mode = rng.randrange(4)
        if mode == 0: rq = [0] * 24
        elif mode == 1: rq = [rng.randrange(3) for _ in range(24)]
        elif mode == 2:
            rq = list(range(q)) + [0] * (24 - q); rng.shuffle(rq)          # one full group with a big class at q
        else: rq = [rng.randrange(q) for _ in range(24)]
        B = [next(t for t in range(x, n, 25) if t % q == y) for x, y in zip(r5, rq)]
        info = analyse(B, n)
        cnt += 1
        cases[info['case']] = cases.get(info['case'], 0) + 1
        assert info['A'] == 0, ('A(B) not empty on a modulus prime to 77', n, B)
        if info['case'] != 'heavy':
            assert info['N'] <= 15384, ('above 15384 on a modulus prime to 77', n, B)
            best[info['case']] = max(best.get(info['case'], 0), info['N'])
    print('part d: %d multisets on Z_325, Z_425, Z_475; A(B) empty on each; not heavy: at most 15384 on each; by case %s; largest by case %s' % (cnt, cases, best))
