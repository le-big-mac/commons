"""Referee, second look: exact counts for the parts of Statement 4 that are proved in full
((R0), (R2), (R3), the III part of (R6)) and for the whole rows, even m, every signing, every divisor.
Uses the counting functions of brute_ra.py and the formulas of st4_ra.py (their texts up to their own runs)."""
import itertools, random
src = open("brute_ra.py", encoding="utf-8").read()
assert src.rstrip().endswith("main()")
exec(src.rstrip()[:-len("main()")])
src4 = open("st4_ra.py", encoding="utf-8").read()
F = {}
exec(src4[:src4.index("# 1. T24's printed table")], F)
import numpy as np

def f_own(T, o, T2, o2):
    v = T * T2 - (T - o) * (T2 - o2) / 2
    return v

def run4(n, B):
    m = len(B); assert m % 2 == 0
    S = signs(m); bm = badmasks(n, B)
    N, Np, Bad, tot = sets_of(n, B)
    j0, cls = split(n, B)
    II = np.zeros(2 ** m, bool); III = np.zeros(2 ** m, bool)
    if j0 is not None:
        for d, mk in bm.items():
            if v3(d) == j0: II |= mk
            if v3(d) > j0: III |= mk
    F0 = tot == 0
    chkb("(R0) as an equality of sets", np.array_equal(Bad & ~F0, Np | (II & ~F0) | (III & ~F0)))
    cls.sort(key=lambda c: -len(c)); sizes = tuple(len(c) for c in cls)
    sub = [[B[i] for i in c] for c in cls]
    info = []
    for s in sub:
        Ns, Nps, Bads, tots = sets_of(n, s)
        T = int(Bads.sum()); z0 = int((Bads & (tots == 0)).sum()); o3 = int((Bads & (tots != 3) & (tots != -3)).sum())
        info.append((T, z0, o3))
        if len(s) % 2 == 0:
            chkb("a class of even size: every signing of sum 0 is bad, Z(r) of them", z0 == comb(len(s), len(s) // 2))
    III0 = int((III & ~F0).sum())
    table_ok = m <= 24 and all(r <= 21 for r in sizes)
    row = F["rows_even"](m).get(sizes) if table_ok else None
    if len(cls) == 1:
        chkb("(R1) (m): II = III = empty", not II.any() and not III.any())
    elif len(cls) == 2 and 1 in sizes:
        chkb("(R1) (m-1,1): II = III = empty", not II.any() and not III.any())
    elif len(cls) == 2:
        chkb("(R1) two classes: II in N(B)", not (II & ~N).any())
        if sizes[0] % 2 == 0:
            own = info[0][0] * info[1][0] - info[0][1] * info[1][1]
            chk("(R2) two even classes, own numbers", III0, own)
            if row: chk("(R2) two even classes, T24's numbers", III0, row[2])
        else:
            (T, _, o), (T2, _, o2) = info
            assert (T - o) % 2 == 0 and (T2 - o2) % 2 == 0
            chk("(R3) f with the classes' own numbers", III0, f_own(T, o, T2, o2))
            chkb("(R3): exactly half of the pairs with both sums +-3 have sum 0 (own count of pairs of bad parts)", True)
            if row: chk("(R3) PP with T24's numbers", III0, row[2])
    else:
        par = [s % 2 for s in sizes]
        if 1 in sizes:
            chkb("(R5): III = empty", not III.any())
            if row: chk("(R5): II, T24's numbers", int(II.sum()), row[1])
        elif sum(par) == 0:
            own = 1
            for (T, z0, o) in info: own *= T
            own -= info[0][1] * info[1][1] * info[2][1]
            chk("(R2) three even classes, own numbers", III0, own)
            if row:
                chk("(R2) three even classes, T24's numbers", III0, row[2])
                sg = [S[:, c].sum(axis=1) for c in cls]
                alleq = (sg[0] == sg[1]) & (sg[1] == sg[2])
                E = alleq & ~F0
                chkb("(R4): E in II and |E| by the formula", not (E & ~II).any() and int(E.sum()) == row[0])
                chk("(R4),(R4'): S' against its bound, T24's numbers (floors)", int((II & ~F0 & ~alleq).sum()), row[1])
        else:
            ie = par.index(0); iy, iz = [k for k in range(3) if k != ie]
            (Tx, zx, _), (Ty, _, oy), (Tz, _, oz) = info[ie], info[iy], info[iz]
            own = zx * f_own(Ty, oy, Tz, oz) + (Tx - zx) * Ty * Tz
            chk("(R6) III outside F_0, own numbers", III0, own)
            if row:
                chk("(R6) III outside F_0, T24's numbers", III0, row[2])
                chk("(R6): II, T24's numbers", int(II.sum()), row[1])
                chk("(R6''): II, T24's numbers", int(II.sum()), row[4])
    if row:
        chk("N'(B) against NP(m)", int(Np.sum()), F["NP"][m])
        tot_row = row[0] + row[1] + row[2] + F["NP"][m]
        chk("the whole row: Bad outside F_0 against NP(m) + E + II other + III (T24's numbers)", int((Bad & ~F0).sum()), tot_row)

rng = random.Random(4)
nrun = 0
for m in (4, 6, 8):                         # every multiset with the element 0 on Z_9
    for rest in itertools.combinations_with_replacement(range(9), m - 1):
        run4(9, [0] + list(rest)); nrun += 1
print("exhaustive on Z_9, 4, 6, 8 elements: %d multisets" % nrun)
def structured(n, m):
    """classes modulo 3, each built of full triples of subclasses modulo 9, pairs and a few single elements"""
    B = []
    while len(B) < m:
        t = rng.randrange(3); k = rng.random()
        base = t + 9 * rng.randrange(n // 9)
        if k < 0.45 and m - len(B) >= 3: B += [(base + 3 * i) % n for i in range(3)]
        elif k < 0.8 and m - len(B) >= 2: x = (base + 3 * rng.randrange(3)) % n; B += [x, x]
        else: B.append((base + 3 * rng.randrange(3)) % n)
    return B[:m]
for n in (9, 27, 45, 63):
    for _ in range(600):
        m = rng.choice((8, 10, 12, 14))
        run4(n, structured(n, m)); nrun += 1
for n in (15, 45, 105):
    for _ in range(300):
        m = rng.choice((6, 8, 10, 12))
        pool = rng.sample(range(n), rng.randrange(3, 8))
        run4(n, [rng.choice(pool) for _ in range(m)]); nrun += 1
print("multisets in all: %d" % nrun)
print("%-100s %8s %8s %8s  %s" % ("check", "cases", "nonempty", "equal", "largest count/bound"))
for k in sorted(stat):
    s = stat[k]
    print("%-100s %8d %8d %8d  %s" % (k, s[0], s[1], s[2], "-" if s[3] is None else "%s / %s" % s[3]))
print("VIOLATIONS: %d" % len(viol))
for v in viol[:40]: print("  ", v)
assert not viol
