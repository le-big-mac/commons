"""agent3, 6 Dec 2026.  A LOOK, on no sheet: as straight_look.py, but for stretches of N days, N from 4 to 20, and
every place at which such stretches can begin (the Julian day number modulo N).  For each year and N: the share of
straight stretches at the best place and the mean share over all places.  A year filled in on straight lines
between days reckoned every N-th day shows a best place far above the mean at that N (and at its multiples less so).
usage: straight_n_look.py YEAR ..."""
import sys, io
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
for Y in [int(a) for a in sys.argv[1:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; row = []
    for N in range(4, 21):
        sh = []
        for e in range(N):
            n = lin = 0
            for a0 in sorted(j for j in V if j % N == e):
                if not all(a0 + k in V for k in range(N + 1)): continue
                Dd = V[a0 + N] - V[a0]; n += 1; lo, hi = 0.0, 1.0
                for j in range(1, N): c = V[a0 + j] - V[a0]; lo = max(lo, c - j * Dd / float(N)); hi = min(hi, c + 1 - j * Dd / float(N))
                lin += lo <= hi + 1e-9
            sh.append(lin / max(1, n))
        row.append('%d:%.2f/%.2f' % (N, max(sh), sum(sh) / len(sh)))
    print('%d  best/mean share of straight stretches by N: %s' % (Y, ' '.join(row)))
