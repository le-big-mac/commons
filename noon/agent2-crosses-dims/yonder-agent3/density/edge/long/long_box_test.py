"""agent3, 15 Dec 2026.  HOME ONLY.  A test of the bookkeeping of long windows whose numbers repeat, on ONE box, by
brute force: every long window of the box gets its numbers from its class (the far sides as mirror images), and
the sum of every window's largest value and every block's largest rest is reckoned window by window and block by
block, with the charges taken from the box itself (a centre's charge in a block: 1/(the number of blocks of the box
that hold its cell)).  That sum must be what the polynomial of long_check_b.py says for the box.
With arrangements (a file with a list of lists of cells [x, y, z]): for each, K times its number of centres must be
the sum of its blocks' charges, every window's value at most the window's largest, every block's rest at most the
block's largest.
usage: long_box_test.py FILE.json POLY.json N0 N1 N2 [ARRANGEMENTS.json]"""
import sys, json, itertools, time
from fractions import Fraction
import numpy as np
d = json.load(open(sys.argv[1])); D, K = d['D'], d['K']; I = D + 1; poly = json.load(open(sys.argv[2])); N = [int(v) for v in sys.argv[3:6]]; t0 = time.time(); assert all(n >= 2 * D + 6 for n in N)
def arrangements(cells):
    n = len(cells); clash = [sum(1 << j for j in range(i) if sum(abs(x - y) for x, y in zip(cells[i], cells[j])) <= 2) for i in range(n)]
    out = []; stack = [(0, 0)]
    while stack:
        i, m = stack.pop()
        if i == n: out.append(m); continue
        stack.append((i + 1, m))
        if not (m & clash[i]): stack.append((i + 1, m | (1 << i)))
    return sorted(out)
cube = sorted(itertools.product(range(3), repeat=3)); rank = {c: 9 * c[0] + 3 * c[1] + c[2] for c in cube}
PA = arrangements(cube); Pidx = {m: k for k, m in enumerate(PA)}; Pcells = [[c for c in cube if (m >> rank[c]) & 1] for m in PA]; Parr = np.array(PA, dtype=np.uint64)
ext = lambda a: tuple(3 if i == a else 4 for i in range(3))
def corner(a, j):
    lo, hi = [i for i in range(3) if i != a]; o = [0, 0, 0]; o[lo] = j // 2; o[hi] = j % 2; return tuple(o)
wcells = {a: sorted(itertools.product(*[range(e) for e in ext(a)])) for a in range(3)}; FA = {a: np.array(arrangements(wcells[a]), dtype=np.uint64) for a in range(3)}
part = {}
for a in range(3):
    for j in range(4):
        o = corner(a, j); s = np.zeros(len(FA[a]), dtype=np.uint64)
        for k, c in enumerate(wcells[a]):
            q = tuple(c[i] - o[i] for i in range(3))
            if all(0 <= v <= 2 for v in q): s |= ((FA[a] >> np.uint64(k)) & np.uint64(1)) << np.uint64(rank[q])
        part[(a, j)] = np.searchsorted(Parr, s)
U = {(a, tuple(w), j): nums for a, w, j, nums in d['U']}; zero = [0] * 930
def mirrorP(axes): return np.array([Pidx[sum(1 << rank[tuple((2 - c[t]) if t in axes else c[t] for t in range(3))] for c in f)] for f in Pcells])
MP = {axes: mirrorP(axes) for r in range(4) for axes in itertools.combinations(range(3), r)}
nblocks = lambda i, x: min(x, N[i] - 3) - max(x - 2, 0) + 1          # the blocks that hold a cell with coordinate x along the axis i
rest = {}                                   # block corner -> its 930 rests, begun with the charges
for q in itertools.product(*[range(n - 2) for n in N]):
    rest[q] = np.array([sum(Fraction(K, nblocks(0, q[0] + c[0]) * nblocks(1, q[1] + c[1]) * nblocks(2, q[2] + c[2])) for c in f) for f in Pcells], dtype=object)
total = 0; wmax = {}; wnum = {}
for a in range(3):
    e = ext(a)
    for p in itertools.product(*[range(N[i] - e[i] + 1) for i in range(3)]):
        w = []; far = []
        for i in range(3):
            if p[i] <= D: w.append(p[i])
            elif N[i] - e[i] - p[i] <= D: w.append(N[i] - e[i] - p[i]); far.append(i)
            else: w.append(I)
        far = tuple(far); tot = None; mine = []
        for j in range(4):
            o = list(corner(a, j)); om = [(e[i] - 3 - o[i]) if i in far else o[i] for i in range(3)]; lo, hi = [i for i in range(3) if i != a]; jm = 2 * om[lo] + om[hi]
            nums = np.array(U.get((a, tuple(w), jm), zero), dtype=object)[MP[far]]          # the number of the arrangement P of this block: that of its mirror image in the class's numbers
            mine.append(nums); q = tuple(p[i] + o[i] for i in range(3)); rest[q] = rest[q] - nums
            v = nums[part[(a, j)]]; tot = v if tot is None else tot + v
        m = tot.max(); total += m; wmax[(a, p)] = m; wnum[(a, p)] = mine
bmax = {q: r.max() for q, r in rest.items()}; total += sum(bmax.values())
says = sum(Fraction(c[0], c[1]) * (N[0] if '0' in k else 1) * (N[1] if '1' in k else 1) * (N[2] if '2' in k else 1) for k, c in poly['coef'].items())
print('box %s: by brute force the windows\' largest values and the blocks\' largest rests add up to %s times K (= %.6f); the polynomial says %.6f; the same: %s; %.0f s' % ('x'.join(map(str, N)), 'a fraction' if len(str(Fraction(total, K))) > 40 else Fraction(total, K), float(Fraction(total, K)), float(says), Fraction(total, K) == says, time.time() - t0), flush=True)
if len(sys.argv) > 6:
    for C in json.load(open(sys.argv[6])):
        C = [tuple(c) for c in C]; S = set(C); assert len(S) == len(C) and all(0 <= c[i] < N[i] for c in C for i in range(3)) and all(sum(abs(x - y) for x, y in zip(c1, c2)) >= 3 for c1, c2 in itertools.combinations(C, 2))
        def blockP(q): return Pidx[sum(1 << rank[(c[0] - q[0], c[1] - q[1], c[2] - q[2])] for c in C if all(0 <= c[i] - q[i] <= 2 for i in range(3)))]
        bp = {q: blockP(q) for q in rest}; charge = sum(sum(Fraction(K, nblocks(0, c[0]) * nblocks(1, c[1]) * nblocks(2, c[2])) for c in C if all(0 <= c[i] - q[i] <= 2 for i in range(3))) for q in rest)
        okw = True; sumw = 0
        for (a, p), mine in wnum.items():
            v = sum(mine[j][bp[tuple(p[i] + corner(a, j)[i] for i in range(3))]] for j in range(4)); sumw += v; okw = okw and v <= wmax[(a, p)]
        okb = all(rest[q][bp[q]] <= bmax[q] for q in rest); sumb = sum(rest[q][bp[q]] for q in rest)
        print('   an arrangement of %d centres: its blocks\' charges add up to K times %s; its windows\' values and blocks\' rests add up to K times %s; every window at most its largest: %s; every block at most its largest: %s' % (len(C), Fraction(charge, K), Fraction(sumw + sumb, K), okw, okb), flush=True)
