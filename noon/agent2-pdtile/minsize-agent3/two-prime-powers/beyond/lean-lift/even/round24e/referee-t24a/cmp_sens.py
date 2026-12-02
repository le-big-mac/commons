# Referee: list (2) of the author's a-sens.out against my mysens.out, entry by entry
import re
a = {}
for line in open('../t24/a-sens.out', encoding='utf-8'):
    m = re.match(r'\s+(\w+)\((\w+)\) = (\d+): (closed up to (\d+) \((\d+) of room\); above it open: (.*)|no closed row opens)', line)
    if m:
        a[(m.group(1), m.group(2))] = (int(m.group(5)) if m.group(5) else None, (m.group(7) or '').strip())
b = {}
for line in open('mysens.out', encoding='utf-8'):
    m = re.match(r"\s+(\w+)\((\w+)\) = (\d+): \((\d+|'no[^']*'), \[(.*)\]\)", line)
    if m:
        b[(m.group(1), m.group(2))] = (int(m.group(4)) if m.group(4).isdigit() else None, m.group(5).replace("'", '').split(', ')[0])
    m = re.match(r"\s+(S19|O1) = (\d+): \((\d+), \[(.*)\]\)", line)
    if m:
        b[(m.group(1), m.group(1))] = (int(m.group(3)), m.group(4).replace("'", '').split(', ')[0])
print('entries of the author\'s list (2):', len(a), '; of mine:', len(b))
nd = 0; ncmp = 0
for k in a:
    if k not in b:
        print('not in mine:', k); continue
    ncmp += 1
    if a[k][0] != b[k][0] or (a[k][0] is not None and a[k][1] != b[k][1]):
        nd += 1; print('DIFFERS', k, 'author:', a[k], 'mine:', b[k])
print('entries compared:', ncmp, '; differing:', nd)
print('entries of mine that the author\'s list does not have:', sorted(k for k in b if k not in a))
# the map's first table of part 2.2 against my table and my counts of the named multisets
import mytable as mt
rows0 = mt.table(mt.base())
mine_counts = {}
for line in open('run-named.out', encoding='utf-8'):
    m = re.match(r"named \(([0-9,]+)\): .*; bad (\d+) = .*; N' (\d+); E (\d+); S' (\d+) .*\(outside F0 \d+\); III \d+ \(outside F0 (\d+);", line)
    if m:
        s = tuple(int(q) for q in m.group(1).split(','))
        mine_counts.setdefault(s, []).append((int(m.group(2)), int(m.group(5)), int(m.group(6)), int(m.group(3))))
nrow = 0; nd = 0; nc = 0; ncd = 0
intable = False
for line in open('../plan24-third.md', encoding='utf-8'):
    if line.startswith('| row | E | S′ by the Rules'): intable = True; continue
    if intable and line.startswith('| ('):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        s = tuple(int(q) for q in c[0].strip('()').split(','))
        E = int(c[1]); S = int(c[2]); III = int(c[3].split()[0]); above = int(c[5])
        r = rows0[s]; III_m = r['III2'] if r['III2'] is not None else r['III']
        nrow += 1
        if (E, S, III, above) != (r['E'], r['II'], III_m, r['row'] - mt.TARGET):
            nd += 1; print('MAP DIFFERS', s, (E, S, III, above), (r['E'], r['II'], III_m, r['row'] - mt.TARGET))
        best = c[9].split(';')
        tot = int(best[0]); pcs = tuple(int(x) for x in best[1].split('+'))
        nc += 1
        if (tot,) + pcs not in mine_counts.get(s, []):
            ncd += 1; print('MAP COUNT DIFFERS', s, (tot,) + pcs, mine_counts.get(s))
    elif intable and not line.startswith('|'):
        if nrow: break
print('rows of the map\'s first table of 2.2 read:', nrow, '; differing from my table in (E, S\', III, above):', nd, '; best multisets (total; S\' + III + N\') compared with my counts:', nc, '; differing:', ncd)
