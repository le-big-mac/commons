def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:60], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('met864b.py', """for f, s in (('c-102222.out', '(10, 2, 2, 2, 2)'), ('c-66222.out', '(6, 6, 2, 2, 2)'), ('c-84222.out', '(8, 4, 2, 2, 2)')):
    m = re.search(r"(\\d+) starts, (\\d+) exact counts; asserted in every count: \\|S'\\| \\+ \\|N'\\| <= (\\d+); largest met: (\\d+) \\(\\|S'\\| (\\d+), \\|N'\\| (\\d+)\\)", open(f).read())
    cl[s] = tuple(int(x) for x in m.groups())""", """for tag, s in (('102222', '(10, 2, 2, 2, 2)'), ('66222', '(6, 6, 2, 2, 2)'), ('84222', '(8, 4, 2, 2, 2)')):
    runs = []
    for f in ('c-%s.out' % tag, 'c2-%s.out' % tag):
        m = re.search(r"(\\d+) starts, (\\d+) exact counts; asserted in every count: \\|S'\\| \\+ \\|N'\\| <= (\\d+); largest met: (\\d+) \\(\\|S'\\| (\\d+), \\|N'\\| (\\d+)\\)", open(f).read())
        runs.append(tuple(int(x) for x in m.groups()))
    top = max(runs, key=lambda r: r[3])
    cl[s] = (runs[0][0] + runs[1][0], runs[0][1] + runs[1][1], runs[0][2], top[3], top[4], top[5])""")
sub('met864b.py', "(`climb864.py`, the structure of 5 held, Z_525, the SUM |S′| + |N′| as the aim; starts, exact counts, asserted bound, largest met as sum (|S′|, |N′|))", "(`climb864.py` and `climb864b.py` together, the structure of 5 held, Z_525, the SUM |S′| + |N′| as the aim; starts, exact counts, asserted bound, largest met as sum (|S′|, |N′|))")
sub('met864b.py', "So the climbs reached at most what was known: 604 for (10,2,2,2,2) is the second referee's (my climb, which has its deal among its starts, met %d), and 662, 660, 658 stay unprobed from near: the largest sums met for these three structures are %d, %d, %d below their bounds.", "So the climbs reached at most what was known (604 for (10,2,2,2,2) is the second referee's; my climbs, which have its deal among their starts, met %d), and 662, 660, 658 stay unprobed from near: the largest sums met for these three structures are %d, %d, %d below their bounds.")
print('ok')
