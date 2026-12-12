# five.py DUMP-ON-STDIN B LEVELS4.tsv HIST-OUT : five-row Chomp from the dump of solve.c ("P x c0 c1 c2 c3": first row x, lower rows c0..c3).
# One line a width: lost positions, the bar's winning first bites (row and t), the longest and the middle fifth row; and the
# positions with an empty fifth row held against the four-row table.
import sys
B = int(sys.argv[1]); L4 = {}
rows = open(sys.argv[2]).read().split('\n'); head = rows[0].split('\t')
for r in rows[1:]:
    if r: f = r.split('\t'); L4[int(f[0])] = int(f[1])
hist = [[0] * (B + 1) for _ in range(B + 1)]; cnt = [0] * (B + 1); e0 = [0] * (B + 1); bite = [[] for _ in range(B + 1)]
for line in sys.stdin:
    if line[0] != 'P': continue
    _, x, b, c, d, e = line.split(); x = int(x); b = int(b); c = int(c); d = int(d); e = int(e)
    cnt[x] += 1; hist[x][e] += 1; e0[x] += e == 0
    if b == c == d == e and b < x: bite[x].append((2, b))
    elif b == x and c == d == e and c < x: bite[x].append((3, c))
    elif b == c == x and d == e and d < x: bite[x].append((4, d))
    elif b == c == d == x and e < x: bite[x].append((5, e))
print('a\tlost\tbites\tmax_e\tmed_e\twith_e0\tfour_row_lost')
bad = 0
for a in range(1, B + 1):
    n = cnt[a]; r = (n + 1) // 2; s = 0; med = -1
    for v in range(a + 1):
        s += hist[a][v]
        if s >= r and med < 0: med = v
    mx = max((v for v in range(a + 1) if hist[a][v]), default=-1); bad += e0[a] != L4.get(a, -1)
    print('%d\t%d\t%s\t%d\t%d\t%d\t%d' % (a, n, ' '.join('%d:%d' % b for b in sorted(bite[a])), mx, med, e0[a], L4.get(a, -1)))
with open(sys.argv[3], 'w') as fh:
    for a in range(1, B + 1):
        for v in range(a + 1):
            if hist[a][v]: fh.write('%d\t%d\t%d\n' % (a, v, hist[a][v]))
print('# widths at which the positions with an empty fifth row are not the four-row table\'s number: %d of %d' % (bad, B), file=sys.stderr)
