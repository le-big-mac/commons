# named18.py -- the named multisets of eighteen elements of T18's folder (the best known of each row: named2.out and
# extra_rows.txt, read as data), with Z(C), Y(C) and the pieces counted by rlib and held against Lemma W22 (2),
# Lemma Y14 and Lemma H22 (a').
import re
from rlib import Count

ROOT = '/home/agent3/lean/lift-check/even/round19/t18/'
FOUR = {(6, 6, 6): (8432, 96), (8, 6, 4): (8400, 178), (10, 4, 4): (8400, 204), (14, 2, 2): (8390, 136)}
items = []
for line in open(ROOT + 'named2.out', encoding='utf-8'):
    m = re.search(r'on Z_(\d+) \[([0-9, ]+)\]', line)
    if m:
        C = [int(x) for x in m.group(2).split(',')]
        if len(C) == 18:
            items.append((int(m.group(1)), C, line.split(',')[0][:60]))
for line in open(ROOT + 'extra_rows.txt', encoding='utf-8'):
    m = re.match(r'(\d+):([0-9,]+)\s*$', line)
    if m:
        C = [int(x) for x in m.group(2).split(',')]
        if len(C) == 18:
            items.append((int(m.group(1)), C, 'extra_rows'))
fails = 0
seen = set()
for n, C, name in items:
    key = (n, tuple(sorted(C)))
    if key in seen:
        continue
    seen.add(key)
    ct = Count(C, n)
    if ct.j0 is None:
        continue
    sizes = tuple(sorted((len(c) for c in ct.classes), reverse=True))
    F0 = ct.F0
    Z = int(ct.Z().sum()); Y = int(ct.Y().sum())
    III = int((ct.III() & ~F0).sum())
    NP = int(ct.Nprime().sum())
    bad = int((ct.badall() & ~F0).sum())
    Sp = None
    extra = ''
    if len(sizes) == 3:
        s = [ct.sum_on(c) for c in ct.classes]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        Sp = int((ct.II() & ~F0 & ~eq).sum())
        E = int((eq & ~F0).sum())
        extra = ' E %d S\' %d' % (E, Sp)
    ok = True
    if sizes in FOUR:
        base, cap = FOUR[sizes]
        ok = (Z - Y <= base) and (Y <= cap)
        nus = []
        nu = True
        for a in range(3):
            for b in range(a + 1, 3):
                U = [C[i] for i in ct.classes[a] + ct.classes[b]]
                cu = Count(U, n)
                NPu = cu.Nprime()
                nus.append(int(NPu.sum()))
                if (NPu & ~cu.E()).any():
                    nu = False
        extra += ' (nu) %s N\' of the unions %s' % (nu, nus)
        if sizes == (14, 2, 2):
            ok = ok and Y <= min(nus[0], nus[1])
        if nu:
            ok = ok and Y <= {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}[sizes]
    if not ok:
        fails += 1
    print('%s n=%d split %s: Bad minus F0 %d, N\' %d, III minus F0 %d,%s; Z(C) %d, Y(C) %d, Z - Y %d, Z - 8432 = %d %s' % (
        'ok  ' if ok else 'FAIL', n, sizes, bad, NP, III, extra, Z, Y, Z - Y, Z - 8432, C))
print('named multisets of eighteen: %d, failures %d' % (len(seen), fails))
