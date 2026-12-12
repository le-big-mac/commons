# rows.py BARS HIST R OUT.tsv : the table of widths of R-row Chomp from the two outputs of solveh.c.
# One line a width: lost positions, the bar's winning first bites ("row:t", t = what the bite leaves in the bitten row and below),
# the longest and the middle last row (the lower median: the value at rank (n+1)/2, rounded down), and the number with an empty last row.
import sys
bars, hist, R, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
B = 0; bite = {}
for l in open(bars):
    if l[0] == '#' or not l.strip(): continue
    head, _, rest = l.partition(':'); a, b, cnt = map(int, head.split())
    if a == R: bite[b] = sorted((int(w.split(',')[0]), int(w.split(',')[1]) - 1) for w in rest.split()); assert len(bite[b]) == cnt; B = max(B, b)
H = {}
for l in open(hist):
    rp, x, v, q = map(int, l.split())
    if rp == R: H.setdefault(x, {})[v] = q
with open(out, 'w') as f:
    f.write('a\tlost\tbites\tmax_last\tmed_last\twith_last0\n')
    for a in range(1, B + 1):
        h = H.get(a, {}); n = sum(h.values()); r = (n + 1) // 2; s = 0; med = -1
        for v in sorted(h):
            s += h[v]
            if s >= r: med = v; break
        f.write('%d\t%d\t%s\t%d\t%d\t%d\n' % (a, n, ' '.join('%d:%d' % x for x in bite.get(a, [])), max(h) if h else -1, med, h.get(0, 0)))
print('%d rows: %d widths, %d lost positions' % (R, B, sum(sum(h.values()) for h in H.values())))
