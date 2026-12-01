# alone.py M SEED SECONDS [ROWS] -- multisets of eighteen (or fourteen) elements ALONE, every 3-split, exact counts by
# rlib; held against T18's (T14's) columns as bounds for the sets themselves, Fact Z14, Lemma Y14, Lemma W22 (2),
# Lemma H22 (a').  ROWS = 'four' restricts to the four rows (and for 14 to (10,2,2)).
import sys, re, time, random
import numpy as np
from rlib import Count
from gen import build, partitions3

M = int(sys.argv[1]); SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3])
ROWS = sys.argv[4] if len(sys.argv) > 4 else 'all'
rng = random.Random(SEED)
ROOT = '/home/agent3/lean/lift-check/even/'


def read_table(path, ncols):
    tab = {}
    on = False
    for line in open(path, encoding='utf-8'):
        if line.startswith('**Theorem A18 (the table)') or line.startswith('**Theorem A14.**'):
            on = True
        if on and line.startswith('So ') and tab:
            break
        if not on or not line.startswith('| ('):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        key = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
        if sum(key) != M:
            continue
        tab[key] = cells[1:1 + ncols]
    return tab


def num_last(cell):
    # the number that the theorem states: after ';' if there is one (the dagger numbers); brackets apart
    c = cell.replace('†', '').replace('‡', '').replace('*', '').strip()
    br = re.findall(r'\((\d+)\)', c)
    c2 = re.sub(r'\(\d+\)', '', c).strip()
    parts = [p.strip() for p in c2.split(';') if p.strip()]
    main = int(parts[-1]) if parts else None
    return main, (int(br[0]) if br else None)


if M == 18:
    raw = read_table(ROOT + 'round19/t18/result.final.md', 3)
    TAB = {}
    for key, cells in raw.items():
        TAB[key] = tuple(num_last(c)[0] for c in cells)      # (E, II other, III)
    assert len(TAB) == 37, len(TAB)
    FOUR = {(6, 6, 6): (7184 + 1248, 96), (8, 6, 4): (7056 + 1344, 178), (10, 4, 4): (6960 + 1440, 204),
            (14, 2, 2): (6006 + 4 * 596, 136)}
    NU_CAP = {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}
else:
    raw = read_table(ROOT + 'fifteen/t14/result.final.md', 2)
    TAB = {}
    for key, cells in raw.items():
        a, abr = num_last(cells[0]); b, bbr = num_last(cells[1])
        if key == (10, 2, 2):
            a, b = abr, bbr                                   # the numbers for II \ F_0 and III \ F_0 themselves
        if len(key) == 2:
            a = 0                                             # two classes: II is not counted (Z has none of it)
        TAB[key] = (0, a if a is not None else 0, b)
    assert len(TAB) == 24, len(TAB)

parts = partitions3(M)
if ROWS == 'four':
    parts = list(FOUR) if M == 18 else [(10, 2, 2), (6, 6, 2), (9, 5), (6, 4, 4), (8, 4, 2)]
MODS = [(4, 1), (4, 5), (4, 7), (3, 35), (4, 35), (3, 25), (3, 175), (5, 35), (3, 55), (3, 385)]
stats = {}
fails = 0
count = 0
t0 = time.time()


def mx(key, val):
    if key not in stats or val > stats[key]:
        stats[key] = val


def check(name, ok, info):
    global fails
    stats['asserted ' + name] = stats.get('asserted ' + name, 0) + 1
    if not ok:
        fails += 1
        print('FAIL', name, info, flush=True)


