"""made_up.py OUT.tsv -- a made-up table of datelines whose lines can be worked by reading how it is made, to try the scorer before any real
dateline of the three groups has been read.  Every row stands in capitals with shape p unless said."""
import sys
rows = []
def add(g, year, age, n, head='caps', shape='p', mmdd='06-15'):
    for k in range(n): rows.append(('made-up', '%d-%s' % (year, mmdd), 1, g, g, head, shape, age, 'made up'))
add('ENG', 1845, 17, 16)                       # E1 (1842-1848): sixteen of 17 days                      -> median 17
add('ENG', 1853, 12, 20); add('ENG', 1853, 30, 4, head='mid')   # E2 (1850-1857): twenty of 12; four of 30 standing mid-line do NOT count -> median 12
add('ENG', 1862, 11, 15); add('ENG', 1862, 75, 3)   # E3 (1860-1865): fifteen of 11; three of 75 are past 60 and do not count -> median 11
add('ENG', 1858, 12, 14); add('ENG', 1858, 2, 1)    # 1858: fourteen of 12 and one of 2 days                -> the youngest is 2
add('ENG', 1866, 12, 6); add('ENG', 1866, 1, 4)     # 1866: six of 12, four of 1: ten in all, four in ten young: not over half
add('ENG', 1868, 1, 12); add('ENG', 1868, 12, 8)    # E4 (1867-1870) and the year 1868: twelve of 1, eight of 12 -> 60 in 100 young; 40 in 100 are 8 or more
for y in range(1871, 1915, 5): add('ENG', y, 1, 12); add('ENG', y, 11, 4 if y != 1886 else 14)   # each block: twelve of 1 and four of 11 -> median 1; but 1886-1890: twelve of 1, fourteen of 11 -> median 11
add('ENG', 1853, -5, 2)                        # two dated five days AFTER their issue
add('SF', 1855, 25, 9); add('SF', 1865, 2, 9); add('SF', 1861, 12, 8, mmdd='03-05'); add('SF', 1861, 1, 5, mmdd='11-20')   # nine of 25; nine of 2; eight of 12 in March 1861; five of 1 in November 1861 (outside the span of line 11)
add('NO', 1845, 8, 9); add('NO', 1848, 1, 3); add('NO', 1848, 9, 3); add('NO', 1849, 1, 4); add('NO', 1849, 9, 2); add('NO', 1855, 1, 7)   # nine of 8; 1848: three and three (not over half); 1849: four young of six; 1855: seven of 1 (one short of eight)
open(sys.argv[1], 'w', encoding='utf-8').write('paper\tissue\tpage\tgroup\tplace\thead\tshape\tage\twords\n' + ''.join('%s\t%s\t%d\t%s\t%s\t%s\t%s\t%d\t%s\n' % r for r in rows))
print('''WORKED by reading how the made-up table is made:
  line 1: England 1850-1857: twenty of 12 days (the four that stand mid-line do not count): median 12, from 10 to 16. HELD
  line 2: 1842-1848 median 17, less 12 is 5, at least 2. HELD
  line 3: 1860-1865: fifteen of 11 (the three of 75 are past 60): 12 less 11 is 1, at least 1. HELD
  line 4: 1867-1870: twelve of 1 and eight of 12: 60 in 100 at most 2 days old, over half. HELD
  line 5: the same twenty: 40 in 100 are 8 or more, at least a tenth. HELD
  line 6: 1900-1914 is the blocks begun 1901, 1906, 1911: thirty-six of 1 and twelve of 11: 75 in 100 young, under 80. FAILED
  line 7: the block 1886-1890 has twelve of 1 and fourteen of 11: its median is 11, not 1. FAILED
  line 8: 1866 has four young in ten (not over half); no year before has any; 1868 has twelve in twenty (over half): the first such year is 1868, not 1866 or 1867. FAILED
  line 9: San Francisco 1850-1859: nine of 25: median 25, at least 20. HELD
  line 10: San Francisco 1862-1869: nine of 2: median 2, at most 3. HELD
  line 11: issues of May 1860 to mid-October 1861: eight of 12 (the five of November 1861 are outside): median 12, from 8 to 16. HELD
  line 12: New Orleans 1842-1847: nine of 8: median 8, at least 6. HELD
  line 13: New Orleans 1850-1859: seven datelines, one short of eight. VOID
  line 14: 1848 has three young of six (not over half), 1849 four of six: the first such year is 1849. HELD
  line 15: England, ages 0 to 60, in capitals: 16 + 20 + 15 + 15 + 10 + 20 + (8 blocks of 16 and one of 26 = 154) = 250, under 1,500. FAILED
  line 16: England aged 0 to 14: all 250 but the sixteen of 17 days = 234; two dated after their issue: 0.9 in 100, under 5. HELD
  line 17: England 1858: the youngest is 2 days old, not over 3. FAILED
  line 18: 1880-1889 is the blocks begun 1881 and 1886: twenty-four of 1 and eighteen of 11: 43 in 100 are 7 or more, at least 5. HELD
  so: 17 scored, 12 held, 5 failed, 1 void
''')
