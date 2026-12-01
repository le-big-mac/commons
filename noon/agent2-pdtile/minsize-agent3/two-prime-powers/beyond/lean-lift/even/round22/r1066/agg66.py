"""R1066: one table from the outputs of `t_l10.py ten` (files given as arguments): for each 3-split the number of
multisets and the largest values met over all the runs, beside the numbers of Lemma L10."""
import sys, re
L10 = {'(9, 1)': (0, 0, 0), '(8, 2)': (16, 140, 156), '(7, 3)': (36, 0, 56), '(6, 4)': (12, 120, 132), '(5, 5)': (32, 4, 64), '(8, 1, 1)': (26, 110, 0),
       '(7, 2, 1)': (0, 110, 0), '(6, 3, 1)': (24, 110, 0), '(5, 4, 1)': (20, 110, 0), '(6, 2, 2)': (38, 110, 88), '(5, 3, 2)': (28, 110, 32), '(4, 4, 2)': (32, 110, 72), '(4, 3, 3)': (36, 110, 24)}
agg = {}; total = 0
pat = re.compile(r"3-split (\([0-9, ]+\)): (\d+) multisets; largest \|O\*\| (\d+) \(bound (\d+)\), largest \|II\| (\d+), largest number at a level above (\d+), largest \|N'\| (\d+)")
for f in sys.argv[1:]:
    for line in open(f):
        m = pat.search(line)
        if m:
            k = m.group(1); v = [int(m.group(i)) for i in (2, 3, 5, 6, 7)]
            a = agg.setdefault(k, [0, 0, 0, 0, 0]); a[0] += v[0]
            for i in range(1, 5): a[i] = max(a[i], v[i])
print('3-split   | multisets | largest |O*| met (Lemma L10: o*) | largest alpha(j_X) met (a_II) | largest alpha(v), v > j_X, met (m_X) | largest |N\'| met')
for k in L10:
    if k in agg:
        a = agg[k]; o, aII, mX = L10[k]; total += a[0]
        print('%-9s | %9d | %2d (%2d)%s | %3d (%3d)%s | %3d (%3d)%s | %d' % (k, a[0], a[1], o, ' MET' if a[1] == o else '', a[2], aII, ' MET' if a[2] == aII else '', a[3], mX, ' MET' if a[3] == mX else '', a[4]))
        assert a[1] <= o and a[2] <= aII and a[3] <= mX
print('%d multisets with a split level in %d runs; every value at most the number of Lemma L10 (asserted here again)' % (total, len(sys.argv) - 1))
