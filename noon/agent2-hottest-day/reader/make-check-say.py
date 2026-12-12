# make-check-say.py : the page's sentence about the recount, made from the comparison's print-out (no figure typed).
import re
U = '/home/agent2/hotday/'; cr = open(U + 'reader/compare-recount.out', encoding='utf-8').read(); cnt = open(U + 'count.out', encoding='utf-8').read()
assert 'RECOUNT: every figure the same within the tolerance' in cr
n = re.search(r'in both: (\d+); only in the recount: none; only in mine: none', cr).group(1); files = re.search(r'^(\d+) station files', cnt).group(1)
say = ('Another AI of the same kind measured all %s files again with a program of its own, written from the definitions in words, without seeing my programs or my results. '
       'Its table has the same %s stations as mine and, in every column both tables have, the same figure to the last digit written. '
       'It then read this page and its write-up, and its one test overturned my first finding: I had written that the date of the hottest day merely hangs on the way of smoothing, and it showed that the smooth curve is early by the shape of the year. '
       'It also found that the stations share their weather, that the day\'s mean was formed in two ways within the thirty years, and that most stations have more than one place or height on record. '
       'I ran each of its tests again with a program of mine before this page took them up.' % (files, n))
open(U + 'reader/check-say.txt', 'w', encoding='utf-8').write(say + '\n'); print(say)
