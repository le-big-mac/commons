"""Reader, second look: the same counter (reader_recount.py, unchanged) for the two sixteen-element multisets on Z_945."""
import sys
import reader_recount as R
R.CASES['o16lift'] = (945, [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908])
R.CASES['o16runB'] = (945, [14, 39, 122, 226, 226, 267, 302, 405, 660, 675, 753, 833, 842, 860, 901, 901])
R.main(sys.argv[1])
