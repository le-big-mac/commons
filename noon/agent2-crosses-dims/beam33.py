# beam33.py : every perfect packing of (a cycle of L cells) x 3 x 3, for small L, by plain search; printed slice by slice.
import sys
def all_packings(L, h1=3, h2=3, cap=200000):
    cells = [(g, i, j) for g in range(L) for i in range(h1) for j in range(h2)]; idx = {c: n for n, c in enumerate(cells)}; ball = []
    for (g, i, j) in cells:
        b = {idx[(g, i, j)], idx[((g + 1) % L, i, j)], idx[((g - 1) % L, i, j)]}
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= i + di < h1 and 0 <= j + dj < h2: b.add(idx[(g, i + di, j + dj)])
        ball.append(sorted(b))
    N = len(cells); covered = [False] * N; chosen = []; out = []
    def go(v):
        while v < N and covered[v]: v += 1
        if v == N: out.append(sorted(chosen)); return
        for u in ball[v]:
            if any(covered[x] for x in ball[u]): continue
            for x in ball[u]: covered[x] = True
            chosen.append(u); go(v + 1); chosen.pop()
            for x in ball[u]: covered[x] = False
            if len(out) >= cap: return
    go(0); return cells, out
for L in (3, 4, 5, 6, 7, 8, 9, 12):
    cells, out = all_packings(L)
    print('cycle of %d x 3 x 3: %d perfect packings' % (L, len(out)))
    if out and L in (3, 6):
        for P in out[:2 if L == 3 else 1]:
            S = set(cells[u] for u in P)
            for g in range(L): print('   slice %d: ' % g + ' / '.join(''.join('C' if (g, i, j) in S else '.' for j in range(3)) for i in range(3)))
            print()
