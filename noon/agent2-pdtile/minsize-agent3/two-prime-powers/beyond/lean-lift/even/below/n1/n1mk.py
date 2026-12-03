# n1mk.py -- cuts the tables of result.md out of the outputs (no number is typed by hand in the two tables).
import re, json
out = open('n1num-150-1000.out').read()
blocks = re.split(r'\n=== every even m >= (\d+) ===\n', out)
tabs = {}
for i in range(1, len(blocks), 2):
    m0 = int(blocks[i])
    rows = {}
    for line in blocks[i + 1].splitlines():
        mm = re.match(r'\s+(\{[0-9,]+\})\s+sb-type term ([0-9.]+)(?:\s+mine ([0-9.]+) \(([^;]+);)?', line)
        if mm:
            w = re.search(r'with W: ([0-9.]+)', line)
            rows[mm.group(1)] = (mm.group(2), mm.group(3), mm.group(4), w.group(1) if w else None)
        mm = re.match(r'\s+nu([12])\((\d+)\) = ([0-9.]+)', line)
        if mm:
            rows['nu' + mm.group(1)] = mm.group(3)
    tabs[m0] = rows
lines = ['| pattern | sb-type term u(d\\*; 202) | my term K_p(G; 202), and the case that gives it | with the weight W, 202 | sb-type, 400 | mine, 400 | sb-type, 1002 | mine, 1002 |', '|---|---|---|---|---|---|---|---|']
for pat in [k for k in tabs[202] if k.startswith('{')]:
    a = tabs[202][pat]
    b = tabs[400][pat]
    c = tabs[1002][pat]
    lines.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (pat, a[0], ('%s (%s)' % (a[1], a[2])) if a[1] else '', a[3] or '', b[0], b[1] or '', c[0], c[1] or ''))
lines.append('| **ν°(m₀)** (computed upper bound) | %s | | | %s | | %s | |' % (tabs[202]['nu1'], tabs[400]['nu1'], tabs[1002]['nu1']))
lines.append('| **ν\\*(m₀)** (computed upper bound) | %s | | | %s | | %s | |' % (tabs[202]['nu2'], tabs[400]['nu2'], tabs[1002]['nu2']))
T1 = '\n'.join(lines)
rows = {r['m']: r for r in json.load(open('n1-table-150-1000.json'))}
lines = ['| m | ν°(m) | ν\\*(m) | pattern 5 | pattern 25 | pattern 7 | {5,7}, sb-type | {5,7}, with W | sa: NP°(m)/C | sa: NP\\*(m)/C | sa: Direct(5,1,m)/c_m |', '|---|---|---|---|---|---|---|---|---|---|---|']
for m in (150, 160, 170, 180, 190, 200, 202, 250, 300, 400, 500, 600, 800, 1000):
    r = rows[m]
    f = lambda k: ('%.6f' % r[k]) if k in r else ''
    lines.append('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (m, f('nu1'), f('nu2'), f('t5'), f('t25'), f('t7'), f('u57'), f('w57'), f('saCirc'), f('saStar'), f('saD5')))
T2 = '\n'.join(lines)
s = open('result.src.md').read()
assert '@@T1@@' in s and '@@T2@@' in s
s = s.replace('@@T1@@', T1).replace('@@T2@@', T2)
assert '@@' not in s
open('result.md', 'w').write(s)
print(T1)
print(T2)
