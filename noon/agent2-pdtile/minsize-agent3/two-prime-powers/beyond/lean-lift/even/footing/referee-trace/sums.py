"""sums.py: the look-up's own sums formed again, from T20's table read as data; every line asserted."""
import re, math
from rlib import *
P = paths(); t = norm(raw(P['T20']))
i = t.index('| (18,2) | 0 | 0 | 17968'); a = t.rfind('| 3-split', 0, i); seg = t[a:a + 7000]
rows = re.findall(r'\| \((\d+(?:,\d+)*)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]*(?:closed|open)[^|]*)\|', seg)
print('rows read from T20 table:', len(rows)); assert len(rows) == 44
def last(c): return int(re.findall(r'\d+', c)[-1])
def first(c): return int(re.findall(r'\d+', c)[0])
oth = []; even3 = []
for r in rows:
    sp = tuple(int(x) for x in r[0].split(','))
    assert sum(sp) == 20
    if len(sp) == 3 and all(x % 2 == 0 for x in sp): even3.append(sp); continue
    val = 0 if len(sp) == 1 else (last(r[3]) if len(sp) == 2 else first(r[1]) + last(r[2]) + last(r[3]))
    valfirst = 0 if len(sp) == 1 else (first(r[3]) if len(sp) == 2 else first(r[1]) + first(r[2]) + first(r[3]))
    oth.append((val, valfirst, sp))
print('three even classes:', len(even3), sorted(even3)); assert len(even3) == 8 and len(oth) == 36
oth.sort(reverse=True); print('largest of the 36, second numbers:', oth[:4]); print('largest of the 36, first numbers (Rules alone):', sorted(((b, s) for a, b, s in oth), reverse=True)[:3])
assert oth[0][0] == 30688 and oth[0][2] == (17, 3)
r182 = [x for x in oth if x[2] == (18, 2)][0]; print('(18,2):', r182); assert r182[0] == 17968 == 2 * 8984
rank = [x[2] for x in oth].index((18, 2)) + 1; print('rank of (18,2) among the 36:', rank)
assert 2 * 9278 == 18556 and 18556 <= 30688
assert 30688 // 2 == 15344 and 32346 // 2 == 16173 and 32872 // 2 == 16436
print('rows of the 36 with a class of eighteen:', [x for x in oth if 18 in x[2]])
# with O(18) = x: which x makes (18,2) the largest of the 36: 2x > 30688
print('2*O(18) > 30688 iff O(18) >=', 30688 // 2 + 1)
# T20 row (18,2)
assert 2 * 8984 + 2178 == 20146 and 2 * 9278 + 2178 == 20734 and 2 * 16128 + 2178 == 34434 and 2 * 16129 + 2178 > 34434
# O21 / T21 row (18,3)
assert 62838 + 2 * 57604 == 178046 and 62838 + 2 * 57898 == 178634 and 62838 + 2 * 89204 == 241246
assert math.comb(18, 9) == 48620 and 48620 + 9278 == 57898 and 48620 + 8984 == 57604
assert math.comb(20, 10) == 184756 and 184756 + 34434 == 219190 and 220294 - 184756 == 35538 and 220314 - 184756 == 35558
assert math.comb(22, 11) == 705432 and 705432 + 131498 == 836930 and 851172 - 705432 == 145740
assert 6 * 9278 + 8206 == 63874 and 2 * 35538 + 8206 == 79282 and 87516 + 4356 + 4 * 9278 + 8206 == 137190 and 87516 + 4356 + 4 * 8984 + 8206 == 136014
assert (215998 - 62838) // 2 == 76580 and 62838 + 2 * 65526 == 193890
assert 2 * 34434 + 8206 == 77074 and (131498 - 8206) // 2 == 61646
print('thresholds: T21 92812 against 248462:', (248462 - 62838) // 2, '; 91524 against 245886:', (245886 - 62838) // 2, '; 92166 against 247170:', (247170 - 62838) // 2)
print('O23 rows not re-formed (table not read as data).  ALL ASSERTIONS PASSED')
