# Reader, second look: Theorem 5 (boxes).  The identity (1) and the displayed inequalities of the proof, tried on
# arrangements of my own making in boxes with every side 6 or more.  Whole numbers and fractions only.
# usage: rd_box5.py           (runs the list below; prints one block a box)
import json, os, random, sys, itertools, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_tables import key

D4 = json.load(open('../second/more/D-h4-3x4.json'))
assert (D4['h'], D4['a'], D4['b'], D4['w']) == (4, 3, 4, [7, 7, 6, 1])
G4, F4 = D4['G'], D4['F']
g = max(abs(t) for t in G4.values()); f = max(abs(t) for t in F4.values())
A_, B_, WM = D4['a'], D4['b'], max(D4['w'])
CN = Fraction(2 * g, 7 * A_ * B_) + 4 * WM * (A_ - 1)       # the number that goes with the side along which b lies
CM = Fraction(2 * f, 7 * A_ * B_) + 4 * WM * (B_ - 1)       # the number that goes with the side along which a lies
K1 = max(CN, CM)
KK = (4 * K1 + 72) / 7
W4 = [7, 7, 6, 1]
OFFS2 = [(dx, dy, dz) for dx in range(-2, 3) for dy in range(-2, 3) for dz in range(-2, 3) if 0 < abs(dx) + abs(dy) + abs(dz) <= 2]
NB = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

def augment(C, m, n, h, order):
    """greedy: add every cell of the order that is three or more steps from all chosen"""
    S = set(C)
    for c in order:
        if c in S: continue
        if all((c[0] + d[0], c[1] + d[1], c[2] + d[2]) not in S for d in OFFS2):
            S.add(c)
    return S

def all_cells(m, n, h):
    return [(x, y, z) for x in range(1, m + 1) for y in range(1, n + 1) for z in range(1, h + 1)]

def make(kind, m, n, h, seed):
    rnd = random.Random(seed)
    cells = all_cells(m, n, h)
    if kind == 'tiling+':      # one of the seven sets of the tiling (the largest), then every cell that still fits
        best = max(([c for c in cells if (c[0] + 2 * c[1] + 3 * c[2] + t) % 7 == 0] for t in range(7)), key=len)
        order = cells[:]; rnd.shuffle(order)
        # cells on faces first: they cost fewer cells of the box
        order.sort(key=lambda c: -((c[0] in (1, m)) + (c[1] in (1, n)) + (c[2] in (1, h))))
        return augment(best, m, n, h, order)
    if kind == 'random':
        order = cells[:]; rnd.shuffle(order)
        return augment([], m, n, h, order)
    if kind == 'faces-first':  # crowd the six faces with the plane's packing (a fifth of each face), then the edges' rest, then inside
        S = set()
        def tryadd(c):
            if c not in S and all((c[0] + d[0], c[1] + d[1], c[2] + d[2]) not in S for d in OFFS2): S.add(c)
        r = rnd.randrange(5)
        for c in cells:
            if c[2] in (1, h) and (c[0] + 2 * c[1] + r) % 5 == 0: tryadd(c)
        for c in cells:
            if c[0] in (1, m) and (c[1] + 2 * c[2] + r) % 5 == 0: tryadd(c)
        for c in cells:
            if c[1] in (1, n) and (c[0] + 2 * c[2] + r) % 5 == 0: tryadd(c)
        order = cells[:]; rnd.shuffle(order)
        order.sort(key=lambda c: -((c[0] in (1, m)) + (c[1] in (1, n)) + (c[2] in (1, h))))
        return augment(S, m, n, h, order)
    if kind == 'edges-first':  # corners, then edges, then faces, then inside, each in a line
        order = sorted(cells, key=lambda c: (-((c[0] in (1, m)) + (c[1] in (1, n)) + (c[2] in (1, h))), c))
        return augment([], m, n, h, order)
    if kind == 'two-layer skin':   # on the faces z = 1 and z = h the two-layer packing (layers 1, 2 and h-1, h), then the rest
        S = set()
        def tryadd(c):
            if c not in S and all((c[0] + d[0], c[1] + d[1], c[2] + d[2]) not in S for d in OFFS2): S.add(c)
        for c in cells:
            if c[2] in (1, 2) and (c[0] + 2 * c[1] + 3 * c[2]) % 6 == 0: tryadd(c)
            if c[2] in (h - 1, h) and (c[0] + 2 * c[1] + 3 * (h + 1 - c[2])) % 6 == 0: tryadd(c)
        order = cells[:]; rnd.shuffle(order)
        order.sort(key=lambda c: -((c[0] in (1, m)) + (c[1] in (1, n)) + (c[2] in (1, h))))
        return augment(S, m, n, h, order)
    raise SystemExit(kind)

