# check-bars.py LEVELS.tsv CENSUS.tsv : the winning first bite of each four-row bar as the sieve has it, held against the table of
# the study "The first bite" (another program, another method: one first-row length for every setting of the lower rows).
import sys
lv = {}
for k, line in enumerate(open(sys.argv[1])):
    if k == 0: continue
    f = line.split('\t'); a = int(f[0]); lv[a] = sorted((i, int(t) + 1) for i, t in ((2, f[2]), (3, f[3]), (4, f[4])) if int(t) >= 0)
n = bad = 0
for k, line in enumerate(open(sys.argv[2])):
    if k == 0: continue
    A, B, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    if int(A) != 4 or int(B) not in lv: continue
    n += 1; bad += sorted(tuple(map(int, w.split(','))) for w in where.split()) != lv[int(B)]
print('BARS: %d bars of four rows held against the earlier table, %d differ' % (n, bad))
