"""made_up2.py OUT.tsv -- a made-up table for score2.py whose answers can be worked by hand (written in the comments), to show that the
scorer reads its lines as the sheet words them.  Lines 5 and 7 are left without enough rows on purpose: they must come out VOID."""
import sys
rows = []
def add(group, issue, kind, age, n=1, head=None):
    for i in range(n): rows.append(('made-up', issue, '1', group, 'x', kind, head or ('-' if kind == 'V' else 'caps'), 'p', str(age), 'made-up words'))
add('ENG', '1852-11-12', 'V', 12, 16)                     # line 1: sixteen steamer's dates of 12 days: median 12, in 10..16: HELD
add('ENG', '1845-07-12', 'V', 16, 10); add('ENG', '1845-07-12', 'D', 16, 5)        # line 2: 1842-48 median 16; 1850-57 median 12 (the 16 above and no more); 16 - 12 = 4 >= 2: HELD
add('ENG', '1861-04-05', 'D', 12, 15, 'line')             # line 3: 1860-65 median 12; 12 - 12 = 0, not >= 1: FAILED
add('ENG', '1905-05-12', 'D', 1, 15, 'line'); add('ENG', '1905-05-12', 'D', 9, 5, 'line')      # line 4: 15 of 20 at most 2 days: 75 in 100, under 80: FAILED
                                                          # line 5: the blocks from 1871 have no rows but 1901-1905: VOID
add('SF', '1854-03-13', 'V', 25, 8)                       # line 6: eight of 25 days: median 25 >= 20: HELD
add('SF', '1866-05-05', 'D', 1, 7)                        # line 7: seven only: VOID
add('SF', '1861-04-05', 'D', 17, 8)                       # line 8: eight of 17 days: median 17, not in 8..16: FAILED
add('SF', '1861-11-05', 'D', 1, 30)                       #          (issues after mid-October 1861 do not count for line 8)
add('NO', '1845-07-12', 'D', 6, 8); add('NO', '1845-07-12', 'D', 31, 9)            # line 9: eight of 6 days (the nine of 31 days are over New Orleans's 30 and do not count): median 6: HELD
add('ENG', '1858-08-20', 'V', 3, 1); add('ENG', '1858-08-20', 'V', 30, 5); add('ENG', '1858-08-20', 'V', 10, 9)     # line 10: fifteen in 1858, the youngest 3 days: not over 3: FAILED
                                                          # line 11: steamer's dates 1842-1865: 16 + 10 + 15 = 41; from 7 to 25 days: 16 + 10 + 9 = 35: 85 in 100 >= 80: HELD
add('ENG', '1852-11-12', 'V', 70, 3); add('ENG', '1852-11-12', 'V', -3, 3)         # ages over 60 or under 0 count nowhere
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    f.write('paper\tissue\tpage\tgroup\tplace\tkind\thead\tshape\tage\twords\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print('%d made-up rows; worked by hand: lines 1, 2, 6, 9, 11 HELD; 3, 4, 8, 10 FAILED; 5, 7 VOID' % len(rows))
