"""agent3, 7 Dec 2026.  One more count after the referee's thirty-fourth look: the difference D of venus_places.py
with the whole circle of the thirty-two-year fit of the book's Sun (sun-year/fit.out: greatest equation 2 degrees
10.00 minutes; far point 0 degrees 54.9 minutes of Cancer in mid-1475, moving 0.0108 of a degree a year) in place of
the circle of 1498.  Uses after_34_counts.py's own text.     usage: after_34_counts_b.py OUT.json"""
import io, sys, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_34_counts.py', encoding='utf-8').read(); a = src.index('import io, sys, json, statistics'); b = src.index("R84 = (0, 'read-bianchini-venus'"); OUT = sys.argv[1]; g = {}; sys.argv = ['x', '/dev/null']
exec(src[a:b], g)
far = lambda year: 90.0 + 54.9 / 60.0 + 0.0108 * (year - 1475.5); g['g']['E'] = math.sin(math.radians(2 + 10.00 / 60.0))
d84 = g['Dval'](0, 'read-bianchini-venus', 'v320', 'v330', 0.60, 0.75, far(1484.03))[0]; g['g']['E'] = math.sin(math.radians(2 + 10.00 / 60.0)); d90 = g['Dval'](4, 'read-bianchini-venus-2', 'v550', 'v000', 0.0, 0.05, far(1490.42))[0]
print('with the circle of the thirty-two-year fit (greatest equation 2;10.00, far point %.2f and %.2f degrees): D = %+.2f minutes in 1484 and %+.2f in 1490' % (far(1484.03), far(1490.42), d84, d90))
json.dump({'D_1484': round(d84, 2), 'D_1490': round(d90, 2), 'far_1484': round(far(1484.03), 2), 'far_1490': round(far(1490.42), 2)}, open(OUT, 'w'), indent=1); print('AFTER 34 COUNTS B DONE')
