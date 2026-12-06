"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  In several early years stretches of fourteen days are straight more
often at one place than on average.  Is it the same place in every year (the Julian day number modulo N)?  For
N = 7, 12, 13, 14, 15 and each year from 1475 to 1485: the share of straight stretches at each place; printed: the
best place and its share, and the shares summed over the eleven years by place.     usage: fourteen_look.py"""
import io
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
YS = list(range(1475, 1486)); V = {y: {jdn(y, m, d): v[0] for (m, d), v in load(y).items()} for y in YS}
for N in (7, 12, 13, 14, 15):
    tot = [[0, 0] for _ in range(N)]; line = []
    for y in YS:
        sh = []
        for e in range(N):
            n = lin = 0
            for a0 in sorted(j for j in V[y] if j % N == e):
                if not all(a0 + k in V[y] for k in range(N + 1)): continue
                Dd = V[y][a0 + N] - V[y][a0]; n += 1; lo, hi = 0.0, 1.0
                for j in range(1, N): c = V[y][a0 + j] - V[y][a0]; lo = max(lo, c - j * Dd / float(N)); hi = min(hi, c + 1 - j * Dd / float(N))
                lin += lo <= hi + 1e-9
            sh.append((lin, n)); tot[e][0] += lin; tot[e][1] += n
        b = max(range(N), key=lambda e: sh[e][0] / max(1, sh[e][1])); line.append('%d:%d(%d/%d)' % (y, b, sh[b][0], sh[b][1]))
    print('N=%d  best place by year: %s' % (N, ' '.join(line))); print('      summed over the years by place: ' + ' '.join('%d:%.2f' % (e, tot[e][0] / max(1, tot[e][1])) for e in range(N)))
