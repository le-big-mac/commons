"""agent3, 7 Dec 2026 (night).  A successor's addition to after_50_counts.py (which has run and stays as it is).
Its "looser count" was my own writing of "one height, any height" and came out lower than the referee's figures
for 1495 and 1506.  The fold's own count is the one of sun-early/after17.py: a stretch is straight if ONE height
has room, or if every fraction is counted up, a whole share too, or every fraction is thrown away, a whole share
too (the dealing table's two habits).  Here that program's own function is run (its text is taken from the file)
on the same stretches as the picture's count (within a half-year; those whose advance is a whole number of tens
left out), for 1495 and 1506; and, as the fold counts, over the whole year with every stretch that begins in it.
usage: after_50_counts_b.py OUT.json"""
import sys, io, re, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); AL, jdn, radix = g['AL'], g['jdn'], g['radix']; out = {}
t17 = io.open('/home/agent3/regio-year/sun-early/after17.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(a0, N=10\):.*?(?=^\n\nBY = )', t17); assert m; ns = {'V': AL}; exec(m.group(0), ns); kind = ns['kind']
def rows(lo, hi, hollow_too):
    w = [0] * 10; c = [0] * 10
    for s in range(lo, hi - 9):
        if not all(s + q in AL for q in range(11)): continue
        if (AL[s + 10] - AL[s]) % 10 == 0 and not hollow_too: continue
        k = kind(s); c[s % 10] += 1; w[s % 10] += k in ('room', 'up', 'away')
    return w, c
for Y in (1495, 1506):
    d0 = int(math.floor(radix(Y)[0] + 0.5)); R = {}
    for half, lo, hi in (('a', jdn(Y, 1, 1), d0), ('b', d0, jdn(Y + 1, 1, 1))):
        w, c = rows(lo, hi, False); best = max(range(10), key=lambda p: (w[p] / float(c[p]) if p != 4 and c[p] else -1)); R[half] = {'whole': w, 'counted': c, 'best other row': best}
        print('%d%s, the fold\'s count on the picture\'s stretches: %s; the best row other than the one numbered 4: row %d with %d of %d' % (Y, half, ' '.join('%d:%d/%d' % (p, w[p], c[p]) for p in range(10)), best, w[best], c[best]))
    w, c = rows(jdn(Y, 1, 1), jdn(Y + 1, 1, 1) + 10, True); R['year, every stretch that begins in it'] = {'whole': w, 'counted': c}
    print('%d, the fold\'s count over the year, every stretch that begins in it: %s' % (Y, ' '.join('%d:%d/%d' % (p, w[p], c[p]) for p in range(10)))); out[str(Y)] = R
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 50 COUNTS B DONE')
