# Referee's recomputation of the constants of Statements 1 to 3 (Fact II14, Lemma F's cases, Lemma P).
# T14's table and R1066's table are read from the source texts; the text's quotations are typed in refpairs.py.
import re, sys
from math import comb
import refpairs as R

E = '/home/agent3/lean/lift-check/even/'
t14 = {}
for line in open(E + 'fifteen/t14/result.final.md', encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \| (.*?) \| (.*?) \| (.*?) \|', line)
    if mm:
        split = tuple(int(x) for x in mm.group(1).split(','))
        if sum(split) != 14:
            continue
        cells = [mm.group(2), mm.group(3), mm.group(4)]
        nums = [[int(x) for x in re.findall(r'\d+', c)] for c in cells]
        t14[split] = nums
print('rows of T14\'s table read at the source:', len(t14))
diff = 0
for split, q in sorted(R.T14.items()):
    src = t14[split]
    # the text takes: for (10,2,2) the numbers in brackets (the second number of the cell); else the first
    a = src[0][1] if split == (10, 2, 2) else src[0][0]
    b = src[1][1] if split == (10, 2, 2) else src[1][0]
    c = src[2][0]
    if (a, b, c) != q:
        diff += 1
        print('DIFFERS', split, 'source', src, 'text', q)
    # the last column against the two first and 34
    two = len(split) == 2
    tot = (0 if two else src[0][0]) + src[1][0] + 34
    if tot != c:
        print('  note: row', split, ': columns add to', tot, 'last column', c)
print('T14\'s 24 rows as the text quotes them against the source: %d differ' % diff)

# R1066's Lemma L10 at the source
txt = open(E + 'round22/r1066/result.final.md', encoding='utf-8').read()
i = txt.index('**2. Lemma L10')
seg = txt[i:i + 1500]
l10 = {}
for mm in re.finditer(r'\((\d+), (\d+), (\d+)\) for \(([0-9,]+)\)', seg):
    l10[tuple(int(x) for x in mm.group(4).split(','))] = tuple(int(mm.group(k)) for k in (1, 2, 3))
print('rows of R1066\'s Lemma L10 read at the source: %d; differ from the text\'s quotation: %d'
      % (len(l10), sum(1 for k in R.L10 if l10.get(k) != R.L10[k]) + (len(l10) != len(R.L10))))

b = R.B
# numbers b(r) against the products that R1066's proof of L10 names (m_X of ten elements)
for s, (o, a2, m) in sorted(l10.items()):
    prod = 1
    for r in s:
        prod *= b[r]
    if prod != m:
        print('  L10 m differs from the product of b(r) for', s, prod, m)

# ---- Fact II14
N = {2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
best0 = 0
bestsum = 0
for split in R.T14:
    if len(split) == 3:
        a = split[0]
        z = N[14 - a] * comb(a, a // 2)
        best0 = max(best0, z)
        bestsum = max(bestsum, z + R.T14[split][0])
by_a = {a: N[14 - a] * comb(a, a // 2) for a in range(5, 13)}
print('Fact II14: sum-0 bound by the largest class a:', by_a)
print('Fact II14: largest sum-0 bound %d; largest c_II over three classes %d; their sum %d (the text: 1848, 494, 2342); row by row the largest of (sum-0 bound + c_II) is %d'
      % (best0, max(R.T14[s][0] for s in R.T14 if len(s) == 3), best0 + max(R.T14[s][0] for s in R.T14 if len(s) == 3), bestsum))

# ---- Lemma P
print('(C1): 20 * 580 = %d, 20 * 570 = %d' % (20 * 580, 20 * 570))
print('(C2a): 2 * (3432 + 34) + 8 * 614 = %d' % (2 * (3432 + 34) + 8 * 614))
plain = {}
for split, (c2, c3, tot) in R.T14.items():
    if len(split) == 1:
        continue
    m = 1
    for r in split:
        m *= b[r] if 1 not in split else 0
    plain[split] = 20 * ((0 if len(split) == 2 else c2) + c3) + 2 * m
txtlist = dict(R.PLAIN)
bad = 0
for split in sorted(plain, key=lambda s: -plain[s]):
    t = txtlist.get(split)
    flag = ''
    if t is None:
        flag = '(special case in the text: plain count too large)' if plain[split] > 11896 else '(special case in the text)'
    elif t != plain[split]:
        flag = 'DIFFERS from the text\'s %d' % t
        bad += 1
    print('  plain count %-12s %6d %s' % (split, plain[split], flag))
print('plain counts that differ from the text\'s list: %d; splits with a plain count above 11896: %s'
      % (bad, sorted(s for s in plain if plain[s] > 11896)))
print('the five plain counts named in the proof: (10,2,2) %d (8,4,2) %d (6,6,2) %d (6,4,4) %d (9,5) %d'
      % tuple(plain[s] for s in ((10, 2, 2), (8, 4, 2), (6, 6, 2), (6, 4, 4), (9, 5))))
# (10,2,2)
t10 = {}
for s, (o, a2, m) in l10.items():
    t10[s] = 20 * o + 2 * m
print('(10,2,2), T_10 = 20 o* + 2 m by the 3-split of X_10:', {s: t10[s] for s in sorted(t10)})
print('   (a) v_Y <= j_10: 8 * 40 + 2 * max(254, max a_II = %d) = %d' % (max(v[1] for v in l10.values()), 8 * 40 + 2 * max(254, max(v[1] for v in l10.values()))))
print('   (7,3): 20 * 36 = %d; 8 * 36 + 2 * 56 = %d' % (20 * 36, 8 * 36 + 2 * 56))
print('   (6,2,2): O(X_6) empty: 20 * 30 + 2 * max(80, 48) = %d; v_Y < j_6: 20 * 30 + 8 * 8 + 2 * 80 = %d; v_Y >= j_6, not v_6: 20 * 38 + 2 * 32 = %d; v_Y = v_6: 20 * 30 + 8 * 8 + 2 * 40 = %d'
      % (600 + 160, 600 + 64 + 160, 760 + 64, 600 + 64 + 80))
tmax = max(828, 824, max(t10[s] for s in t10 if s not in ((6, 2, 2), (7, 3))), 720)
print('   largest T_10: %d; 20 * 428 + 4 * 828 = %d; with (b) alone: 20 * 428 + 4 * 824 = %d; with 436: %d' % (tmax, 20 * 428 + 4 * 828, 20 * 428 + 4 * 824, 20 * 436 + 4 * 828))
print('(8,4,2): T_8 = 140, 8 * 20 + 2 * 24 = %d, 8 * 10 + 140 = %d; 20 * 460 + 12 * 220 = %d; with the model\'s finer (iii) (8 * 8 + 140 = %d, 8 * 10 + 2 * 40 = %d): 20 * 460 + 12 * 208 = %d'
      % (208, 220, 20 * 460 + 12 * 220, 204, 160, 20 * 460 + 12 * 208))
print('(6,6,2): 1600; 20 * 120 + 2 * 2 * 8 * 8 = %d; 80 * 20 + 32 * 8 + 2 * 2 * 8 * 20 = %d; 8 * 120 + 1600 = %d; 20 * 450 + 2656 = %d; 20 * 450 + 1600 = %d'
      % (2400 + 256, 1600 + 256 + 640, 960 + 1600, 9000 + 2656, 9000 + 1600))
print('(6,4,4): T_6 = 40, 2 * 20 + 2 * 8 = %d, 2 * 8 + 2 * 20 = %d; 20 * 494 + 36 * 56 = %d; 20 * 494 + 36 * 40 = %d' % (56, 56, 20 * 494 + 36 * 56, 20 * 494 + 36 * 40))
print('(9,5): 20 * 570 + 2 * 192 = %d; 576 * 10 + 192 * 22 = %d' % (20 * 570 + 384, 5760 + 192 * 22))
print('the largest number of the lemma: %d' % max(11600, 11844, 11896, 11872, 11840, 11784, 11656, max(txtlist.values())))
print('|E(X)| for (6,4,4): %d; for (10,2,2): %d' % (2 * (comb(6, 4) * 4 * 4 + comb(6, 5)), 2 * comb(10, 6)))
print('6 * 11896 = %d; 6 * 11856 = %d; 6 * 12173 = %d; 501954 - 384384 - 30928 - 13602 = %d' % (6 * 11896, 6 * 11856, 6 * 12173, 501954 - 384384 - 30928 - 13602))
