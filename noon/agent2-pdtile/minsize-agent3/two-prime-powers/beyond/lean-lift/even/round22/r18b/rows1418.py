"""R18b: reads the 37 rows of T18's table (Theorem A18) and the 24 rows of T14's table (Theorem A14) from the texts
and asserts the numbers of Lemma W22 and Fact Z14."""
import re
T18 = '/home/agent3/lean/lift-check/even/round19/t18/result.final.md'
T14 = '/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md'


def last_int(c):
    return int(re.findall(r'\d+', c.split(';')[-1])[0])


rows18 = {}
for line in open(T18, encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        cells = mm.group(2).split('|')
        if len(cells) == 6:
            rows18[tuple(int(x) for x in mm.group(1).split(','))] = tuple(last_int(c) for c in cells[:3])
assert len(rows18) == 37, len(rows18)
FOUR = [(6, 6, 6), (8, 6, 4), (10, 4, 4), (14, 2, 2)]
print('T18, Theorem A18: 37 rows read.  The four rows (E, II other, III):')
for k in FOUR:
    print('  %s: %s' % (k, rows18[k]))
assert rows18[(6, 6, 6)] == (7184, 96, 1248) and rows18[(8, 6, 4)] == (7056, 178, 1344)
assert rows18[(10, 4, 4)] == (6960, 204, 1440) and rows18[(14, 2, 2)] == (6006, 272, 2456)
other = {}
for k, (e, s2, s3) in rows18.items():
    if k in FOUR:
        continue
    assert e % 2 == 0
    other[k] = s3 if len(k) <= 2 else e + s2 + s3
    if len(k) == 2:
        assert e == 0 and s2 == 0, k
top = sorted(other.items(), key=lambda kv: -kv[1])
print('the other 33 rows, the bound for |Z(C)| (two classes: the column III; three classes: the sum of the three columns); the largest:')
for k, v in top[:8]:
    print('  %s: %d' % (k, v))
assert top[0] == ((10, 6, 2), 8412) and top[1] == ((12, 4, 2), 8388) and top[2] == ((15, 3), 8316)
assert other[(8, 8, 2)] == 8178 and other[(13, 5)] == 8178 and all(v <= 7736 for k, v in top[5:])
assert max(other.values()) <= 8432
base = {(6, 6, 6): 7184 + 1248, (8, 6, 4): 7056 + 1344, (10, 4, 4): 6960 + 1440, (14, 2, 2): 6006 + 4 * 596}
cap = {(6, 6, 6): 96, (8, 6, 4): 178, (10, 4, 4): 204, (14, 2, 2): 136}
for k in FOUR:
    assert base[k] <= 8432
    print('  %s: base %d, cap of Y %d, together %d = 8432 + %d; |Z| > 8432 needs |Y| > %d' % (k, base[k], cap[k], base[k] + cap[k], base[k] + cap[k] - 8432, 8432 - base[k]))
assert max(base[k] + cap[k] for k in FOUR) == 8604 == 8432 + 172
assert [8432 - base[k] for k in FOUR] == [0, 32, 32, 42]
# under (nu)
nu = {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}
for k in FOUR:
    assert base[k] + nu[k] <= 8432
print('under (nu): %s, each at most 8432; only (6,6,6) reaches 8432' % ', '.join('%s: %d' % (k, base[k] + nu[k]) for k in FOUR))
assert [base[k] + nu[k] for k in FOUR] == [8432, 8400, 8402, 8398]
# T14
rows14 = {}
for line in open(T14, encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        cells = mm.group(2).split('|')
        if len(cells) == 4:
            rows14[tuple(int(x) for x in mm.group(1).split(','))] = cells
assert len(rows14) == 24, len(rows14)
z14 = {}
for k, cells in rows14.items():
    if k == (10, 2, 2):
        continue
    ii = int(re.findall(r'\d+', cells[0])[0])
    iii = int(re.findall(r'\d+', cells[1])[0])
    z14[k] = iii if len(k) <= 2 else ii + iii
top14 = sorted(z14.items(), key=lambda kv: -kv[1])
print('T14, Theorem A14: 24 rows read; the 23 rows other than (10,2,2): the largest bounds for |Z(D)|: %s' % ', '.join('%s: %d' % kv for kv in top14[:5]))
assert top14[0][1] == 570 and max(z14.values()) == 570
from math import comb
assert 2 * comb(10, 6) + 2 * 8 + 4 * 40 == 596
print('(10,2,2): 2 C(10,6) + 2*8 + 4*40 = 596; so |Z(D)| <= 596 for fourteen elements (asserted: every other row at most 570)')
assert 2 * comb(14, 8) == 6006 and 6006 + 4 * 596 == 8390
