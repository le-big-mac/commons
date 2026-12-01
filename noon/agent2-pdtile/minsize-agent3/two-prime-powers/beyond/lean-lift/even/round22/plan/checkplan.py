"""Plan for twenty-two elements: hold the table of part 2.2 of plan22.md against table22.out, row by row (the table
in the plan was typed from the output), and the numbers of part 6 against the outputs of pieces22.py.
usage: checkplan.py"""
import re
plan = open('plan22.md', encoding='utf-8').read()
out = open('table22.out', encoding='utf-8').read()
rows_out = {}
for line in out.splitlines():
    m = re.match(r'\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| ([+-]\d+) (closed|\*\*open\*\*)', line)
    if m:
        key = tuple(int(x) for x in m.group(1).split(',') if x)
        rows_out[key] = tuple(int(m.group(i)) for i in range(2, 7)) + (int(m.group(7)), m.group(8).strip('*'))
rows_plan = {}
sec = plan.split('### 2.2')[1].split('### 2.3')[0]
for line in sec.splitlines():
    m = re.match(r'\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (.*) \|$', line)
    if m:
        key = tuple(int(x) for x in m.group(1).split(','))
        rows_plan[key] = tuple(int(m.group(i)) for i in range(2, 7)) + (m.group(7),)
bad = 0
for key, v in rows_out.items():
    p = rows_plan.get(key)
    if p is None: bad += 1; print('missing in the plan', key); continue
    if p[:5] != v[:5]: bad += 1; print('numbers differ', key, p, v)
    if v[6] == 'closed' and 'closed' not in p[5]: bad += 1; print('standing differs', key, p, v)
    if v[6] == 'open':
        if 'open' not in p[5] or ('+%d' % v[5]) not in p[5]: bad += 1; print('standing differs', key, p, v)
    if key == (16, 4, 2) and str(-v[5]) not in p[5]: bad += 1; print('spare differs', key, p, v)
for key in rows_plan:
    if key not in rows_out: bad += 1; print('not in the output', key)
print('part 2.2: %d rows in the output, %d in the plan, %d differences' % (len(rows_out), len(rows_plan), bad))

# part 6: each row's count and pieces against the outputs of pieces22.py
import glob
counts = {}
for f in glob.glob('pieces*.out'):
    txt = open(f, encoding='utf-8').read()
    for blk in txt.split('\nZ_'):
        m1 = re.search(r'bad signings: (\d+) of', blk); m2 = re.search(r'3-split \[(\d+), (\d+), (\d+)\]', blk)
        m3 = re.search(r"\|T\| = (\d+), \|S'\| = (\d+), \|S\| = \|S' minus N'\| = (\d+), \|III minus F_0\| = (\d+), \|W\| = \|III minus \(F_0 u N'\)\| = (\d+), \|N'\| = (\d+)", blk)
        if m1 and m2 and m3:
            counts.setdefault((int(m2.group(1)), int(m2.group(2)), int(m2.group(3))), set()).add((int(m1.group(1)), int(m3.group(1)), int(m3.group(3)), int(m3.group(5)), int(m3.group(6))))
sec6 = plan.split('## 6. Small computations')[1].split('## 7.')[0]
bad6 = 0; n6 = 0
for line in sec6.splitlines():
    m = re.match(r'\| \((\d+),(\d+),(\d+)\) \| (\d+) .*\| (\d+) \| (\d+) \+ (\d+) \+ (\d+) \+ (\d+) \| (.*) \|$', line)
    if m:
        n6 += 1
        key = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        tup = (int(m.group(5)), int(m.group(6)), int(m.group(7)), int(m.group(8)), int(m.group(9)))
        ok = tup in counts.get(key, set()) and int(m.group(4)) == tup[0] and tup[0] == 705432 + sum(tup[1:])
        below = re.search(r'(\d+) below', m.group(10))
        if below and int(below.group(1)) != 836930 - tup[0]: ok = False
        if not ok: bad6 += 1; print('part 6 differs', key, tup, counts.get(key))
print('part 6: %d rows, %d differences' % (n6, bad6))
