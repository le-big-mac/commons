"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  Between two tenth days D minutes apart (k = D less ten times its whole
tenth), suppose day j was given the first day's place plus the whole part of (j D / 10 + t), with one t between 0
and 1 for the stretch: t = 1/2 is rounding to the nearest minute, t near 0 cuts every fraction off, t near 1 takes
every fraction up.  For each stretch of a year read whole: the range of t that gives the book's nine days between,
if there is one.  Printed for each year: how many stretches have such a t; and how the middles of the ranges fall
into fifths of the way from 0 to 1.     usage: theta_look.py YEAR ..."""
import sys, io
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
for Y in [int(a) for a in sys.argv[1:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; n = lin = 0; h = [0] * 5; trivial = 0
    for a0 in sorted(j for j in V if j % 10 == 4):
        if not all(a0 + k in V for k in range(11)): continue
        Dd = V[a0 + 10] - V[a0]; n += 1; lo, hi = 0.0, 1.0
        for j in range(1, 10): c = V[a0 + j] - V[a0]; lo = max(lo, c - j * Dd / 10.0); hi = min(hi, c + 1 - j * Dd / 10.0)
        if Dd % 10 == 0 and lo < hi: trivial += 1; lin += 1; continue          # all ten steps alike: any t does
        if lo < hi - 1e-9: lin += 1; h[min(4, int(5 * (lo + hi) / 2))] += 1
        elif abs(lo - hi) < 1e-9: lin += 1; h[min(4, int(5 * lo - 1e-9))] += 1
    print('%d: %2d stretches; one t fits in %2d (of which %d have all steps alike); the middles of t by fifths, from cutting off to taking up: %s' % (Y, n, lin, trivial, ' '.join('%2d' % x for x in h)))
