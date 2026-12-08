"""agent3, 8 Dec 2026 (after midnight).  The successor of sun_rows_picture.py (which has run and stays as it is) for
the picture of two years.  That program counted a stretch of 1492 as on the straight line if the fraction is cut
off on all nine days or raised on all nine.  The book's table of dealing (sun-table/deal_table.py; read off the
years 1493 and 1498) does a little more: when the odd part of a stretch's advance is even, it raises or cuts a
whole share at the fifth day too.  By my plainer rule 385 of the 617 stretches of the later years' row are whole,
by the table 553 (ramp/rule_vs_deal_look.py).  Here 1492 is counted by the table itself: a square is 1 if the
nine days between are exactly what the table deals for the stretch's advance (either of its two patterns).  1477
as before (to the nearest minute, an exact half cut off).  The same output as the first program's, with the
counts for each row before and from the June day, and for 1492 the filled squares outside its row.
usage: sun_rows_picture_2.py OUT.json"""
import sys, io, json, math, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; out = {}; OLD = json.load(open(D + 'sun-rows-picture.json'))
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
def st(s, way):
    k = state(s, 'nearest')
    if k in '?e' or way == 'nearest': return k
    steps = [AL[s + q + 1] - AL[s + q] for q in range(10)]; Dd = sum(steps); cs = [sum(steps[:q + 1]) for q in range(9)]
    return '1' if any(all(sum(dt.deal(Dd, w)[:q + 1]) == cs[q] for q in range(9)) for w in (True, False)) else '0'
for Y in (1477, 1492):
    way = 'nearest' if Y < 1485 else 'the table of dealing'; j1 = jdn(Y, 1, 1); last = jdn(Y, 12, 31); d0 = int(math.floor(radix(Y)[0] + 0.5)); rows = {}; first = {}; counts = {}
    for fig in range(10):
        S = [s for s in range(j1, last - 9) if s % 10 == fig]; ss = [st(s, way) for s in S]; assert '?' not in ss, (Y, fig)
        rows[str(fig)] = ''.join(ss); first[str(fig)] = S[0] - j1 + 1
        A = [x for x, s in zip(ss, S) if s + 10 <= d0]; B = [x for x, s in zip(ss, S) if s >= d0]
        counts[str(fig)] = {'to June': [A.count('1'), A.count('1') + A.count('0')], 'from June': [B.count('1'), B.count('1') + B.count('0')], 'year': [ss.count('1'), ss.count('1') + ss.count('0')]}
    out[str(Y)] = {'way': way, 'june': d0 - j1 + 1, 'june_figure': d0 % 10, 'first': first, 'rows': rows, 'counts': counts}; o = OLD[str(Y)]; assert o['first'] == first and o['june'] == d0 - j1 + 1 and all(len(o['rows'][k]) == len(rows[k]) and all((x == 'e') == (y == 'e') for x, y in zip(o['rows'][k], rows[k])) for k in rows)
    if Y == 1477: assert o['rows'] == rows          # 1477 is counted as before
    print('%d (%s; its June day is day %d of the year, last figure %d):' % (Y, way, d0 - j1 + 1, d0 % 10))
    for fig in range(10): print('   %d: %s   to June %d of %d, from June %d of %d%s' % (fig, rows[str(fig)], counts[str(fig)]['to June'][0], counts[str(fig)]['to June'][1], counts[str(fig)]['from June'][0], counts[str(fig)]['from June'][1], '' if Y == 1477 else '   (by the first program: %d of %d in the year)' % tuple(o['counts'][str(fig)]['year'])))
c = out['1492']['counts']; oth = [c[str(r)]['year'][0] for r in range(10) if r != 4]; out['1492 outside its row'] = {'the nine other rows': oth, 'their sum': sum(oth), 'the most in another': max(oth), 'rows with none': oth.count(0)}
print('1492: the row numbered 4 has %d of %d; the nine other rows %s, %d between them, %d at most' % (c['4']['year'][0], c['4']['year'][1], oth, sum(oth), max(oth)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN ROWS PICTURE 2 DONE')
