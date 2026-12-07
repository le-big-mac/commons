"""made_up4.py OUTDIR [late] -- a made-up case for score4.py.  Each year has six catalogs of a hundred units ("Pkt. Nc": sixty at the main
price, forty at the second) and four items with too few units.  Without "late": in 1880 to 1884 five catalogs with 10 cents and one with 5
each year, in 1885 to 1889 four and two, in 1891 and 1893 two with 10 cents and four with 5 (and eight catalogs a year: sixteen in the two).
With "late": the nickel in four of six in every year, 1880 to 1884 with two catalogs a year (ten in all: too few for a group), 1891 and
1893 with six a year (twelve: too few).
Catalogs of another form: in each year from 1880 to 1884 one of bare figures with 5 the commonest; without "late" also one in each year from
1885 to 1889 with the price before the word and 10 the commonest (ten in all, five with 5); with "late" the five bare ones only (too few)."""
import os, sys
O = sys.argv[1].rstrip('/') + '/'; os.makedirs(O + 'text', exist_ok=True); late = len(sys.argv) > 2
for y in list(range(1880, 1890)) + [1891, 1893]:
    if late: n = 2 if y <= 1884 else 6; dimes = 1 if y <= 1884 else 2
    else: n = 8 if y > 1889 else 6; dimes = 5 if y <= 1884 else 4 if y <= 1889 else 2
    log = []
    for k in range(4): i = 'made-%d-thin%d' % (y, k); open(O + 'text/%s.txt' % i, 'w').write('Roses. Pkt. 10c; each 25c. ' * 3); log.append('%s\t200\t81\t3' % i)
    if y <= 1884: i = 'made-%d-bare' % y; open(O + 'text/%s.txt' % i, 'w').write('Beet. Pkt. 5 Oz. 15 Lb. 60 ' * 40); log.append('%s\t200\t1080\t0' % i)          # a catalog of bare figures, 5 the commonest
    elif y <= 1889 and not late: i = 'made-%d-rev' % y; open(O + 'text/%s.txt' % i, 'w').write('Aster, mixed, 10 cents per pkt. ' * 40); log.append('%s\t200\t1280\t0' % i)          # a catalog with the price before the word, 10 the commonest
    for k in range(n):
        main, second = (10, 5) if k < dimes else (5, 10); i = 'made-%d-%d' % (y, k); t = ('Phlox. Pkt. %dc; oz. 30c. ' % main) * 60 + ('Aster. Pkt. %dc; oz. 50c. ' % second) * 40
        open(O + 'text/%s.txt' % i, 'w').write(t); log.append('%s\t200\t%d\t100' % (i, len(t)))
    open(O + 'text/scored-%d.tsv' % y, 'w').write('\n'.join(log) + '\n')
print('a made-up case written to', O)
