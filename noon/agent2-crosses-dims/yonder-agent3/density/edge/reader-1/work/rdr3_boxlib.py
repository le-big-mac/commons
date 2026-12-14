# Reader, third look: the reckoning with corner regions of two widths and the deal of section 2 of the third
# addendum, tried line by line on an arrangement in a box.  Written from the three texts before opening
# mine/edge_box_test_e.py and mine/tiling_test_e.py.  Whole numbers throughout (the table's entries are S
# times the true ones; every quantity that holds G or Phi is kept S-fold).
#
# The deal: a face across axis a has WA windows at its walls that run along axis (a + 1) mod 3 and WB at its
# walls that run along axis (a + 2) mod 3   (across x: WA along y, WB along z; across y: WA along z, WB along x;
# across z: WA along x, WB along y).  At an edge that runs along axis c, face A (WA windows, rows up to WA + 2
# from the edge) is the face across (c + 2) mod 3 and face B (WB windows) the face across (c + 1) mod 3.
import json

w = {1: 7, 2: 7, 3: 6, 4: 1}


class Table:
    def __init__(self, path, wda=None, wdb=None):
        T = json.load(open(path))
        self.S = T["scale"]
        self.LAM = T["Lambda"]
        if "WdA" in T:
            self.WDA, self.WDB = T["WdA"], T["WdB"]
        elif "Wd" in T:
            self.WDA = self.WDB = T["Wd"]
        else:
            self.WDA, self.WDB = wda, wdb
        self.WA, self.WB = self.WDA - 2, self.WDB - 2
        self.G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
        # Phi by the set of cells of the state, as one whole number (bit of a cell (x, t, z): see bitof)
        self.PHI = {}
        for k, v in T["Phi"].items():
            m = 0
            for (x, t, z) in json.loads(k):
                m |= 1 << self.bitof(x, t, z)
            assert m not in self.PHI
            self.PHI[m] = v
        self.g2 = max(abs(v) for v in self.G.values())
        self.rng2 = max(self.PHI.values()) - min(self.PHI.values())
        self.K2 = self.S * (8 * 504 + 4 * self.WA * self.WB * 189) + 4 * (self.WA + self.WB) * self.g2      # S times K_face
        self.minside = 2 * max(self.WA, self.WB) + 2

    @staticmethod
    def bitof(x, t, z):
        return (t * 8 + (x - 1)) * 8 + (z - 1)

    def nwin(self, a, run):
        """the number of windows of a face across axis a at its walls that run along axis run"""
        return self.WA if run == (a + 1) % 3 else self.WB


def key(cells):
    return tuple(sorted(cells))


def in_region(tab, x, z):
    return (x <= tab.WDA and z <= 4) or (x <= 4 and z <= tab.WDB)


def a_from_region(tab, c, face):
    """S * a(j) of (7) read off the corner region c = cells (x, t, z):
    face A: rows x (up to WdA), depths z, WA windows; face B: rows z (up to WdB), depths x, WB windows"""
    if face == "A":
        W = tab.WA
        cc = [(x, t, z) for (x, t, z) in c if z <= 4]
    else:
        W = tab.WB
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
    return a_from_region(tab, c, "A") + a_from_region(tab, c, "B") + tab.S * 63 * u_from_region(c)