while time.time() - t0 < SECONDS:
    split = rng.choice(parts)
    k, r = rng.choice(MODS)
    level0 = 1 if rng.random() < 0.8 else 2
    C, n = build(split, k, r, rng, level0)
    ct = Count(C, n)
    if ct.j0 is None:
        continue
    sizes = tuple(sorted((len(c) for c in ct.classes), reverse=True))
    if sizes != tuple(split):
        continue
    count += 1
    F0 = ct.F0
    II = ct.II(); III = ct.III() & ~F0
    Z = ct.Z(); Y = ct.Y()
    nz = int(Z.sum()); ny = int(Y.sum())
    assert not (Z & F0).any() and not (Y & ~Z).any()
    Ecol, IIcol, IIIcol = TAB[sizes]
    info = (sizes, n, C)
    alleven = len(sizes) == 3 and all(s % 2 == 0 for s in sizes)
    if len(sizes) == 3:
        s = [ct.sum_on(c) for c in ct.classes]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        if alleven:
            Eset = eq & ~F0
            Sp = II & ~F0 & ~eq
            if M == 18:
                check('T18 col E >= |three equal sums not 0|', int(Eset.sum()) <= Ecol, info)
                check('T18 col II other >= |S\'|', int(Sp.sum()) <= IIcol, info + (int(Sp.sum()),))
                mx('S\' minus col2 %s' % (sizes,), int(Sp.sum()) - IIcol)
            else:
                check('T14 col II >= |II minus F0|', int((II & ~F0).sum()) <= IIcol, info + (int((II & ~F0).sum()),))
        else:
            check('col II >= |II| (a class of odd size)', int(II.sum()) <= IIcol, info + (int(II.sum()),))
    check('col III >= |III minus F0|', int(III.sum()) <= IIIcol, info + (int(III.sum()),))
    mx('III minus col3 %s' % (sizes,), int(III.sum()) - IIIcol)
    # Z inside (II minus F0, three classes) union (III minus F0)
    if len(sizes) == 3:
        check('Z inside II or III outside F0', not (Z & ~((II | III) & ~F0)).any(), info)
    else:
        check('Z inside III outside F0 (two classes)', not (Z & ~III).any(), info)
    if M == 14:
        rownum = 596 if sizes == (10, 2, 2) else (IIcol if len(sizes) == 3 else 0) + IIIcol
        check('Fact Z14: |Z(D)| <= 596', nz <= 596, info + (nz,))
        check('|Z(D)| <= the number of its row', nz <= rownum, info + (nz,))
        mx('Z(D) %s' % (sizes,), nz)
        mx('Z(D) fourteen', nz)
        if rownum:
            mx('Z(D) minus row %s' % (sizes,), nz - rownum)
        continue
    # eighteen
    if sizes in FOUR:
        base, cap = FOUR[sizes]
        check('W22 (2) base %s' % (sizes,), nz - ny <= base, info + (nz, ny))
        check('W22 (2) cap %s' % (sizes,), ny <= cap, info + (nz, ny))
        mx('Y %s' % (sizes,), ny); mx('Z-Y %s' % (sizes,), nz - ny); mx('Z %s' % (sizes,), nz)
        # (nu): N'(U) = E(U) for the three unions
        nu = True
        npu = []
        for a in range(3):
            for b in range(a + 1, 3):
                U = [C[i] for i in ct.classes[a] + ct.classes[b]]
                cu = Count(U, n)
                NPu = cu.Nprime(); Eu = cu.E()
                npu.append(int(NPu.sum()))
                if (NPu & ~Eu).any():
                    nu = False
        if nu:
            stats['multisets with (nu) %s' % (sizes,)] = stats.get('multisets with (nu) %s' % (sizes,), 0) + 1
            check('H22 (a\') Y under (nu) %s' % (sizes,), ny <= NU_CAP[sizes], info + (ny,))
            mx('Y under (nu) %s' % (sizes,), ny)
            check('H22 (a\') Z under (nu) %s' % (sizes,), nz <= {(6, 6, 6): 8432, (8, 6, 4): 8400, (10, 4, 4): 8402, (14, 2, 2): 8398}[sizes], info + (nz,))
        if sizes == (14, 2, 2):
            # classes sorted by size: the unions (0,1) and (0,2) are C_14 with a pair
            check('Y14: |Y| <= min |N\'(C14 + Q)|', ny <= min(npu[0], npu[1]), info + (ny, npu))
            mx('Y minus min N\'(C14+Q) (14,2,2)', ny - min(npu[0], npu[1]))
        if sizes == (6, 6, 6):
            # Lemma E666 (1): |S'| <= (n1 n2 + n1 n3 + n2 n3)/2
            check('E666 (1) by n_c', int(Sp.sum()) * 2 <= npu[0] * npu[1] + npu[0] * npu[2] + npu[1] * npu[2], info + (int(Sp.sum()), npu))
        rownum = base + cap
    else:
        rownum = (Ecol + IIcol + IIIcol) if len(sizes) == 3 else IIIcol
        mx('Z minus row, rows outside the four with number > 0', nz - rownum if rownum else -10 ** 9)
    check('W22 (2): |Z(C)| <= number of the row', nz <= rownum, info + (nz,))
    check('|Z(C)| <= 8604', nz <= 8604, info + (nz,))
    mx('Z(C) eighteen', nz)

print('SUMMARY m %d seed %d seconds %d rows %s: multisets %d, failures %d' % (M, SEED, SECONDS, ROWS, count, fails))
for key in sorted(stats):
    print(key, stats[key])
