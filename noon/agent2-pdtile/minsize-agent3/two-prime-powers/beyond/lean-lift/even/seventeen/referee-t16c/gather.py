# Referee: gathers, from my output files, the number of multisets and the largest values met for every row.
import re, glob
TEXT = {(16,): (0, 0, 136, 136), (15, 1): (0, 0, 136, 128), (14, 2): (None, 1228, 1364, 1128), (13, 3): (0, 1886, 2022, 714), (12, 4): (None, 924, 1060, 840),
 (11, 5): (None, 2092, 2228, 630), (10, 6): (None, 1384, 1520, 760), (9, 7): (None, 2028, 2164, 600), (8, 8): (None, 1184, 1320, 752), (14, 1, 1): (1202, 0, 1338, 700),
 (13, 2, 1): (0, 0, 136, 128), (12, 3, 1): (990, 0, 1126, 400), (12, 2, 2): (1618, 584, 2338, 2192), (11, 4, 1): (932, 0, 1068, 128), (11, 3, 2): (694, 936, 1766, 420),
 (10, 5, 1): (920, 0, 1056, 360), (10, 4, 2): (1728, 480, 2344, 2136), (10, 3, 3): (990, 664, 1790, 324), (9, 6, 1): (1016, 0, 1152, 216), (9, 5, 2): (368, 1140, 1644, 360),
 (9, 4, 3): (1136, 756, 2028, 360), (8, 7, 1): (910, 0, 1046, 216), (8, 6, 2): (1720, 448, 2304, 2128), (8, 5, 3): (920, 828, 1884, 320), (8, 4, 4): (1880, 288, 2304, 2136),
 (7, 7, 2): (338, 924, 1398, 146), (7, 6, 3): (936, 832, 1904, 216), (7, 5, 4): (1038, 768, 1942, 360), (6, 6, 4): (1890, 336, 2348, 2348), (6, 5, 5): (1012, 768, 1916, 360)}
best = {r: dict(n=0, tot=0, II=0, III=0, Np=0) for r in TEXT}
total = 0
for line in open('rows-random-21.out'):
    m = re.match(r"\s+\(([\d, ]+)\) multisets (\d+) \| largest met: beyond F_0 (\d+) \(row \d+\) II (\d+) \(\S+\) III (\d+) \(\d+\) N' (\d+)", line)
    if m:
        r = tuple(int(x) for x in m.group(1).replace(',', ' ').split()); b = best[r]
        b['n'] += int(m.group(2)); total += int(m.group(2))
        for k, g in (('tot', 3), ('II', 4), ('III', 5), ('Np', 6)): b[k] = max(b[k], int(m.group(g)))
for f in sorted(glob.glob('search-*.out') + glob.glob('seeded-*.out')):
    t = open(f).read()
    m = re.match(r"mode search seed \d+ row \(([\d, ]+)\) objective \S+: \d+ starts, (\d+) multisets", t)
    if not m: continue
    r = tuple(int(x) for x in m.group(1).replace(',', ' ').split()); b = best[r]
    b['n'] += int(m.group(2)); total += int(m.group(2))
    m2 = re.search(r"largest met: beyond F_0 (\d+), II (\d+), III (\d+), N' (\d+)", t)
    for k, g in (('tot', 1), ('II', 2), ('III', 3), ('Np', 4)): b[k] = max(b[k], int(m2.group(g)))
for line in open('designed.out'):
    m = re.match(r"\((\d+),(\d+),(\d+)\) \S+ :", line)
    if m: cur = tuple(int(x) for x in m.groups()); best[cur]['n'] += 1; total += 1
    m = re.search(r"beyond F_0 (\d+) \| N' (\d+) \| II (\d+) = .* \| III (\d+)", line)
    if m:
        b = best[cur]
        for k, g in (('tot', 1), ('Np', 2), ('II', 3), ('III', 4)): b[k] = max(b[k], int(m.group(g)))
print('multisets of sixteen elements counted exactly, all files together:', total)
print('row | multisets | largest beyond F_0 met by me / row of the text / largest met in the text | largest II met / column | largest III met / column | largest N\' met')
viol = 0
for r in TEXT:
    b = best[r]; t = TEXT[r]
    flag = ''
    if b['tot'] > t[2] or b['III'] > t[1] or (t[0] is not None and r != (12, 2, 2) and b['II'] > t[0]): flag = ' <-- ABOVE'; viol += 1
    print(r, '|', b['n'], '|', b['tot'], '/', t[2], '/', t[3], '|', b['II'], '/', t[0], '|', b['III'], '/', t[1], '|', b['Np'], flag)
print('rows with a value above the text (II of (12,2,2) is compared outside N\' in the runs themselves):', viol)
