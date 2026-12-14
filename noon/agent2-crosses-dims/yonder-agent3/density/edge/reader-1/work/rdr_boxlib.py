# Reader's own reckoning of sections 2 to 5 of the addendum on an arrangement in a box.
# Written from the text of the addendum only (before opening mine/edge_box_test.py).
# Whole numbers throughout: the table's entries are S = 2 times the note's, so every
# quantity that holds G or Phi is kept S-fold.
import json

w = {1: 7, 2: 7, 3: 6, 4: 1}


class Table:
    def __init__(self, path):
        T = json.load(open(path))
        self.S = T["scale"]
        self.LAM = T["Lambda"]
        self.G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
        self.PHI = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["Phi"].items()}
        self.g2 = max(abs(v) for v in self.G.values())      # S times g
        self.f2 = max(abs(v) for v in self.PHI.values())    # S times f
        self.K2 = self.S * (8 * 504 + 16 * 189) + 16 * self.g2   # S times K_face


def key(cells):
    return tuple(sorted(cells))


# ---------------------------------------------------------------- from the corner beam (section 4)
def a_from_beam(tab, c, face):
    if face == "A":            # wall x = 1, depth z
        cc = [(x, t, z) for (x, t, z) in c]
    else:                      # wall z = 1, depth x
        cc = [(z, t, x) for (x, t, z) in c]
    W1 = sum(w[d] for (r, t, d) in cc if r == 1 and t == 1)
    W2 = sum(w[d] for (r, t, d) in cc if r == 2 and t == 1)
    n1 = sum(1 for (r, t, d) in cc if r == 1 and t == 1 and d <= 3)
    v1 = sum(w[d] for (r, t, d) in cc if r <= 3)
    v2 = sum(w[d] for (r, t, d) in cc if r >= 2)
    cut = key([(r - 3, t, d) for (r, t, d) in cc if r >= 3])
    return tab.S * (-189 + 42 * W1 + 21 * W2 - 63 * n1 + (7 * v1 - 189) + (7 * v2 - 189)) - tab.G[cut]


def u_from_beam(c):
    cs = set(c)
    u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            nb = [(x, 1, z), (x - 1, 1, z), (x + 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z - 1), (x, 1, z + 1)]
            if not any(q in cs for q in nb):
                u += 1
    return u


def L_from_beam(tab, c):
    """S * 63 * L(c)"""
    return a_from_beam(tab, c, "A") + a_from_beam(tab, c, "B") + tab.S * 63 * u_from_beam(c)


def nine_left(tab, c):
    """S*63*L(c) + Phi(s) - Phi(s')   (must be at most Lambda)"""
    s = key([(x, t, z) for (x, t, z) in c if t <= 1])
    s2 = key([(x, t - 1, z) for (x, t, z) in c if t >= 1])
    return L_from_beam(tab, c) + tab.PHI[s] - tab.PHI[s2], tab.PHI[s], tab.PHI[s2]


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


