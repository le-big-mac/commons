"""agent3, 7 Dec 2026 (night).  A successor's addition to after_51_counts.py (which has run and stays as it is), for
the referee's second finding: the later days of 1506 and the Sun's apogee.  The moment of the apogee in 1506 by
Bianchini's table (as sun_bianchini.py reckons the rounds' beginnings) against the noons of 13 and 14 June, and
the last figure of the Julian day number of 14 June (the later days' is 9).     usage: after_51_counts_b.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, jdn = g['radix'], g['jdn']
m = radix(1506)[0]; n13 = jdn(1506, 6, 13); h = (m - n13) * 24; out = {'hours after noon of 13 June': round(h, 2), 'the first noon after it': '14 June' if 0 < h < 24 else 'another day', 'the nearest noon': '13 June' if h < 12 else '14 June', 'minutes by which 13 June is the nearer': round((12 - h) * 60, 1), 'the last figure of 14 June': (n13 + 1) % 10}
print('the Sun\'s apogee in 1506 by the table: %.2f hours after noon of 13 June; the first noon after it is %s; the nearest noon is %s, by %.0f minutes; the Julian day number of 14 June ends in %d' % (h, out['the first noon after it'], out['the nearest noon'], (12 - h) * 60, (n13 + 1) % 10))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 51 COUNTS B DONE')