FACES = ['z=1', 'z=h', 'x=1', 'x=m', 'y=1', 'y=n']
def face_coords(face, c, m, n, h):
    """(u, v, depth) of a cell seen from a face; depth 1 = on the face; and the face's two sides"""
    x, y, z = c
    if face == 'z=1': return (x, y, z), (m, n)
    if face == 'z=h': return (x, y, h + 1 - z), (m, n)
    if face == 'x=1': return (y, z, x), (n, h)
    if face == 'x=m': return (y, z, m + 1 - x), (n, h)
    if face == 'y=1': return (x, z, y), (m, h)
    if face == 'y=n': return (x, z, n + 1 - y), (m, h)

def telescoped(P4, s, t):
    """the sum of (*) of table D4 over all windows 3 x 4 over a block s x t (a along the first side), with its border terms:
       returns (7 * sum of values, NUM * windows + border), the first must not be larger"""
    a, b = A_, B_
    num = a * b * sum(W4)
    S = set(P4)
    def win(i, j):
        return [(x, y, z) for x in range(a) for y in range(b) for z in range(1, 5) if (x + i, y + j, z) in S]
    tot = 0
    for i in range(s - a + 1):
        for j in range(t - b + 1):
            tot += 7 * sum(W4[z - 1] for (_, _, z) in win(i, j))
    border = 0
    for j in range(t - b + 1):
        c1 = win(s - a, j); c0 = win(0, j)
        border += G4[key([(x - 1, y, z) for (x, y, z) in c1 if x != 0], a - 1, b)] - G4[key([(x, y, z) for (x, y, z) in c0 if x != a - 1], a - 1, b)]
    for i in range(s - a + 1):
        c1 = win(i, t - b); c0 = win(i, 0)
        border += F4[key([(x, y - 1, z) for (x, y, z) in c1 if y != 0], a, b - 1)] - F4[key([(x, y, z) for (x, y, z) in c0 if y != b - 1], a, b - 1)]
    return tot, num * (s - a + 1) * (t - b + 1) + border

