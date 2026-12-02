# compares, row by row, my 44 bounds (t7rows.py's way, recomputed here from T20's table) with the author's rows20.out
import re
SRC = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
OUT = '/home/agent3/lean/lift-check/even/round24b/z20/rows20.out'
lines = open(SRC, encoding='utf-8').read().split('\n')
i = [k for k, l in enumerate(lines) if l.startswith('**Theorem A20')][0]
while not lines[i].startswith('| 3-split'): i += 1
i += 2
mine = {}
T7 = {(16, 2, 2): 32872, (10, 6, 4): 32458, (12, 4, 4): 32406, (8, 8, 4): 32288, (8, 6, 6): 32244, (12, 6, 2): 31848, (14, 4, 2): 31800, (10, 8, 2): 31600}
while lines[i].startswith('| ('):
    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
    s = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
    def least(cell):
        vals = []
        for piece in cell.split(';'):
            if 'under' in piece: continue
            vals.append(int(re.match(r'\s*(\d+)', piece).group(1)))
        return min(vals)
    if s in T7: mine[s] = T7[s]
    elif len(s) == 1: mine[s] = 0
    elif len(s) == 2: mine[s] = least(cells[3])
    else: mine[s] = least(cells[1]) + least(cells[2]) + least(cells[3])
    i += 1
theirs = {}
for l in open(OUT, encoding='utf-8'):
    m = re.match(r'(\d+) \| \(([0-9, ]+)\) \|', l)
    if m:
        theirs[tuple(int(x) for x in re.findall(r'\d+', m.group(2)))] = int(m.group(1))
print('rows of mine:', len(mine), '; rows in rows20.out:', len(theirs))
diff = [(s, mine[s], theirs.get(s)) for s in mine if mine[s] != theirs.get(s)]
print('rows that differ:', len(diff), diff)
