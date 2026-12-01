# tabs.py -- the referee's recomputation of the constants of the part (from the text's definitions and from the
# tables of T18 and T14 as they stand in the final texts); prints every number and says where one differs.
import re
from math import comb

ROOT = '/home/agent3/lean/lift-check/even/'
diff = []


def say(name, mine, text):
    ok = (mine == text)
    print(('ok   ' if ok else 'DIFF ') + name + ': mine %s, text %s' % (mine, text))
    if not ok:
        diff.append(name)


def Cs(r, w):
    if r < 0 or abs(w) > r or (r + w) % 2:
        return 0
    return comb(r, (r + w) // 2)


def pure(s):
    tot = 0
    for w in range(-max(s), max(s) + 1):
        if w == 0:
            continue
        p = 1
        for r in s:
            p *= Cs(r, w)
        tot += p
    return tot


def Q(s, a):
    tot = 0
    for w in range(-22, 23):
        if w == 0:
            continue
        for tau in (2, -2):
            p = Cs(s[a] - 4, w + tau)
            for t, r in enumerate(s):
                if t != a:
                    p *= Cs(r, w)
            tot += p
    return tot


SIX = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
say('2 C(18,10) = |T|', 2 * comb(18, 10), 87516)
say('87516 + 4*8432', 87516 + 4 * 8432, 121244)
say('2^22', 2 ** 22, 4194304)
say('C(22,11) = |F_0|', comb(22, 11), 705432)
say('705432 + 131498', 705432 + 131498, 836930)
say('pure of the six lists', [pure(s) for s in SIX], [7692, 7168, 7200, 6750, 6720, 6272])
say('pure of the five lists of twenty', [pure(s) for s in [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]],
    [2050, 1920, 1800, 1792, 1680])
say('pure of the four lists with a class of ten or more', [pure(s) for s in [(10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)]],
    [6720, 6300, 6336, 6006])
# Lemma S22 (I): Q(s, a) + 128 by the size of the class
TEXT_Q = {(6, 4, 4, 4, 4): {4: 1920, 6: 1026}, (8, 4, 4, 4, 2): {4: 1792, 8: 896}, (6, 6, 4, 4, 2): {4: 1800, 6: 960},
          (6, 6, 6, 2, 2): {6: 900}, (8, 6, 4, 2, 2): {4: 1680, 6: 896, 8: 840}, (8, 8, 2, 2, 2): {8: 784}}
SI = {}
for s in SIX:
    mine = {}
    for a, r in enumerate(s):
        if r >= 4:
            mine[r] = Q(s, a)
    say('Q(s, a) for %s by class size' % (s,), mine, TEXT_Q[s])
    SI[s] = {r: q + 128 for r, q in mine.items()}
SIII = dict(zip(SIX, [280, 256, 608, 636, 848, 1156]))      # Lemma S22 (III), as stated (not recomputed: Li, Lh)
NU = dict(zip(SIX, [8206, 7682, 7714, 7264, 7234, 6786]))   # N22 (b), read in the final text
say('pure + 514 = N22 (b)', [pure(s) + 514 for s in SIX], [NU[s] for s in SIX])
# Lemma H22 (c): M_s
xI4 = {SIX[0]: 0, SIX[1]: 0, SIX[2]: 146}
MS = {}
for s in SIX:
    cands = []
    for r, b in SI[s].items():
        x = xI4.get(s, 172) if r == 4 else 172
        cands.append((b + 4 * x, 'I%d' % r))
    cands.append(((128 if False else 256) + 688, 'II'))
    cands.append((SIII[s] + 688, 'III'))
    MS[s] = max(cands)[0]
    print('   cases of %s: %s' % (s, sorted(cands, reverse=True)))
say('M_s', [MS[s] for s in SIX], [2048, 1920, 2512, 1716, 2496, 1844])
say('121244 + M_s + nu_s', [121244 + MS[s] + NU[s] for s in SIX], [131498, 130846, 131470, 130224, 130974, 129874])
say('R22 (ii) 130984', 121244 + 2048 + 7692, 130984)
say('R22 (ii) 131292', 121244 + 1842 + 8206, 131292)
say('R22 (ii) 130636', 121244 + 1154 + 32 + 8206, 130636)
say('R22 (iv)', 121244 + 688 + 4356 + 5210, 131498)
say('R22 (iv) 122574', 121244 + 688 + 128 + 514, 122574)
say('R22 (iv+)', 121244 + 688 + 3812 + 5754, 131498)
say('10254', 131498 - 121244, 10254)
say('(H-T) numbers', [10254 - v for v in (7522, 7134, 7242, 7144)], [2732, 3120, 3012, 3110])
say('7388, 7518', [10254 - 688 - 2178, 10254 - 688 - 2048], [7388, 7518])
say('R22\' (6)', [121244 + 2048 + 8204, 121244 + 2048 + 8204 + 705432], [131496, 836928])
# Remark P's table
rows = [(8206, 2048, 0, 131498), (8206, 1154, 172, 131292), (8206, 256, 172, 130394), (8206, 280, 172, 130418),
        (7682, 1920, 0, 130846), (7682, 1024, 172, 130638), (7682, 256, 172, 129870),
        (7714, 1928, 146, 131470), (7714, 1088, 172, 130734), (7714, 608, 172, 130254),
        (7264, 1028, 172, 130224), (7234, 1808, 172, 130974), (7234, 1024, 172, 130190), (6786, 1156, 172, 129874),
        (514, 128, 172, 122574)]
say('Remark P, the fifteen sums', [121244 + s_ + 4 * x + nprime for nprime, s_, x, _ in rows], [r[3] for r in rows])
# Remark P: is each "|S| at most" the largest of the cases it covers?
say('Remark P (8,4,4,4,2) otherwise', max(256, SIII[SIX[1]]), 256)
say('Remark P (6,6,4,4,2) otherwise', max(256, SIII[SIX[2]]), 608)
say('Remark P (6,6,6,2,2) any', max(SI[SIX[3]][6], 256, SIII[SIX[3]]), 1028)
say('Remark P (8,6,4,2,2) otherwise', max(SI[SIX[4]][6], SI[SIX[4]][8], 256, SIII[SIX[4]]), 1024)
say('Remark P (8,8,2,2,2) any', max(SI[SIX[5]][8], 256, SIII[SIX[5]]), 1156)


# T18's table, T14's table
def read_table(path, start, M):
    tab = {}
    on = False
    for line in open(path, encoding='utf-8'):
        if line.startswith(start):
            on = True
        if on and line.startswith('So ') and tab:
            break
        if on and line.startswith('| ('):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            key = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
            if sum(key) == M:
                tab[key] = cells[1:]
    return tab


def last_num(cell):
    c = re.sub(r'\(\d+\)', '', cell.replace('†', '').replace('‡', '').replace('*', ''))
    parts = [p.strip() for p in c.split(';') if p.strip()]
    return int(parts[-1]) if parts else 0


t18 = read_table(ROOT + 'round19/t18/result.final.md', '**Theorem A18 (the table)', 18)
say('rows of T18', len(t18), 37)
FOURROWS = [(6, 6, 6), (8, 6, 4), (10, 4, 4), (14, 2, 2)]
zrow = {}
for key, cells in t18.items():
    e, ii, iii = (last_num(c) for c in cells[:3])
    zrow[key] = (e + ii + iii) if len(key) == 3 else iii
    # the column E against the formula of (R4)
    if len(key) == 3 and all(k % 2 == 0 for k in key):
        f = sum(Cs(key[0], w) * Cs(key[1], w) * Cs(key[2], w) for w in range(-18, 19) if w)
        if f != e:
            diff.append('E of %s' % (key,)); print('DIFF E', key, f, e)
other = sorted(((v, k) for k, v in zrow.items() if k not in FOURROWS), reverse=True)
print('   rows outside the four, largest first:', other[:8])
say('outside the four rows: the largest numbers', [v for v, k in other[:5]], [8412, 8388, 8316, 8178, 8178])
say('every other row at most', other[5][0], 7736)
say('the four rows: E', [last_num(t18[k][0]) for k in FOURROWS], [7184, 7056, 6960, 6006])
say('the four rows: II other', [last_num(t18[k][1]) for k in FOURROWS], [96, 178, 204, 272])
say('the four rows: III', [last_num(t18[k][2]) for k in FOURROWS], [1248, 1344, 1440, 2456])
base = [7184 + 1248, 7056 + 1344, 6960 + 1440, 6006 + 4 * 596]
cap = [96, 178, 204, 136]
say('bases', base, [8432, 8400, 8400, 8390])
say('8604', max(b + c for b, c in zip(base, cap)), 8604)
say('x_C by row', [b + c - 8432 for b, c in zip(base, cap)], [96, 146, 172, 94])
say('|Y| needed above 8432', [8432 - b for b in base], [0, 32, 32, 42])
say('under (nu)', [base[0], base[1], base[2] + 2, base[3] + 8], [8432, 8400, 8402, 8398])
say('H22 (b): x_C by row', [base[0] + 96 - 8432, base[1] + 178 - 8432, base[2] + 84 - 8432, base[3] + 136 - 8432], [96, 146, 52, 94])
# (R4) for the three rows, from the Rules as stated
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
Mh = lambda r: comb(r, r // 2)


def r4(x, y, z):
    def tu(x, y, z):
        t = NP[x + y] * NP[x + z] / 2
        return t, min(t, NP[x + y] * Mh(z), NP[x + z] * Mh(y))
    tx, ux = tu(x, y, z); ty, uy = tu(y, x, z); tz, uz = tu(z, x, y)
    return min(tx + ty + tz, ux + uy + uz + min(tx, ty, tz))


say('(R4) for (8,6,4), (10,4,4), (14,2,2)', [r4(8, 6, 4), r4(10, 4, 4), r4(14, 2, 2)], [178, 204, 272])
say('(R2) for (10,4,4)', (252 + 40) * 36 - 252 * 36, 1440)
say('III of (8,6,4) = 6*224', 6 * 224, 1344)
t14 = read_table(ROOT + 'fifteen/t14/result.final.md', '**Theorem A14.**', 14)
say('rows of T14', len(t14), 24)
z14 = {}
for key, cells in t14.items():
    if key == (10, 2, 2):
        continue
    ii, iii = last_num(cells[0]), last_num(cells[1])
    z14[key] = (ii + iii) if len(key) == 3 else iii
big = sorted(((v, k) for k, v in z14.items()), reverse=True)
print('   T14, rows other than (10,2,2), II + III (III alone for two classes; the dagger number where there is one):', big[:6])
print('   T14 row (10,2,2) as it stands:', t14[(10, 2, 2)][:2], ' row (6,6,2):', t14[(6, 6, 2)][:2])
say('T14: the largest sum outside (10,2,2), with the numbers as returned (120 for (6,6,2))', max(big[0][0], 450 + 120), 570)
say('(10,2,2) by hand', 2 * comb(10, 6) + 2 * 8 + 4 * 40, 596)
say('T14 brackets for (10,2,2)', [int(x) for x in re.findall(r'\((\d+)\)', ' '.join(t14[(10, 2, 2)][:2]))], [436, 160])
say('6006 + 4*596', 6006 + 4 * 596, 8390)
print('DIFFERENCES:', diff if diff else 'none')