def study(name, C, m, n, h, do_tables=True):
    assert min(m, n, h) >= 6
    C = set(C)
    assert all(1 <= x <= m and 1 <= y <= n and 1 <= z <= h for (x, y, z) in C)
    # three or more steps apart
    close = sum(1 for c in C for d in OFFS2 if (c[0] + d[0], c[1] + d[1], c[2] + d[2]) in C)
    assert close == 0, 'not an arrangement'
    inbox = lambda c: 1 <= c[0] <= m and 1 <= c[1] <= n and 1 <= c[2] <= h
    cov = {}
    phi_sum = 0
    for c in C:
        cross = [c] + [(c[0] + d[0], c[1] + d[1], c[2] + d[2]) for d in NB]
        inside = [e for e in cross if inbox(e)]
        phi = (c[0] in (1, m)) + (c[1] in (1, n)) + (c[2] in (1, h))
        assert len(inside) == 7 - phi
        phi_sum += phi
        for e in inside:
            assert e not in cov; cov[e] = c
    U = m * n * h - len(cov)
    ok1 = (7 * len(C) == m * n * h - U + phi_sum)
    unc = [c for c in all_cells(m, n, h) if c not in cov]
    res = {'faces': []}
    sumUF = 0; sum_nF = 0; okA = okB = okC = okT = True; worst_def = None
    for face in FACES:
        nF = 0; SF = 0; P4 = []
        for c in C:
            (u, v, d), (s, t) = face_coords(face, c, m, n, h)
            if d == 1: nF += 1
            if d <= 4:
                SF += W4[d - 1]; P4.append((u - 1, v - 1, d))
        (s, t) = face_coords(face, (1, 1, 1), m, n, h)[1]
        UF = sum(1 for c in unc if face_coords(face, c, m, n, h)[0][2] <= 3)
        covF = 3 * s * t - UF
        okA &= (covF + nF <= SF)                                   # (covered cells within three) + (centres on the face) <= sum of w
        okB &= (SF <= 3 * s * t + K1 * (s + t)) and (SF <= 3 * s * t + CN * t + CM * s) and (SF <= 3 * s * t + CN * s + CM * t)   # Proposition 4, either way round
        okC &= (UF >= nF - K1 * (s + t))                           # the face's line of the proof
        if do_tables:
            for (pp, ss, tt) in ((P4, s, t), ([(v, u, d) for (u, v, d) in P4], t, s)):
                lhs, rhs = telescoped(pp, ss, tt)
                okT &= (lhs <= rhs)
        sumUF += UF; sum_nF += nF
        dfc = Fraction(nF - UF, s + t)
        if worst_def is None or dfc > worst_def[0]: worst_def = (dfc, face, nF, UF, SF - 3 * s * t)
    assert sum_nF == phi_sum
    L = m + n + h
    ok6 = (sumUF >= phi_sum - 4 * K1 * L)
    def nfaces(c):
        return (c[0] <= 3) + (c[0] >= m - 2) + (c[1] <= 3) + (c[1] >= n - 2) + (c[2] <= 3) + (c[2] >= h - 2)
    cells = all_cells(m, n, h)
    multi_all = sum(1 for c in cells if nfaces(c) >= 2)
    opp = sum(1 for c in cells if (c[0] <= 3 and c[0] >= m - 2) or (c[1] <= 3 and c[1] >= n - 2) or (c[2] <= 3 and c[2] >= h - 2))
    over = sum(max(0, nfaces(c) - 1) for c in unc)
    Unear = sum(1 for c in unc if nfaces(c) >= 1)
    okO = (sumUF == Unear + over) and (multi_all <= 36 * L) and (over <= 72 * L) and (U >= sumUF - 72 * L) and opp == 0 and max(nfaces(c) for c in cells) <= 3
    okE = (7 * len(C) <= m * n * h + (4 * K1 + 72) * L)
    sur = Fraction(7 * len(C) - m * n * h, 7)
    print('%-16s box %2d x %2d x %2d: centres %6d = cells/7 %+8.2f (that is %.3f times m+n+h; K allows %.1f times) | U %6d, sum of phi %5d, (1): %s'
          % (name, m, n, h, len(C), float(sur), float(sur / L), float(KK), U, phi_sum, 'holds' if ok1 else 'FAILS'))
    print('      one face: cov + centres <= sum of w: %s; Proposition 4: %s; U_F >= centres - K_1(s+t): %s; (*) of D4 summed over the face with its border: %s; largest (centres on F - U_F)/(s+t) = %.3f at %s (centres %d, U_F %d, sum of w - 3st = %d; K_1 = %.2f)'
          % ('holds' if okA else 'FAILS', 'holds' if okB else 'FAILS', 'holds' if okC else 'FAILS', ('holds' if okT else 'FAILS') if do_tables else 'not run', float(worst_def[0]), worst_def[1], worst_def[2], worst_def[3], worst_def[4], float(K1)))
    print('      six faces: sum U_F %d >= sum phi - 4 K_1 (m+n+h): %s; cells within three of two faces: %d <= 36(m+n+h) = %d; counted too often %d <= 72(m+n+h) = %d; U >= sum U_F - 72(m+n+h): %s; the end 7|C| <= mnh + (4K_1+72)(m+n+h): %s'
          % (sumUF, 'holds' if ok6 else 'FAILS', multi_all, 36 * L, over, 72 * L, 'holds' if okO else 'FAILS', 'holds' if okE else 'FAILS'), flush=True)
    return ok1 and okA and okB and okC and okT and ok6 and okO and okE

if __name__ == '__main__':
    print('table D4: g = %d, f = %d, w_max = %d; the two numbers of Proposition 4: %s = %.4f and %s = %.4f; K_1 = %.4f; (4 K_1 + 72)/7 = %s = %.4f'
          % (g, f, WM, CN, float(CN), CM, float(CM), float(K1), KK, float(KK)))
    allok = True; cnt = 0
    t0 = time.time()
    # the author's cubes of 12 December (sides 6, 7, 8)
    for fn in ('count3-3-6.json', 'count3-7-8.json'):
        J = json.load(open('../second/mine/' + fn))
        for side, r in sorted(J.items()):
            s = int(side)
            if s >= 6:
                allok &= study('cube of 12 Dec', [(x + 1, y + 1, z + 1) for (x, y, z) in r['centres']], s, s, s); cnt += 1
    boxes = [(6, 6, 6), (6, 7, 8), (7, 7, 7), (6, 6, 30), (6, 30, 30), (9, 10, 11), (12, 12, 12), (14, 15, 16), (20, 20, 20), (6, 40, 40), (25, 30, 35), (40, 40, 40)]
    for (m, n, h) in boxes:
        for kind in ('tiling+', 'faces-first', 'edges-first', 'two-layer skin', 'random'):
            C = make(kind, m, n, h, seed=m * 10007 + n * 101 + h)
            allok &= study(kind, C, m, n, h, do_tables=(m * n * h <= 30000)); cnt += 1
    print('arrangements tried:', cnt, '; every line holds in every one:', allok, '; sec %.0f' % (time.time() - t0))