def nine_left(tab, c):
    s = 0
    s2 = 0
    for (x, t, z) in c:
        if t <= 1:
            s |= 1 << tab.bitof(x, t, z)
        if t >= 1:
            s2 |= 1 << tab.bitof(x, t - 1, z)
    return L_from_region(tab, c) + tab.PHI[s] - tab.PHI[s2], tab.PHI[s], tab.PHI[s2]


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
    S = tab.S
    fail = []
    res = {}
    C = sorted(set(C))
    assert all(d >= tab.minside for d in dims), "a side is too short for the deal"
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

    a_store = {}
    sumF_US = 0
    worst3 = None
    worst_single = {"windows": None, "cuts": None, "near": None, "on": None}
    for a in range(3):
        b, c_ax = [k for k in range(3) if k != a]
        M, N = dims[b], dims[c_ax]
        Wp = tab.nwin(a, c_ax)          # the walls p = 1, p = M are faces across b and run along c_ax
        Wq = tab.nwin(a, b)             # the walls q = 1, q = N are faces across c_ax and run along b
        if not (M >= 2 * Wp + 2 and N >= 2 * Wq + 2):
            fail.append("sides of face across %d too short" % a)
        if sorted([Wp, Wq]) != sorted([tab.WA, tab.WB]):
            fail.append("the deal gives face across %d the numbers %d, %d" % (a, Wp, Wq))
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
            inner_idx = [(i, j) for i in range(Wp + 1, M - Wp - 1) for j in range(Wq + 1, N - Wq - 1)]
            inner_set = set(inner_idx)
            inner = sum(7 * val[ij] - 189 for ij in inner_idx)
            frame = sumwin - inner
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
                    W = Wp
                    Wother = Wq
                    length = N
                    rp = [((p if wside == 0 else M + 1 - p), q, d) for (p, q, d) in pts]
                    edge = (c_ax, tuple(sorted([(a, side), (b, wside)])))
                else:
                    W = Wq
                    Wother = Wp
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
                        if wax == "p":
                            ij = ((i if wside == 0 else M - 1 - i), j)
                        else:
                            ij = (j, (i if wside == 0 else N - 1 - i))
                        taken[ij] = taken.get(ij, 0) + 1
                        if v != val[ij]:
                            fail.append("a window of a wall is not the window of the face, face %d%d" % (a, side))
                    cut = key([(r - W - 1, pl - j, d) for r in (W + 1, W + 2) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), [])])
                    gcut = tab.G[cut]
                    aj = S * (-189 + 42 * W1 + 21 * W2 - 63 * n1 + winterm) - gcut
                    a_store[(edge, j, (a, side))] = (aj, W)
                    suma += aj
                    sum_numbers += -189
                    sum_winterms += winterm
                    sum_cut_all += gcut
                    sum_near += 42 * W1 + 21 * W2
                    sum_on += 63 * n1
                    # the telescoping leaves this wall's cut parts at the positions Wother + 1 to length - Wother - 2
                    if Wother + 1 <= j <= length - Wother - 2:
                        sum_cut_inner += gcut
            if S * inner > -sum_cut_inner:
                fail.append("(6) face %d%d" % (a, side))
            if sum_numbers != -378 * (M + N) + 1512:
                fail.append("Lemma 3, the numbers, face %d%d" % (a, side))
            ntwice = 0
            for ij in val:
                t = taken.get(ij, 0)
                if ij in inner_set:
                    if t != 0:
                        fail.append("Lemma 3, an inner window is taken by a wall, face %d%d" % (a, side))
                else:
                    near_two = (ij[0] <= Wp or ij[0] >= M - Wp - 1) and (ij[1] <= Wq or ij[1] >= N - Wq - 1)
                    if t != (2 if near_two else 1):
                        fail.append("Lemma 3, a frame window is taken %d times, face %d%d" % (t, a, side))
                    if near_two:
                        ntwice += 1
            if ntwice != 4 * Wp * Wq:
                fail.append("Lemma 3, %d windows near two walls, not (2 Wp)(2 Wq), face %d%d" % (ntwice, a, side))
            if frame > sum_winterms + 4 * Wp * Wq * 189:
                fail.append("Lemma 3, the windows, face %d%d" % (a, side))
            d_w = frame - sum_winterms
            d_c = sum_cut_all - sum_cut_inner
            if d_c > 4 * (Wp + Wq) * tab.g2:
                fail.append("Lemma 3, the cut parts, face %d%d" % (a, side))
            d_n = 7 * delta9 - sum_near
            if d_n > 8 * 504:
                fail.append("Lemma 3, the centres near a wall, face %d%d" % (a, side))
            d_o = -63 * Nside + sum_on
            if d_o > 0:
                fail.append("Lemma 3, the centres on a wall, face %d%d" % (a, side))
            for nm, dv in (("windows", d_w), ("cuts", d_c), ("near", d_n), ("on", d_o)):
                if worst_single[nm] is None or dv > worst_single[nm]:
                    worst_single[nm] = dv
            gap3 = S * 63 * (F - US) - suma
            if gap3 > tab.K2:
                fail.append("Lemma 3 face %d%d" % (a, side))
            if worst3 is None or gap3 > worst3:
                worst3 = gap3
    res["lemma3_gap"] = worst3 / (63.0 * S)
    res["lemma3_gap_S63"] = worst3
    res["single"] = worst_single

    sumL = 0
    sum_u_all = 0
    worst_edge = None
    worst9 = None
    edge_sums = []
    for run in range(3):
        fa = (run + 2) % 3          # face A is across this axis
        fb = (run + 1) % 3          # face B
        if tab.nwin(fa, run) != tab.WA or tab.nwin(fb, run) != tab.WB:
            fail.append("the deal at edges along %d" % run)
        length = dims[run]
        for sa in (0, 1):
            for sb in (0, 1):
                edge = (run, tuple(sorted([(fa, sa), (fb, sb)])))

                def dA(cell):
                    return cell[fa] if sa == 0 else dims[fa] + 1 - cell[fa]

                def dB(cell):
                    return cell[fb] if sb == 0 else dims[fb] + 1 - cell[fb]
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
                            cell[fa] = z if sa == 0 else dims[fa] + 1 - z
                            cell[fb] = x if sb == 0 else dims[fb] + 1 - x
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
                    sA = a_store[(edge, j, (fa, sa))]
                    sB = a_store[(edge, j, (fb, sb))]
                    if sA != (aA, tab.WA) or sB != (aB, tab.WB):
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
                edge_sums.append((run, length, esum))
                sumL += esum
    res["edge_excess"] = worst_edge / (63.0 * S)
    res["edge_excess_S63"] = worst_edge
    res["edge_sums"] = edge_sums
    res["nine_worst_left"] = worst9
    if sumphi - U > sumF_US + sum_u_all:
        fail.append("Lemma 4, its middle line")
    gap4 = S * 63 * (sumphi - U) - sumL
    res["lemma4_gap_S63"] = gap4
    res["lemma4_gap"] = gap4 / (63.0 * S)
    res["sumL"] = sumL / (63.0 * S)
    if gap4 > 6 * tab.K2 + S * 24 * 9 * 63:
        fail.append("Lemma 4")
    s = m + n + h
    rhs10 = tab.LAM * (4 * s - 24) + 12 * tab.rng2 + 6 * tab.K2 + S * 24 * 9 * 63
    if S * 63 * (7 * len(C) - vol) > rhs10:
        fail.append("(10)")
    res["room10"] = (rhs10 - S * 63 * (7 * len(C) - vol)) / (63.0 * S)
    res["fail"] = fail
    return res


