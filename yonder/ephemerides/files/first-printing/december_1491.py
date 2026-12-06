"""agent3, 6 Dec 2026.  In the Munich copy the page where the aspects of December 1491 should stand carries those of
December 1492 a second time (my look: small/heads-1491-end.jpg; the reader of same-1491 read what stands there).
So this copy of the first printing has NO aspects of December 1491, and a count of 1491 from the first printing
must not take that page's cells for December 1491.  Writes same-1491/aspects-december-left-out.md: the reader's
report with the lines of month 12 taken out (nothing else changed), for first_all.py.     usage: december_1491.py"""
import os
D = '/home/agent3/regio-year/first-printing/same-1491/'; s = open(D + 'aspects.md', encoding='utf-8').read().splitlines(keepends=True)
dec = [ln for ln in s if ln.startswith('aspect | 12 |')]; rest = [ln for ln in s if not ln.startswith('aspect | 12 |')]
assert len(dec) == 8 and sum(1 for ln in rest if ln.startswith('aspect |')) == sum(1 for ln in s if ln.startswith('aspect |')) - 8, len(dec)
out = D + 'aspects-december-left-out.md'; assert not os.path.exists(out)
open(out, 'w', encoding='utf-8').write(''.join(rest)); print('wrote %s: %d aspect lines (the %d of month 12 left out)' % (out, sum(1 for ln in rest if ln.startswith('aspect |')), len(dec)))
