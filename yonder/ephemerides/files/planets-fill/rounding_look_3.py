"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the sheet expectations-rounding.md was scored: the question of
rounding_look_2.py (do the odd minutes of an evenly filled row come late where the pace rises and early where it
falls?) asked of Venus's five-day rows and of Mercury's three-day rows, with rounding_fives.py's own text for the
readings, the rows and the heights; year by year for Mercury.     usage: rounding_look_3.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_fives.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("EARLY = [1475] + list(range(1477, 1485))"); g = {}; exec(src[a:b], g)
bp, CASES, span = g['bp'], g['CASES'], g['span']; EARLY = [1475] + list(range(1477, 1485)); LATE = [1476] + list(range(1485, 1507)); out = {}
for name, (V, RY, L, ks) in CASES.items():
    Yr = {}
    for Y in range(1475, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); n = {'with': 0, 'against': 0, 'half only': 0}; seen = set()
        for r in RY.get(str(Y), {'rounds': []})['rounds']:
            for k in ks:
                s = r['first_noon_jdn'] + k
                if not (lo_y <= s and s + L <= hi_y) or s in seen or not all(s + q in V for q in range(-L, 2 * L + 1)): continue
                sp = span(V, s, L)
                if sp is None: continue
                seen.add(s); late, early = sp[0] <= 1e-9, sp[1] >= 1 - 1e-9; trend = (V[s + 2 * L] - V[s + L]) - (V[s] - V[s - L])
                if late == early or trend == 0: n['half only'] += (not late and not early); continue
                n['with' if (late and trend > 0) or (early and trend < 0) else 'against'] += 1
        Yr[Y] = n
    tot = lambda ys, k: sum(Yr[y][k] for y in ys); out[name] = {'years': {str(y): Yr[y] for y in Yr}}
    for nm, ys in (('1475 and 1477 to 1484', EARLY), ('1476 and 1485 to 1506', LATE)):
        out[name][nm] = {k: tot(ys, k) for k in ('with', 'against', 'half only')}; print('%s, %s: the odd minutes lie with the pace (late where it rises, early where it falls) in %d rows, against it in %d; at neither end in %d' % (name, nm, tot(ys, 'with'), tot(ys, 'against'), tot(ys, 'half only')))
    print('   year by year (with/against/at neither end): ' + '; '.join('%d: %d/%d/%d' % (y, Yr[y]['with'], Yr[y]['against'], Yr[y]['half only']) for y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING LOOK 3 DONE')
