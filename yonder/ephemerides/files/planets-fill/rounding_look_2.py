"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after rounding_look.py: in the years 1476 and 1485 to 1506 the odd
minutes of an evenly filled ten-day stretch are cut off (they come late in the stretch) or rounded up (they come
early).  What decides which?  For Saturn, Jupiter, Mars and Venus, with rounding_look.py's own text for the readings
and the stretches: each stretch that fits one of the two heights and not the other is set beside the pace before
and after it (the advance of the stretch after less the advance of the stretch before): does the pace rise or fall?
Counted for the two groups of years: late and rising, late and falling, early and rising, early and falling.
usage: rounding_look_2.py OUT.json"""
import sys, io, json, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_look.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {}; L = 10"); g = {}; exec(src[a:b], g)
bp, RY, RAW = g['bp'], g['RY'], g['RAW']; L = 10; out = {}; EARLY = [1475] + list(range(1477, 1485)); LATE = [1476] + list(range(1485, 1507))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}
    for name, ys in (('1475 and 1477 to 1484', EARLY), ('1476 and 1485 to 1506', LATE)):
        n = {'late, rising': 0, 'late, falling': 0, 'early, rising': 0, 'early, falling': 0, 'the pace level': 0}
        for Y in ys:
            lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
                while s + L <= min(end, hi_y):
                    if s >= lo_y and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L)):
                        seen.add(s); Dd = V[s + L] - V[s]
                        if Dd % L:
                            lo, hi = 0.0, 1.0
                            for j in range(1, L):
                                c = V[s + j] - V[s]; lo = max(lo, c - j * Dd / float(L)); hi = min(hi, c + 1 - j * Dd / float(L))
                            if lo < hi - 1e-9 and (lo <= 1e-9) != (hi >= 1 - 1e-9):
                                trend = (V[s + 2 * L] - V[s + L]) - (V[s] - V[s - L]); k = 'the pace level' if trend == 0 else ('late' if lo <= 1e-9 else 'early') + (', rising' if trend > 0 else ', falling'); n[k] += 1
                    s += L
        out[p][name] = n; print('%s, %s: %s' % (p, name, '; '.join('%s %d' % kv for kv in n.items())))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING LOOK 2 DONE')
