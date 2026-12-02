# Referee z20a: the table of T20's Theorem A20 read by a program of mine (the FIRST table of the final text whose head begins "| 3-split | equal sums"):
# for each row the last number of each of the cells "equal sums", "II other", "III"; the 36 rows that are not three even classes: the largest sum;
# and the rows of Theorem 6 (a) formed again (E + III + 72 + II) with the III numbers that the text names.
import re
from ii_mine import E as Ek, bound, ROWS
lines = open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md', encoding='utf-8').read().split('\n')
start = [i for i, l in enumerate(lines) if l.startswith('| 3-split | equal sums')][0]
rows = {}
for l in lines[start + 2:]:
    if not l.startswith('| ('):
        break
    cells = [c.strip() for c in l.strip().strip('|').split('|')]
    k = tuple(int(x) for x in cells[0].strip('()').split(','))
    def last(c):
        c = re.sub(r'\([^)]*\)', '', c)          # drop parentheses such as (4,4,4,4,4)
        return int(re.findall(r'\d+', c)[-1])
    rows[k] = (last(cells[1]), last(cells[2]), last(cells[3]))
assert len(rows) == 44 and all(sum(k) == 20 for k in rows)
even3 = [k for k in rows if len(k) == 3 and all(x % 2 == 0 for x in k)]
assert sorted(even3) == sorted(ROWS)
others = sorted(((sum(rows[k]), k) for k in rows if k not in even3), reverse=True)
print("rows read: %d; three even classes: %d; the 36 others: largest sums of the three cells: %s" % (len(rows), len(even3), others[:4]))
print("the eight rows, last numbers of the cells (equal sums, II other, III):", {k: rows[k] for k in ROWS})
III = {(8, 6, 6): 4544, (16, 2, 2): 8832, (12, 4, 4): 5256, (10, 6, 4): 4968, (14, 4, 2): rows[(14, 4, 2)][2], (12, 6, 2): rows[(12, 6, 2)][2], (8, 8, 4): rows[(8, 8, 4)][2], (10, 8, 2): rows[(10, 8, 2)][2]}
for k in ROWS:
    assert rows[k][0] == Ek(k)
    print("   %s: E %d, III %d, E + III %d, + 72 + II(%d) = %d%s" % (k, Ek(k), III[k], Ek(k) + III[k], bound(k), Ek(k) + III[k] + 72 + bound(k), "; with 32 for II: %d" % (Ek(k) + III[k] + 104) if k == (16, 2, 2) else ""))
print("arithmetic: 4*2208 = %d, 36*146 = %d, 6*828 = %d, 2*(15*15*4 + 6*6*1) = %d" % (4 * 2208, 36 * 146, 6 * 828, 2 * (15 * 15 * 4 + 36)))
