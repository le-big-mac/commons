# Referee, second look: T15's second table (proof of Remark S′), cut from T15's final text; its two last columns.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
raw = open(ROOT + "fifteen/t15/result.final.md", encoding="utf-8").read()
i = raw.index("| (5,5,5) | 1202 | 2444 | 512 | 4158 | 4160 |")
a = raw.rfind("\n\n", 0, i)
b = raw.find("\n\n", i)
blk = raw[a:b].strip().split("\n")
print("lines of the block:", len(blk))
for l in blk[:3]: print("   ", l[:400])
rows = []
for l in blk:
    m = re.match(r"\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", l)
    if m:
        rows.append((m.group(1), [int(x) for x in m.groups()[1:]]))
print("rows parsed:", len(rows))
bad = [(k, v) for k, v in rows if v[0] + v[1] + v[2] != v[3]]
print("rows whose first three numbers do not add up to the fourth:", bad)
print("column N: values", sorted(set(v[0] for k, v in rows)))
print("last column minus fourth: values", sorted(set(v[4] - v[3] for k, v in rows)))
by4 = sorted(rows, key=lambda r: -r[1][3])[:4]; by5 = sorted(rows, key=lambda r: -r[1][4])[:4]
print("largest of the fourth column:", [(k, v[3]) for k, v in by4])
print("largest of the last column:", [(k, v[4]) for k, v in by5])
m4 = by4[0][1][3]; m5 = by5[0][1][4]
print("L153 (a) with the fourth column: 2*%d + 544 = %d; with the last column: 2*%d + 544 = %d; closed means at most 8984" % (m4, 2 * m4 + 544, m5, 2 * m5 + 544))
# the room of the 1202 in every row at once
x = 0
while all(2 * (v[3] + x + 2) + 544 <= 8984 for k, v in rows): x += 2
print("every row's N raised together in steps of 2: the row (15,3) stays at most 8984 up to 1202 + %d = %d" % (x, 1202 + x))
assert m4 == 4158 and 2 * (4158 + 62) + 544 == 8984 and 2 * (4158 + 64) + 544 == 8988 and x == 62
