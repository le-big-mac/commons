# Reader, second look: the reckoning with a corner region of width Wd (section 2 of the second addendum,
# on sections 2 to 5 of the first), tried line by line on an arrangement in a box.  Written from the two
# texts before opening mine/edge_box_test5.py and mine/tiling_test.py.  Whole numbers throughout: the
# table's entries are S times the true ones, and every quantity that holds G or Phi is kept S-fold.
import json

w = {1: 7, 2: 7, 3: 6, 4: 1}


class Table:
    def __init__(self, path, wd=None):
        T = json.load(open(path))
        self.S = T["scale"]
        self.LAM = T["Lambda"]
        self.WD = T["Wd"] if "Wd" in T else wd
        assert self.WD is not None and self.WD >= 4
        self.W = self.WD - 2
        self.G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
        self.PHI = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["Phi"].items()}
        self.g2 = max(abs(v) for v in self.G.values())                    # S times g
        self.rng2 = max(self.PHI.values()) - min(self.PHI.values())       # S times (the largest Phi less the least)
        self.K2 = self.S * (8 * 504 + 4 * self.W * self.W * 189) + 8 * self.W * self.g2   # S times K_face
        self.minside = 2 * self.WD - 2


def key(cells):
    return tuple(sorted(cells))


# ---------------------------------------------------------------- from the corner region
def a_from_region(tab, c, face):
    """S * a(j) of the new (7), read off the corner region c = cells (x, t, z):
    face A: rows x, depths z (4 or less); face B: rows z, depths x (4 or less)"""
    W = tab.W
    if face == "A":
        cc = [(x, t, z) for (x, t, z) in c if z <= 4]
    else:
        cc = [(z, t, x) for (x, t, z) in c if x <= 4]
    W1 = sum(w[d] for (r, t, d) in cc if r == 1 and t == 1)
    W2 = sum(w[d] for (r, t, d) in cc if r == 2 and t == 1)
    n1 = sum(1 for (r, t, d) in cc if r == 1 and t == 1 and d <= 3)
    tot = -189 + 42 * W1 + 21 * W2 - 63 * n1
    for i in range(1, W + 1):
        tot += 7 * sum(w[d] for (r, t, d) in cc if i <= r <= i + 2) - 189
    cut = key([(r - W - 1, t, d) for (r, t, d) in cc if r >= W + 1])
    return tab.S * tot - tab.G[cut]


def u_from_region(c):
    cs = set(c)
    u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            nb = [(x, 1, z), (x - 1, 1, z), (x + 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z - 1), (x, 1, z + 1)]
            if not any(q in cs for q in nb):
                u += 1
    return u


def L_from_region(tab, c):
    """S * 63 * L(c)"""
    return a_from_region(tab, c, "A") + a_from_region(tab, c, "B") + tab.S * 63 * u_from_region(c)


def nine_left(tab, c):
    s = key([(x, t, z) for (x, t, z) in c if t <= 1])
    s2 = key([(x, t - 1, z) for (x, t, z) in c if t >= 1])
    return L_from_region(tab, c) + tab.PHI[s] - tab.PHI[s2], tab.PHI[s], tab.PHI[s2]


def in_region(tab, x, z):
    return (x <= tab.WD and z <= 4) or (x <= 4 and z <= tab.WD)


# ---------------------------------------------------------------- the box
def valid(dims, C):
    Cs = set(C)
    for c in Cs:
        for k in range(3):
            if not (1 <= c[k] <= dims[k]):
                return False
        x, y, z = c
        for dx in range(-2, 3):
            for dy in range(-2 + abs(dx), 3 - abs(dx)):
                r = 2 - abs(dx) - abs(dy)
                for dz in range(-r, r + 1):
                    if (dx, dy, dz) != (0, 0, 0) and (x + dx, y + dy, z + dz) in Cs:
                        return False
    return True


