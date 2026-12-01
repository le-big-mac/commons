"""R18a: the arithmetic of Lemma Z18 from T18's table, read from T18's final text itself (no counting).
ASSERTS: the 37 rows are found; for the 33 3-splits other than (6,6,6), (14,2,2), (10,4,4), (8,6,4) the sum of the
columns 'equal sums' + 'II other' + 'III' (three classes) or the column 'III' (two classes) is at most 8412; the
numbers of the four special rows; and the sums of Theorem R22."""
import re
from math import comb
rows = {}
for ln in open('/home/agent3/lean/lift-check/even/round19/t18/result.final.md'):
    m = re.match(r'\| \(([0-9,]+)\) \|(.*)\|\s*$', ln)
    if not m: continue
    key = tuple(int(x) for x in m.group(1).split(','))
    if sum(key) != 18: continue
    cells = [c.strip() for c in m.group(2).split('|')]
    def num(c):   # the second number where a cell has two ('a; b †'): Theorem A18 states the second
        c = c.replace('†', '').replace('‡', '').replace('*', '').strip()
        return int(c.split(';')[-1])
    if key in rows: continue          # the first table with this row is Theorem A18's
    try:
        rows[key] = [num(c) for c in cells[:4]]
    except ValueError:
        continue
assert len(rows) == 37, len(rows)
special = {(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)}
mx = 0; arg = None
for key, (e, s, iii, npr) in rows.items():
    z = iii if len(key) <= 2 else e + s + iii
    if key not in special and z > mx: mx, arg = z, key
print('largest column sum outside the four special 3-splits: %d at %s' % (mx, arg))
assert mx == 8412 and arg == (10, 6, 2)
assert rows[(6, 6, 6)][:3] == [7184, 96, 1248] and rows[(14, 2, 2)][:3] == [6006, 272, 2456]
assert rows[(10, 4, 4)][:3] == [6960, 204, 1440] and rows[(8, 6, 4)][:3] == [7056, 178, 1344]
Z = {(6, 6, 6): 7184 + 1248 + 96, (14, 2, 2): 6006 + 136 + 4 * 580, (10, 4, 4): 6960 + 1368 + 170, (8, 6, 4): 7056 + 1248 + 178}
print('Lemma Z18:', Z)
assert Z == {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
assert 2 * comb(14, 8) == 6006 and 2 * comb(18, 10) == 87516 and comb(22, 11) == 705432 and 4 * 8432 == 33728
assert 2 * (comb(10, 6) * 16 + comb(10, 7)) == 6960 and 2 * (comb(8, 5) * 15 * 4 + comb(8, 6) * 6) == 7056 and 2 * (15 ** 3 + 6 ** 3 + 1) == 7184
w = max(Z.values()) - 8432
assert w == 96
# Theorem R22
assert 87516 + 33728 + 2048 + 8206 == 131498 and 705432 + 131498 == 836930
assert 4 * 96 + 1156 == 1540 and 87516 + 33728 + 1540 + 8206 == 130990 and 1026 + 130 == 1156   # (ii), the cases other than alpha
assert 87516 + 4 * (8432 + 96) + 2048 + 7714 == 131390          # (iii)
assert 87516 + 4 * 8412 + 2180 + 7998 == 131342                  # (iv), C not special
assert 87516 + 4 * 8451 + 2180 + 7998 == 131498                  # (iv), |Z(C)| <= 8451
assert 87516 + 4 * 8528 + 2180 + 7998 == 131806 and 131806 - 131498 == 308 and 705432 + 131806 == 837238
assert 87516 + 4 * 8528 + 2180 + 5990 == 129798 and 4100 + 1458 + 330 + 92 + 8 + 2 == 5990
assert 10254 - 2180 - 4 * 96 == 7690 and 2048 + 8206 == 10254
assert 2 * 512 + 2 == 1026 and 92 + 26 + 2 == 120 and 128 + 12 == 140 and 128 + 128 + 2 == 258 and 2 * 140 == 280
assert 10254 - 4 * 96 - 7998 == 1872 and 10254 - 2180 - 7998 == 76 and 7690 - 3466 - 432 == 3792 and 7690 - 4100 - 432 == 3158 and 330 + 92 + 8 + 2 == 432
assert 2178 + 2 == 2180 and 2048 + 120 == 2168 and 1928 + 120 == 2048 and 87516 + 4 * 8528 == 121628 and 97694 == 87516 + 2180 + 7998
assert 6006 + 8 + 2320 == 8334 and 6960 + 1368 + 2 == 8330 and 7056 + 1248 == 8304 and 7184 + 1248 == 8432
# Remark M
assert (2048 - 1156) // 4 == 223 and (10254 - 2048 - 7714) // 4 == 123 and (10254 - 2180 - 7498) // 4 == 144
assert 6006 + 272 + 2320 - 8432 == 166 and 6006 + 136 + 2456 - 8432 == 166 and 6006 + 272 + 2456 - 8432 == 302 and 6006 + 8 + 2456 == 8470
assert 6960 + 204 + 1440 - 8432 == 172 and 7056 + 178 + 1344 - 8432 == 146 and 6960 + 2 + 1440 == 8402 and 7056 + 1344 == 8400 and 6006 + 16 + 2320 == 8342
assert 8462 - 8432 == 30 and 8498 - 8432 == 66 and 8482 - 8432 == 50 and 87516 + 4 * 8528 + 2168 + 7714 == 131510
assert 131498 - 130990 == 508 and 131498 - 131390 == 108 and 131498 - 131306 == 192 and 87516 + 4 * 8528 + 2180 + 7498 == 131306 and 10254 - 2180 - 4 * 96 == 7690
assert 131498 - 128 == 131370 and 2048 - 4 * 96 == 1664
print('all sums asserted')