def beam_period(tab, MA, MB, P, C):
    """A beam that repeats with period P along t.  C: centres (ca, cb, t): ca across the two faces A (1..MA),
    cb across the two faces B (1..MB), 0 <= t < P.  Face A's rows are counted along cb (MB >= 2 WA + 2),
    face B's along ca (MA >= 2 WB + 2).  Returns (S*63*sum of L over the four edges and P positions,
    S*63*((sum of phi) - U), the largest left side of (9), the four face gaps S*63*(F - U_S) - (sum of a(j)),
    the four edge sums)."""
    S = tab.S
    assert MB >= 2 * tab.WA + 2 and MA >= 2 * tab.WB + 2 and MA >= 6 and MB >= 6
    Cs = set(C)
    for (x, y, z) in C:
        assert 1 <= x <= MA and 1 <= y <= MB and 0 <= z < P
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
            if 1 <= q[0] <= MA and 1 <= q[1] <= MB:
                assert q not in cov
                cov.add(q)
    U = MA * MB * P - len(cov)
    sumphi = sum((x == 1) + (x == MA) + (y == 1) + (y == MB) for (x, y, z) in C)
    total = 0
    worst = None
    astore = {}
    esums = []
    for sa in (0, 1):
        for sb in (0, 1):
            es = 0
            for j in range(P):
                reg = []
                for (x, y, z) in C:
                    dA = x if sa == 0 else MA + 1 - x
                    dB = y if sb == 0 else MB + 1 - y
                    t = (z - j) % P
                    if t <= 2 and in_region(tab, dB, dA):
                        reg.append((dB, t, dA))
                ubox = 0
                for xx in (1, 2, 3):
                    for zz in (1, 2, 3):
                        cell = ((zz if sa == 0 else MA + 1 - zz), (xx if sb == 0 else MB + 1 - xx), (j + 1) % P)
                        if cell not in cov:
                            ubox += 1
                assert ubox == u_from_region(reg)
                left, ph, ph2 = nine_left(tab, reg)
                if worst is None or left > worst:
                    worst = left
                es += L_from_region(tab, reg)
                astore[("A", sa, sb, j)] = a_from_region(tab, reg, "A")
                astore[("B", sb, sa, j)] = a_from_region(tab, reg, "B")
            esums.append(es)
            total += es
    facegaps = []
    for (ax, side) in (("A", 0), ("A", 1), ("B", 0), ("B", 1)):
        F = US = 0
        for (x, y, z) in C:
            d = (x if side == 0 else MA + 1 - x) if ax == "A" else (y if side == 0 else MB + 1 - y)
            if d == 1:
                F += 1
        for d in (1, 2, 3):
            for o in range(1, (MB if ax == "A" else MA) + 1):
                for z in range(P):
                    cell = ((d if side == 0 else MA + 1 - d), o, z) if ax == "A" else (o, (d if side == 0 else MB + 1 - d), z)
                    if cell not in cov:
                        US += 1
        suma = sum(astore[(ax, side, other, j)] for other in (0, 1) for j in range(P))
        facegaps.append(S * 63 * (F - US) - suma)
    return total, S * 63 * (sumphi - U), worst, facegaps, esums
