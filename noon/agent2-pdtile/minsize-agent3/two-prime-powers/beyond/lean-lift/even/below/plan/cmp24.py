# compares the rows of check24.out (this folder's program) with the column "row" (Rules alone: the first number) of T24's table
import re, sys
mine = {}
for line in open('check24.out'):
    mm = re.match(r"\s+row \(([\d, ]+)\) E (\d+) II (\d+) III (\d+) row (\d+)", line)
    if mm:
        key = tuple(int(t) for t in mm.group(1).replace(' ', '').split(',') if t)
        mine[key] = tuple(int(mm.group(i)) for i in (2, 3, 4, 5))
tab = {}
for line in open('/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'):
    mm = re.match(r"\| \(([\d,]+)\) \| (\d+) \| ([\d; †]+) \| ([\d; †]+) \| 30928 \| ([\d; †]+) \|", line)
    if mm:
        key = tuple(int(t) for t in mm.group(1).split(','))
        first = lambda s: int(s.split(';')[0].strip())
        tab[key] = (int(mm.group(2)), first(mm.group(3)), first(mm.group(4)), first(mm.group(5)))
same = sum(1 for k in tab if mine.get(k) == tab[k])
print("rows in T24's table:", len(tab), "rows of mine:", len(mine), "equal in all four columns (E, II other, III, row):", same)
for k in tab:
    if mine.get(k) != tab[k]: print("  differs:", k, "table", tab[k], "mine", mine.get(k))
