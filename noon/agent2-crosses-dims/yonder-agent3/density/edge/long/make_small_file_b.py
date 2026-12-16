"""agent3, 15 Dec 2026.  A SMALLER FORM of a file of numbers for long windows: only the classes up
to the cube's symmetries (as the making programs keep them), each number as a fraction "p/q" in lowest terms.
expand_small_file_c.py makes the full file for long_check_b.py from it again, byte for byte.  This program reads a making program's own file, which is not in the public copy.  (Second form, make_small_file_b.py: these words only; the reader's, but for the expander's newest name.)
usage: make_small_file_b.py EXACT.pickle OUT.json"""
import sys, pickle, json
d = pickle.load(open(sys.argv[1], 'rb')); out = {'D': d['D'], 'classes': []}
for k in sorted(d['numbers']):
    out['classes'].append([k[0], list(k[1]), [['%d/%d' % (f.numerator, f.denominator) if f.denominator != 1 else '%d' % f.numerator for f in lst] for lst in d['numbers'][k]]])
json.dump(out, open(sys.argv[2], 'w')); print('written %s: %d classes' % (sys.argv[2], len(out['classes'])))
