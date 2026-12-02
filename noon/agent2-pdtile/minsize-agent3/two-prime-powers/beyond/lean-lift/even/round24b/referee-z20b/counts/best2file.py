# best2file.py -- takes the multiset of the line "largest met ... on [..]" of a walk's output and writes (n, list) to a file
# usage: best2file.py WALKOUT N OUTFILE
import sys, re
txt = open(sys.argv[1]).read()
mm = re.search(r'largest met (\d+) \([a-zA-Z ]*the number\) on (\[[0-9, ]*\])', txt)
val = int(mm.group(1)); C = eval(mm.group(2))
open(sys.argv[3], 'w').write(repr((int(sys.argv[2]), C)) + '\n')
print('largest met %d on Z_%s: %s' % (val, sys.argv[2], C))
