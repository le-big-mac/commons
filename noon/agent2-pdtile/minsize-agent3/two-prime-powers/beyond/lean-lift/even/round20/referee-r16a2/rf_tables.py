# The numbers of Lemma W20, Lemma I20 (b) and Proposition 1 from the tables of T16 and T12 AS THEY STAND in the final
# texts (the rows are read from the files), and the arithmetic.  No counting.  Every line is asserted.
import re, sys
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
E = '/home/agent3/lean/lift-check/even/'

def table(path, ncol_min):
    rows = {}
    for line in open(path, encoding='utf8'):
        m = re.match(r'^\|\s*\(([0-9,]+)\)\s*\|(.*)$', line)
        if not m: continue
        sp = tuple(int(x) for x in m.group(1).split(','))
        cells = [c.strip() for c in m.group(2).split('|')]
        if sp in rows: continue          # the first table with this row is the theorem's
        rows[sp] = cells
    return rows

t16 = table(E + 'seventeen/t16/result.final.md', 4)
t12 = table(E + 'twelve/t12/result.final.md', 3)
parts16 = [p for p in t16 if sum(p) == 16]
parts12 = [p for p in t12 if sum(p) == 12]
assert len(parts16) == 30 and len(parts12) == 19, (len(parts16), len(parts12))

def num(cell):
    # the first number of a cell ("1886; 1854†" -> 1886; "1618*" -> 1618; "(in N′)" -> None; "(0)" -> 0; "1872 + 18" -> 1890)
    if 'in N' in cell: return None
    c = cell.split(';')[0].replace('*', '').replace('(', '').replace(')', '').strip()
    return sum(int(x) for x in c.split('+'))

T16 = {p: (num(t16[p][0]), num(t16[p][1])) for p in parts16}
T12 = {p: (num(t12[p][0]), num(t12[p][1])) for p in parts12}
import rf
assert T16 == rf.T16, 'the table typed into rf.py differs from T16\'s text'
print('T16: 30 rows read from the final text; they are the rows typed into rf.py')
starred = [p for p in parts16 if '*' in t16[p][0] or '*' in t16[p][1]]
assert starred == [(12, 2, 2)], starred
print('rows of T16 with a star (outside N\' as well):', starred)

XW = {}
for p in parts16:
    a, b = T16[p]
    if p == (12, 2, 2): XW[p] = 2 * comb(12, 7) + 34 + 4 * 146
    elif p == (6, 6, 4): XW[p] = 1872 + 336
    elif len(p) <= 2: XW[p] = b
    else: XW[p] = a + b
order = sorted(XW.items(), key=lambda kv: -kv[1])
print('Lemma W20, X_W by the 3-split of C, largest first:', order[:10])
assert XW[(10, 4, 2)] == 1728 + 480 == 2208 and XW[(6, 6, 4)] == 2208 and XW[(12, 2, 2)] == 1584 + 34 + 584 == 2202
assert XW[(8, 6, 2)] == 1720 + 448 == 2168 and XW[(8, 4, 4)] == 1880 + 288 == 2168 and XW[(11, 5)] == 2092 and XW[(9, 7)] == 2028
assert XW[(9, 4, 3)] == 1136 + 756 == 1892
rest = [v for p, v in XW.items() if p not in ((10, 4, 2), (6, 6, 4), (12, 2, 2), (8, 6, 2), (8, 4, 4), (11, 5))]
assert max(rest) == 2028
three_rest = [v for p, v in XW.items() if len(p) == 3 and p not in ((10, 4, 2), (6, 6, 4), (12, 2, 2), (8, 6, 2), (8, 4, 4))]
assert max(three_rest) == 1892
two = sorted([T16[p][1] for p in parts16 if len(p) == 2], reverse=True)
print('third column of the rows with two classes:', two)
assert two == [2092, 2028, 1886, 1384, 1228, 1184, 924, 0]
assert (2 * 15 * 15 * 4, 2 * 6 * 6 * 1) == (1800, 72) and 1800 + 72 == 1872 and T16[(6, 6, 4)] == (1872 + 18, 336)
# T12
print('T12: 19 rows read:', T12)
s3 = max(a + b for p, (a, b) in T12.items() if len(p) == 3); s2 = max(b for p, (a, b) in T12.items() if len(p) == 2)
sums = sorted(((a or 0) + b, p) for p, (a, b) in T12.items())
print('T12: largest sum of the two columns over rows with three classes:', s3, '; largest third column over rows with two classes:', s2, '; the sums:', sums[-4:])
assert s3 == 146 == 114 + 32 and T12[(8, 2, 2)] == (114, 32) and s2 == 128 and sums[-2][0] == 144
# Proposition 1, Lemma I20 (b), Theorem R20 (i)
assert 2 * comb(16, 9) == 22880 and 484 + 34 == 518 and max(456, 288) == 456
assert 4 * (2208 + 18) == 8904 and 22880 + 8904 + 544 == 32328 and 22880 + 8832 + 544 + 2178 == 34434 and 34434 - 32328 == 2106
assert 184756 + 34434 == 219190 and comb(20, 10) == 184756
print('arithmetic: 22880 = 2 C(16,9); 484 + 34 = 518; 4 (2208 + 18) = 8904; 22880 + 8904 + 544 = 32328; 34434 - 32328 = 2106; all asserted')
