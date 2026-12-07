"""made_up3.py OUTDIR [small] -- a made-up panel for score3.py: nine houses whose catalogs' prices are written by rule, so that every line of the
sheet can be worked by hand.  A made-up catalog is a text of "Pkt. Nc" repeated: 60 units at its main price and 40 at its second price unless said otherwise.
  A  5c to 1919, 10c from 1920, 15c from 1948                 (changes with the catalog of 1920; second step by 1949)
  B  5c to 1918, 10c from 1919                                  (changes in 1919; no second step)
  C  5c to 1935, 10c from 1936                                  (a late nickel house; no change in 1916 to 1926)
  E  5c to 1920, 10c 1921 to 1931, 5c 1932 to 1936, 10c after   (changes in 1921; comes back to 5 cents in the 1930s)
  F  as A, with no catalog in 1917, 1919 and 1921               (its change of 1920 is found from the catalog of 1918)
  G  10c in every year                                          (never a nickel house)
  H  as B, with a catalog in ten years only                     (not kept)
  I  six tries, no catalog with thirty units                    (dropped by the fetch)
  J..N  five houses as A, with 5c at 60 in 100 of the units before the change and 20 in 100 after it (a change at one stroke)
  O..S  five houses as A, with 5c at 60 in 100 before the change and 45 in 100 after it (a change by a small step)
  T  5c in every year                                           (a nickel house to the end)
With "small" the ten houses J to S are left out: seven houses are kept, and the lines that need ten houses or eight changes are VOID."""
import os, sys
SMALL = len(sys.argv) > 2 and sys.argv[2] == 'small'; O = sys.argv[1].rstrip('/') + '/'; os.makedirs(O + 'text', exist_ok=True); os.makedirs(O + 'panel', exist_ok=True); log = []
def cat(h, y, main, second, nmain=60, nsecond=40):
    i = 'made-%s-%d' % (h, y); t = ('Sweet Pea. Pkt. %dc; oz. 30c. ' % main) * nmain + ('Aster. Pkt. %dc; oz. 50c. ' % second) * nsecond; open(O + 'text/%s.txt' % i, 'w').write(t); log.append('%s\t%d\t%s\t200\t%d\t%d' % ('House ' + h, y, i, len(t), nmain + nsecond))
for y in range(1915, 1951):
    cat('A', y, 5 if y <= 1919 else 10 if y <= 1947 else 15, 10 if y <= 1919 else 5 if y <= 1947 else 10)
    cat('B', y, 5 if y <= 1918 else 10, 10 if y <= 1918 else 5)
    cat('C', y, 5 if y <= 1935 else 10, 10 if y <= 1935 else 5)
    cat('E', y, 5 if y <= 1920 or 1932 <= y <= 1936 else 10, 10 if y <= 1920 or 1932 <= y <= 1936 else 5)
    if y not in (1917, 1919, 1921): cat('F', y, 5 if y <= 1919 else 10 if y <= 1947 else 15, 10 if y <= 1919 else 5 if y <= 1947 else 10)
    cat('G', y, 10, 25)
    if y % 4 == 0 and y <= 1952 and len([l for l in log if l.startswith('House H')]) < 10: cat('H', y, 5 if y <= 1918 else 10, 10 if y <= 1918 else 5)
    for k in ('' if SMALL else 'JKLMNOPQRS'):
        if y <= 1919: cat(k, y, 5, 10, 60, 40)
        elif y <= 1947: cat(k, y, 10, 5, 80 if k in 'JKLMN' else 55, 20 if k in 'JKLMN' else 45)
        else: cat(k, y, 15, 10, 60, 40)
    cat('T', y, 5, 10)
for k in range(6): log.append('House I\t%d\tmade-I-%d\t200\t100\t3' % (1920 + k // 2, k)); open(O + 'text/made-I-%d.txt' % k, 'w').write('Apple trees. Rose. Pkt. 5c; Phlox. Pkt. 5c; Aster. Pkt. 10c. ')
open(O + 'panel/panel-log.tsv', 'w').write('\n'.join(log) + '\n'); print(len(log), 'lines of a made-up log')
