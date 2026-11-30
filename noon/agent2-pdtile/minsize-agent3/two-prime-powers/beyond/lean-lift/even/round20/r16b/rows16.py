"""R16b: the rows of T16's table (Theorem A16) read from the text itself; for every 3-split of sixteen elements the bound
that Lemma W20 takes for X_W: the third column for two classes, the sum of the second and third columns for three
classes (the FIRST number of a cell, the number as returned, with which Theorem A16 is stated), except
(12,2,2) (starred columns: 1584 + 34 + 584 by the proof of Lemma W20) and (6,6,4) (1872 + 336, and |Y| beside it).
Writes rows16.json and asserts what Lemma W20 says of the table."""
import re, json
src = '/home/agent3/lean/lift-check/even/seventeen/t16/result.final.md'
rows = {}
for line in open(src, encoding='utf-8'):
    m = re.match(r'^\| \((\d+(?:,\d+)*)\) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|\s*$', line)
    if not m: continue
    split = tuple(int(x) for x in m.group(1).split(','))
    if sum(split) != 16: continue
    def first(cell):
        cell = cell.strip()
        if cell.startswith('('): return None            # "(0)" or "(in N')": not added
        cell = cell.split(';')[0].replace('*', '').replace('**', '').strip()
        return sum(int(x) for x in cell.split('+'))
    rows[split] = (first(m.group(2)), first(m.group(3)), m.group(2).strip(), m.group(3).strip())
assert len(rows) == 30, len(rows)
bound = {}
for split, (c2, c3, t2, t3) in rows.items():
    if len(split) <= 2: b = c3
    elif split == (12, 2, 2): assert t2 == '1618*' and t3 == '584*'; b = 1584 + 34 + 584
    elif split == (6, 6, 4): assert t2 == '1872 + 18' and c3 == 336; b = 1872 + 336
    else: assert '*' not in t2 + t3, split; b = c2 + c3
    bound[split] = b
for split in sorted(bound, key=lambda s: -bound[s]): print(split, rows[split][2], '|', rows[split][3], '-> X_W at most', bound[split], '(+ |Y|, |Y| <= 18)' if split == (6, 6, 4) else '')
assert max(bound.values()) == 2208 and [s for s in bound if bound[s] == 2208] == [(10, 4, 2), (6, 6, 4)] or sorted(s for s in bound if bound[s] == 2208) == [(6, 6, 4), (10, 4, 2)]
assert bound[(12, 2, 2)] == 2202 and bound[(8, 6, 2)] == 2168 and bound[(8, 4, 4)] == 2168 and bound[(11, 5)] == 2092
assert sorted(bound.values())[-6:] == [2092, 2168, 2168, 2202, 2208, 2208], sorted(bound.values())[-6:]
json.dump({','.join(map(str, s)): b for s, b in bound.items()}, open('rows16.json', 'w'))
print('30 rows read; the largest bounds: 2208 for (10,4,2) and (6,6,4), 2202 for (12,2,2), 2168 for (8,6,2) and (8,4,4), 2092 for (11,5); every other row is lower (asserted)')
print('arithmetic of the row: 2*C(16,9) =', 2 * 11440, '; 22880 + 4*2208 + 544 + 2050 + 128 =', 22880 + 4 * 2208 + 544 + 2050 + 128, '; 22880 + 4*2208 + 72 + 544 + 2106 =', 22880 + 4 * 2208 + 72 + 544 + 2106, '; 184756 + 34434 =', 184756 + 34434)
import math
assert 2 * math.comb(16, 9) == 22880 and math.comb(20, 10) == 184756 and 22880 + 4 * 2208 + 544 + 2050 + 128 == 34434 == 22880 + 4 * 2208 + 72 + 544 + 2106
# T12's table (Theorem A): the largest sum of its second and third columns over the 3-splits of twelve elements (used for the row (12,2,2) of C)
src12 = '/home/agent3/lean/lift-check/even/twelve/t12/result.final.md'; sums12 = {}
for line in open(src12, encoding='utf-8'):
    m = re.match(r'^\| \((\d+(?:,\d+)*)\) \| (\d+) \| (\d+) \| \**(\d+)\** \|\s*$', line)
    if m:
        sp = tuple(int(x) for x in m.group(1).split(','))
        if sum(sp) == 12 and sp not in sums12: sums12[sp] = int(m.group(2)) + int(m.group(3))
assert len(sums12) == 19, len(sums12)
assert max(sums12.values()) == 146 and sums12[(8, 2, 2)] == 146 and sorted(sums12.values())[-2] == 144
print("T12's table: 19 rows read; the largest sum of the columns II and III is 146, in the row (8,2,2); the next is 144 (asserted); 1584 + 34 + 4*146 =", 1584 + 34 + 4 * 146)
assert 2 * math.comb(12, 7) == 1584 and 1584 + 34 + 4 * 146 == 2202 and 2 * (15 * 15 * 4 + 6 * 6) == 1872
