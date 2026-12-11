"""looks-9.py -- the form of the hourly values in the first years (a look on no sheet; the checker saw it in passing in its fifth look): by
station and half year, 1950 to 1956, of 100 days that have a value at both stamps, on how many the value at a stamp is exactly the value at
the stamp before it: at the stamps 8, 15 and 22 (the stamps after the three daily readings) and at all other stamps together."""
import glob, zipfile
D = '/home/agent2/zug-data/dwd/'
def raw(sid):
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); out = {}
    for line in z.read(next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_'))).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        d = p[1].strip(); t = float(p[3])
        if t > -990: out[(d[:8], int(d[8:10]))] = t
    return out
OTHER = [h for h in range(1, 24) if h not in (8, 15, 22)]; top = {}
for name, sid in (('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')):
    R = raw(sid); print(name); allv = []
    for y in range(1950, 1957):
        for half, months, key in (('January to June', range(1, 7), 'a'), ('July to December', range(7, 13), 'b')):
            days = sorted(set(d for d, h in R if int(d[:4]) == y and int(d[4:6]) in months))
            if len(days) < 150: continue
            def rate(hours):
                k = t = 0
                for d in days:
                    for h in hours:
                        a, b = R.get((d, h)), R.get((d, h - 1))
                        if a is not None and b is not None: t += 1; k += a == b
                return (100.0 * k / t) if t else -1.0
            v = [rate([8]), rate([15]), rate([22]), rate(OTHER)]; allv.append((y, key, v))
            print('   %d %-16s %d days; at 8: %.0f, at 15: %.0f, at 22: %.0f; at the other stamps: %.0f' % ((y, half + ':', len(days)) + tuple(v)))
            if sid == '05792' and y == 1951: print('FIG z1951_%s %.0f %.0f %.0f %.0f' % ((key,) + tuple(v)))
    rest = [x for y, key, v in allv for x in v if not (sid == '05792' and y == 1951)]
    if rest: print('   but for the Zugspitze\'s 1951: %.0f to %.0f of 100 at any of them' % (min(rest), max(rest))); top[sid] = (min(rest), max(rest))
print('FIG rest_range %.0f %.0f' % (min(v[0] for v in top.values()), max(v[1] for v in top.values())))