def covered_set(dims, C):
    cov = {}
    for c in C:
        for d in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            q = (c[0] + d[0], c[1] + d[1], c[2] + d[2])
            if all(1 <= q[k] <= dims[k] for k in range(3)):
                cov[q] = cov.get(q, 0) + 1
    return cov


def analyse(tab, dims, C):
    """every line of the reckoning for the arrangement C in the box dims; 'fail' lists the lines that fail"""
    S = tab.S
    W = tab.W
    fail = []
    res = {}
    C = sorted(set(C))
    assert all(d >= tab.minside for d in dims), "a side is less than 2 Wd - 2"
    if not valid(dims, C):
        raise ValueError("not an arrangement")
    cov = covered_set(dims, C)
    assert all(v == 1 for v in cov.values())
    m, n, h = dims
    vol = m * n * h
    U = vol - len(cov)
    sumphi = sum(sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3)) for c in C)
    res["centres"] = len(C)
    res["surplus7"] = 7 * len(C) - vol
    if 7 * len(C) - vol != sumphi - U:
        fail.append("(1)")

    # ------------------------------------------------ the six faces
    a_store = {}
    sumF_US = 0
    worst3 = None
    worst_single = {"windows": None, "cuts": None, "near": None, "on": None}
    for a in range(3):
        b, c_ax = [k for k in range(3) if k != a]
        M, N = dims[b], dims[c_ax]
        for side in (0, 1):
            def depth(cell):
                return cell[a] if side == 0 else dims[a] + 1 - cell[a]
            pts = [(cell[b], cell[c_ax], depth(cell)) for cell in C if depth(cell) <= 4]
            F = sum(1 for (p, q, d) in pts if d == 1)
            Wsum = sum(w[d] for (p, q, d) in pts)
            Nside = sum((p == 1) + (p == M) + (q == 1) + (q == N) for (p, q, d) in pts if d <= 3)
            US = 0
            for d in (1, 2, 3):
                ca = d if side == 0 else dims[a] + 1 - d
                for p in range(1, M + 1):
                    for q in range(1, N + 1):
                        cell = [0, 0, 0]
                        cell[a] = ca
                        cell[b] = p
                        cell[c_ax] = q
                        if tuple(cell) not in cov:
                            US += 1
            sumF_US += F - US
            if F - US != Wsum - 3 * M * N - Nside:
                fail.append("(2) face %d%d" % (a, side))
            colw = {}
            for (p, q, d) in pts:
                colw[(p, q)] = colw.get((p, q), 0) + w[d]
            val = {}
            for i in range(1, M - 1):
                for j in range(1, N - 1):
                    val[(i, j)] = sum(colw.get((i + di, j + dj), 0) for di in range(3) for dj in range(3))
            sumwin = sum(7 * v - 189 for v in val.values())
            delta9 = 0
            for (p, q, d) in pts:
                delta9 += (9 - min(p, 3, M + 1 - p) * min(q, 3, N + 1 - q)) * w[d]
            if 63 * (F - US) != sumwin - 378 * (M + N) + 756 + 7 * delta9 - 63 * Nside:
                fail.append("(3) face %d%d" % (a, side))
            # inner and frame windows
            inner_idx = [(i, j) for i in range(W + 1, M - W - 1) for j in range(W + 1, N - W - 1)]
            inner_set = set(inner_idx)
            inner = sum(7 * val[ij] - 189 for ij in inner_idx)
            frame = sumwin - inner
            # walls
            suma = 0
            sum_numbers = 0
            sum_winterms = 0
            sum_cut_all = 0
            sum_cut_inner = 0
            sum_near = 0
            sum_on = 0
            taken = {}
            for (wax, wside) in (("p", 0), ("p", 1), ("q", 0), ("q", 1)):
                if wax == "p":
                    length = N
                    rp = [((p if wside == 0 else M + 1 - p), q, d) for (p, q, d) in pts]
                    edge = (c_ax, tuple(sorted([(a, side), (b, wside)])))
                else:
                    length = M
                    rp = [((q if wside == 0 else N + 1 - q), p, d) for (p, q, d) in pts]
                    edge = (b, tuple(sorted([(a, side), (c_ax, wside)])))
                byrp = {}
                for (r, pl, d) in rp:
                    if r <= W + 2:
                        byrp.setdefault((r, pl), []).append(d)
                for j in range(1, length - 1):
                    k = j + 1
                    W1 = sum(w[d] for d in byrp.get((1, k), []))
                    W2 = sum(w[d] for d in byrp.get((2, k), []))
                    n1 = sum(1 for d in byrp.get((1, k), []) if d <= 3)
                    winterm = 0
                    for i in range(1, W + 1):
                        v = sum(w[d] for r in (i, i + 1, i + 2) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), []))
                        winterm += 7 * v - 189
                        # which window of the face is this?  (to count how often each frame window is taken)
                        if wax == "p":
                            ij = ((i if wside == 0 else M - 1 - i), j)
                        else:
                            ij = (j, (i if wside == 0 else N - 1 - i))
                        taken[ij] = taken.get(ij, 0) + 1
                        if 7 * v - 189 != 7 * val[ij] - 189:
                            fail.append("a window of a wall is not the window of the face, face %d%d" % (a, side))
                    cut = key([(r - W - 1, pl - j, d) for r in (W + 1, W + 2) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), [])])
                    gcut = tab.G[cut]
                    aj = S * (-189 + 42 * W1 + 21 * W2 - 63 * n1 + winterm) - gcut
                    a_store[(edge, j, (a, side))] = aj
                    suma += aj
                    sum_numbers += -189
                    sum_winterms += winterm
                    sum_cut_all += gcut
                    sum_near += 42 * W1 + 21 * W2
                    sum_on += 63 * n1
                    if W + 1 <= j <= length - W - 2:
                        sum_cut_inner += gcut
            # the new (6)
            if S * inner > -sum_cut_inner:
                fail.append("(6) face %d%d" % (a, side))
            # the five comparisons of Lemma 3, one by one
            if sum_numbers != -378 * (M + N) + 1512:
                fail.append("Lemma 3, the numbers, face %d%d" % (a, side))
            # the windows: every frame window taken once, the (2W)(2W) near two walls twice, no inner one
            ntwice = 0
            for ij in val:
                t = taken.get(ij, 0)
                if ij in inner_set:
                    if t != 0:
                        fail.append("Lemma 3, an inner window is taken by a wall, face %d%d" % (a, side))
                else:
                    near_two = (ij[0] <= W or ij[0] >= M - W - 1) and (ij[1] <= W or ij[1] >= N - W - 1)
                    if t != (2 if near_two else 1):
                        fail.append("Lemma 3, a frame window is taken %d times, face %d%d" % (t, a, side))
                    if near_two:
                        ntwice += 1
            if ntwice != 4 * W * W:
                fail.append("Lemma 3, %d windows near two walls, not (2W)(2W), face %d%d" % (ntwice, a, side))
            if frame > sum_winterms + 4 * W * W * 189:
                fail.append("Lemma 3, the windows, face %d%d" % (a, side))
            d_w = frame - sum_winterms
            if worst_single["windows"] is None or d_w > worst_single["windows"]:
                worst_single["windows"] = d_w
            # the cut parts
            d_c = sum_cut_all - sum_cut_inner            # (-inner) - (-all)
            if d_c > 8 * W * tab.g2:
                fail.append("Lemma 3, the cut parts, face %d%d" % (a, side))
            if worst_single["cuts"] is None or d_c > worst_single["cuts"]:
                worst_single["cuts"] = d_c
            # the centres near a wall
            d_n = 7 * delta9 - sum_near
            if d_n > 8 * 504:
                fail.append("Lemma 3, the centres near a wall, face %d%d" % (a, side))
            if worst_single["near"] is None or d_n > worst_single["near"]:
                worst_single["near"] = d_n
            # the centres on a wall
            d_o = -63 * Nside + sum_on
            if d_o > 0:
                fail.append("Lemma 3, the centres on a wall, face %d%d" % (a, side))
            if worst_single["on"] is None or d_o > worst_single["on"]:
                worst_single["on"] = d_o
            # Lemma 3
            gap3 = S * 63 * (F - US) - suma
            if gap3 > tab.K2:
                fail.append("Lemma 3 face %d%d" % (a, side))
            if worst3 is None or gap3 > worst3:
                worst3 = gap3
    res["lemma3_gap"] = worst3 / (63.0 * S)
    res["lemma3_gap_S63"] = worst3
    res["single"] = worst_single

    # ------------------------------------------------ the twelve edges
    sumL = 0
    sum_u_all = 0
    worst_edge = None
    worst9 = None
    for run in range(3):
        a, b = [k for k in range(3) if k != run]
        length = dims[run]
        for sa in (0, 1):
            for sb in (0, 1):
                edge = (run, tuple(sorted([(a, sa), (b, sb)])))

                def dA(cell):
                    return cell[a] if sa == 0 else dims[a] + 1 - cell[a]

                def dB(cell):
                    return cell[b] if sb == 0 else dims[b] + 1 - cell[b]
                bypl = {}
                for cell in C:
                    x, z = dB(cell), dA(cell)
                    if in_region(tab, x, z):
                        bypl.setdefault(cell[run], []).append((x, z))
                ubox = {}
                for pl in range(1, length + 1):
                    u = 0
                    for x in (1, 2, 3):
                        for z in (1, 2, 3):
                            cell = [0, 0, 0]
                            cell[run] = pl
                            cell[a] = z if sa == 0 else dims[a] + 1 - z
                            cell[b] = x if sb == 0 else dims[b] + 1 - x
                            if tuple(cell) not in cov:
                                u += 1
                    ubox[pl] = u
                    sum_u_all += u
                esum = 0
                first_phi = last_phi = None
                for j in range(1, length - 1):
                    reg = [(x, t, z) for t in (0, 1, 2) for (x, z) in bypl.get(j + t, [])]
                    aA = a_from_region(tab, reg, "A")
                    aB = a_from_region(tab, reg, "B")
                    if a_store[(edge, j, (a, sa))] != aA or a_store[(edge, j, (b, sb))] != aB:
                        fail.append("a(j) of a face is not what the corner region gives, edge %s j %d" % (edge, j))
                    ub = u_from_region(reg)
                    if ub != ubox[j + 1]:
                        fail.append("u of the box is not what the corner region gives, edge %s j %d" % (edge, j))
                    L = aA + aB + S * 63 * ub
                    left, ph, ph2 = nine_left(tab, reg)
                    assert left == L + ph - ph2
                    if left > tab.LAM:
                        fail.append("(9) edge %s j %d" % (edge, j))
                    if worst9 is None or left > worst9:
                        worst9 = left
                    if j == 1:
                        first_phi = ph
                    last_phi = ph2
                    esum += L
                if esum + first_phi - last_phi > tab.LAM * (length - 2):
                    fail.append("telescoped (9) edge %s" % (edge,))
                exc = esum - tab.LAM * (length - 2)
                if exc > tab.rng2:
                    fail.append("the sum along an edge, edge %s" % (edge,))
                if worst_edge is None or exc > worst_edge:
                    worst_edge = exc
                sumL += esum
    res["edge_excess"] = worst_edge / (63.0 * S)
    res["edge_excess_S63"] = worst_edge
    res["nine_worst_left"] = worst9
    if sumphi - U > sumF_US + sum_u_all:
        fail.append("Lemma 4, its middle line")
    gap4 = S * 63 * (sumphi - U) - sumL
    res["lemma4_gap_S63"] = gap4
    res["lemma4_gap"] = gap4 / (63.0 * S)
    res["sumL"] = sumL / (63.0 * S)
    if gap4 > 6 * tab.K2 + S * 24 * 9 * 63:
        fail.append("Lemma 4")
    # (10)
    s = m + n + h
    rhs10 = tab.LAM * (4 * s - 24) + 12 * tab.rng2 + 6 * tab.K2 + S * 24 * 9 * 63
    if S * 63 * (7 * len(C) - vol) > rhs10:
        fail.append("(10)")
    res["room10"] = (rhs10 - S * 63 * (7 * len(C) - vol)) / (63.0 * S)
    res["fail"] = fail
    return res


