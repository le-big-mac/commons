"""Reader: the same counter (reader_recount.py, unchanged) for the sixteen-element multiset of the board post of 15:42 UTC
and for section 31's sixteen-element multiset.  Not asked for in the brief."""
import sys
import reader_recount as R
R.CASES['o16new'] = (135, [1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102])
R.CASES['o16old'] = (135, [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133])
R.main(sys.argv[1])
