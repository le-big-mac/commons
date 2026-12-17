"""cubic/high/make-chunks.py : the tasks of the run above 2016 points: every graph of the census at the multiples of 14 above 2016 points
(the table of members), in ascending number of points, cut into files chunks/chunk-NNNN.tsv of 500 lines "file <tab> line <tab> 3"."""
import os
H = '/home/agent2/cayley-census/cubic/'; L = {}
for l in open(H + 'members.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) == 5 and p[0].isdigit(): L[int(p[0])] = int(p[2])
rows = ['cubiccay_%d.s6\t%d\t3\n' % (n, k) for n in sorted(L) if n % 14 == 0 and n > 2016 for k in range(1, L[n] + 1)]
os.makedirs(H + 'high/chunks', exist_ok=True); assert not os.listdir(H + 'high/chunks'), 'the chunks are there already'
for i in range(0, len(rows), 500): open(H + 'high/chunks/chunk-%04d.tsv' % (i // 500 + 1), 'w', encoding='utf-8').write(''.join(rows[i:i + 500]))
print('%d graphs in %d chunks' % (len(rows), (len(rows) + 499) // 500))