# ---------------------------------------------------------------- a beam with a period (no ends)
def beam_period(tab, M, N, P, C):
    """C: centres (x, y, z), 1 <= x <= M, 1 <= y <= N, 0 <= z < P, the beam repeating with period P along z.
    Returns (S*63*sum of L over the four edges and P positions, S*63*((sum of phi) - U), largest left side of (9),
    and for each of the four faces S*63*(F - U_S) - (sum of the a(j) of its two walls))."""
    S = tab.S
    W = tab.W
    Cs = set(C)
    for (x, y, z) in C:
        assert 1 <= x <= M and 1 <= y <= N and 0 <= z < P
        for dx in range(-2, 3):
            for dy in range(-2 + abs(dx), 3 - abs(dx)):
                r = 2 - abs(dx) - abs(dy)
                for dz in range(-r, r + 1):
                    if (dx, dy, dz) != (0, 0, 0):
                        assert (x + dx, y + dy, (z + dz) % P) not in Cs, "not an arrangement of the beam"
    cov = set()
    for (x, y, z) in C:
        for d in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            q = (x + d[0], y + d[1], (z + d[2]) % P)
            if 1 <= q[0] <= M and 1 <= q[1] <= N:
                assert q not in cov
                cov.add(q)
    U = M * N * P - len(cov)
    sumphi = sum((x == 1) + (x == M) + (y == 1) + (y == N) for (x, y, z) in C)
    total = 0
    worst = None
    astore = {}
    for sa in (0, 1):          # face A: x = 1 or x = M
        for sb in (0, 1):      # face B: y = 1 or y = N
            for j in range(P):
                reg = []
                for (x, y, z) in C:
                    dA = x if sa == 0 else M + 1 - x
                    dB = y if sb == 0 else N + 1 - y
                    t = (z - j) % P
                    if t <= 2 and in_region(tab, dB, dA):
                        reg.append((dB, t, dA))
                ubox = 0
                for xx in (1, 2, 3):
                    for zz in (1, 2, 3):
                        cell = ((zz if sa == 0 else M + 1 - zz), (xx if sb == 0 else N + 1 - xx), (j + 1) % P)
                        if cell not in cov:
                            ubox += 1
                assert ubox == u_from_region(reg)
                left, ph, ph2 = nine_left(tab, reg)
                if worst is None or left > worst:
                    worst = left
                total += L_from_region(tab, reg)
                astore[("x", sa, sb, j)] = a_from_region(tab, reg, "A")
                astore[("y", sb, sa, j)] = a_from_region(tab, reg, "B")
    # the four faces: F - U_S against the a(j) of the two walls
    facegaps = []
    for (ax, side) in (("x", 0), ("x", 1), ("y", 0), ("y", 1)):
        F = US = 0
        for (x, y, z) in C:
            d = (x if side == 0 else M + 1 - x) if ax == "x" else (y if side == 0 else N + 1 - y)
            if d == 1:
                F += 1
        for d in (1, 2, 3):
            for o in range(1, (N if ax == "x" else M) + 1):
                for z in range(P):
                    cell = ((d if side == 0 else M + 1 - d), o, z) if ax == "x" else (o, (d if side == 0 else N + 1 - d), z)
                    if cell not in cov:
                        US += 1
        suma = sum(astore[(ax, side, other, j)] for other in (0, 1) for j in range(P))
        facegaps.append(S * 63 * (F - US) - suma)
    return total, S * 63 * (sumphi - U), worst, facegaps