def analyse(tab, dims, C, verbose=False):
    """Returns a dict of results; 'fail' lists every line of the reckoning that fails."""
    S = tab.S
    fail = []
    res = {}
    C = sorted(set(C))
    assert all(d >= 6 for d in dims)
    if not valid(dims, C):
        raise ValueError("not an arrangement")
    cov = covered_set(dims, C)
    assert all(v == 1 for v in cov.values())
    m, n, h = dims
    vol = m * n * h
    U = vol - len(cov)

    def nfaces(c):
        return sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3))

    sumphi = sum(nfaces(c) for c in C)
    res["centres"] = len(C)
    res["surplus7"] = 7 * len(C) - vol
    if 7 * len(C) - vol != sumphi - U:
        fail.append("(1)")

    # ------------------------------------------------ the six faces
    a_store = {}
    sumF_US = 0
    worst3 = None
    slack_id = 0
    for a in range(3):
        b, c_ax = [k for k in range(3) if k != a]
        M, N = dims[b], dims[c_ax]
        for side in (0, 1):
            def depth(cell):
                return cell[a] if side == 0 else dims[a] + 1 - cell[a]
            pts = [(cell[b], cell[c_ax], depth(cell)) for cell in C if depth(cell) <= 4]
            F = sum(1 for (p, q, d) in pts if d == 1)
            W = sum(w[d] for (p, q, d) in pts)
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
            # (2)
            if F - US != W - 3 * M * N - Nside:
                fail.append("(2) face %d%d" % (a, side))
            # windows
            colw = {}
            for (p, q, d) in pts:
                colw[(p, q)] = colw.get((p, q), 0) + w[d]
            val = {}
            for i in range(1, M - 1):
                for j in range(1, N - 1):
                    val[(i, j)] = sum(colw.get((i + di, j + dj), 0) for di in range(3) for dj in range(3))
            sumwin = sum(7 * v - 189 for v in val.values())
            delta9 = 0   # 9 * delta * w summed
            for (p, q, d) in pts:
                mu = min(p, 3, M + 1 - p)
                mu2 = min(q, 3, N + 1 - q)
                delta9 += (9 - mu * mu2) * w[d]
            # (3)
            if 63 * (F - US) != sumwin - 378 * (M + N) + 756 + 7 * delta9 - 63 * Nside:
                fail.append("(3) face %d%d" % (a, side))
            # walls
            suma = 0
            sumcut_inner = 0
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
                    if r <= 4:
                        byrp.setdefault((r, pl), []).append(d)
                for j in range(1, length - 1):
                    qm = j + 1
                    W1 = sum(w[d] for d in byrp.get((1, qm), []))
                    W2 = sum(w[d] for d in byrp.get((2, qm), []))
                    n1 = sum(1 for d in byrp.get((1, qm), []) if d <= 3)
                    v1 = sum(w[d] for r in (1, 2, 3) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), []))
                    v2 = sum(w[d] for r in (2, 3, 4) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), []))
                    cut = key([(r - 3, pl - j, d) for r in (3, 4) for pl in (j, j + 1, j + 2) for d in byrp.get((r, pl), [])])
                    gcut = tab.G[cut]
                    aj = S * (-189 + 42 * W1 + 21 * W2 - 63 * n1 + (7 * v1 - 189) + (7 * v2 - 189)) - gcut
                    a_store[(edge, j, (a, side))] = aj
                    suma += aj
                    if 3 <= j <= length - 4:
                        sumcut_inner += gcut
            # (6)
            inner = sum(7 * val[(i, j)] - 189 for i in range(3, M - 3) for j in range(3, N - 3))
            if S * inner > -sumcut_inner:
                fail.append("(6) face %d%d" % (a, side))
            # Lemma 3
            gap3 = S * 63 * (F - US) - suma
            if gap3 > tab.K2:
                fail.append("Lemma 3 face %d%d" % (a, side))
            if worst3 is None or gap3 > worst3:
                worst3 = gap3
    res["lemma3_worst_gap_x%d" % (63 * S)] = worst3

    # ------------------------------------------------ the twelve edges
    sumL = 0
    sum_u_all_places = 0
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
                pts = [(dB(cell), cell[run], dA(cell)) for cell in C if dA(cell) <= 4 and dB(cell) <= 4]
                bypl = {}
                for (x, pl, z) in pts:
                    bypl.setdefault(pl, []).append((x, z))
                # u at every place, from the box itself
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
                    sum_u_all_places += u
                esum = 0
                first_phi = last_phi = None
                for j in range(1, length - 1):
                    beam = [(x, t, z) for t in (0, 1, 2) for (x, z) in bypl.get(j + t, [])]
                    aA = a_from_beam(tab, beam, "A")
                    aB = a_from_beam(tab, beam, "B")
                    if a_store[(edge, j, (a, sa))] != aA or a_store[(edge, j, (b, sb))] != aB:
                        fail.append("a(j) of a face is not what the corner beam gives, edge %s j %d" % (edge, j))
                    ub = u_from_beam(beam)
                    if ub != ubox[j + 1]:
                        fail.append("u of the box is not what the corner beam gives, edge %s j %d" % (edge, j))
                    L = aA + aB + S * 63 * ub
                    left, ph, ph2 = nine_left(tab, beam)
                    assert left == L + ph - ph2
                    if left > tab.LAM:
                        fail.append("(9) edge %s j %d" % (edge, j))
                    if worst9 is None or left > worst9:
                        worst9 = left
                    if j == 1:
                        first_phi = ph
                    last_phi = ph2
                    esum += L
                # the line after (9)
                if esum + first_phi - last_phi > tab.LAM * (length - 2):
                    fail.append("telescoped (9) edge %s" % (edge,))
                exc = esum - tab.LAM * (length - 2)
                if exc > 2 * tab.f2:
                    fail.append("line after (9) edge %s" % (edge,))
                if worst_edge is None or exc > worst_edge:
                    worst_edge = exc
                sumL += esum
    res["edge_worst_excess_x%d" % (63 * S)] = worst_edge
    res["nine_worst_left"] = worst9
    # the step inside Lemma 4
    if sumphi - U > sumF_US + sum_u_all_places:
        fail.append("Lemma 4, its middle line")
    gap4 = S * 63 * (sumphi - U) - sumL
    res["lemma4_gap_x%d" % (63 * S)] = gap4
    res["lemma4_gap"] = gap4 / (63.0 * S)
    res["sumL"] = sumL / (63.0 * S)
    if gap4 > 6 * tab.K2 + S * 24 * 9 * 63:
        fail.append("Lemma 4")
    # Theorem 6:  |C| <= mnh/7 + 4(m+n+h)/21 + 159
    if 21 * len(C) > 3 * vol + 4 * (m + n + h) + 21 * 159:
        fail.append("Theorem 6")
    res["thm6_room"] = (3 * vol + 4 * (m + n + h) + 21 * 159 - 21 * len(C)) / 21.0
    res["fail"] = fail
    return res
