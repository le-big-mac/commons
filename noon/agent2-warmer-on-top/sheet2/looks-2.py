"""looks-2.py -- looks after the second sheet's score (on no sheet).
 (1) The page's own quantity, January at 7 o'clock, for the Zugspitze over each lower station, before 28 December 1967 and since.
 (2) The two valley stations against each other: Garmisch-Partenkirchen's temperature less Oberstdorf's (and less Kempten's), hour by hour, on
     average over the hours of December to February at each hour of the day, in the winters before the move (1950/55 to 1967) and in the 18
     after (1968 to 1985); and the same for June to August.  If the new site is another kind of place, it shows here without any summit.
 (3) The Wendelstein over Garmisch-Partenkirchen and over Oberstdorf in the Wendelstein's years at its old site too (1957 to 1962), for what
     they are worth: the summit station itself stood 97 m lower then.
Clocks by the files' names (../dwd.py)."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ('05792', '01550', '03730', '02559', '02290', '05467')}
W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
MOVE = (1967, 12, 28)
print('(1) January at 7 o\'clock: the Zugspitze warmer than the lower station, before 28 December 1967 and since (to 2025)')
for name, sid in (('Garmisch-Partenkirchen', '01550'), ('Oberstdorf', '03730'), ('Kempten', '02559'), ('Hohenpeissenberg', '02290')):
    c = {'before': [0, 0], 'since': [0, 0]}
    for h, a in S['05792'].items():
        b = S[sid].get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if m == 1 and hr == 7 and y <= 2025: e = c['before' if (y, m, d) < MOVE else 'since']; e[1] += 1; e[0] += a > b
    print('   %-23s before: %d of %d (%.1f of 100); since: %d of %d (%.1f)' % (name, c['before'][0], c['before'][1], 100.0 * c['before'][0] / c['before'][1], c['since'][0], c['since'][1], 100.0 * c['since'][0] / c['since'][1]))
    for w in ('before', 'since'): print('FIG jan7_%s_%s_k %d' % (sid, w, c[w][0])); print('FIG jan7_%s_%s_n %d' % (sid, w, c[w][1]))
print('(2) Garmisch-Partenkirchen less another valley station, mean over the hours with both, by hour of the day (0 to 23)')
for name, sid, y0 in (('Oberstdorf', '03730', 1950), ('Kempten', '02559', 1955)):
    for season, months in (('December to February', (12, 1, 2)), ('June to August', (6, 7, 8))):
        acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
        for h, a in S['01550'].items():
            b = S[sid].get(h)
            if b is None: continue
            y, m, d, hr = when(h)
            if m not in months: continue
            if y0 <= y and (y, m, d) < MOVE: e = acc['before'][hr]
            elif (y, m, d) >= MOVE and y <= 1985: e = acc['after'][hr]
            else: continue
            e[0] += round(a - b, 1); e[1] += 1
        mb = [x[0] / x[1] for x in acc['before']]; ma = [x[0] / x[1] for x in acc['after']]; ch = [ma[i] - mb[i] for i in range(24)]
        print('   less %s, %s, %d to 27 December 1967: %s' % (name, season, y0, ' '.join('%+.2f' % x for x in mb)))
        print('   less %s, %s, 28 December 1967 to 1985:    %s' % (name, season, ' '.join('%+.2f' % x for x in ma)))
        print('      the change (after less before):                          %s' % ' '.join('%+.2f' % x for x in ch))
        key = '%s_%s' % (sid, 'djf' if season.startswith('December') else 'jja')
        print('      the change is largest (most negative) at %d o\'clock: %+.2f; smallest in size at %d o\'clock: %+.2f; mean over the 24 hours %+.2f; hours counted before %d, after %d' % (min(range(24), key=lambda i: ch[i]), min(ch), min(range(24), key=lambda i: abs(ch[i])), min(ch, key=abs), sum(ch) / 24, sum(x[1] for x in acc['before']), sum(x[1] for x in acc['after'])))
        for nm, val in (('change_min', '%.2f' % min(ch)), ('change_min_hour', min(range(24), key=lambda i: ch[i])), ('change_max', '%.2f' % max(ch)), ('change_max_hour', max(range(24), key=lambda i: ch[i])), ('change_mean', '%.2f' % (sum(ch) / 24)), ('change_7', '%.2f' % ch[7]), ('change_14', '%.2f' % ch[14]), ('before_7', '%.2f' % mb[7]), ('after_7', '%.2f' % ma[7]), ('before_14', '%.2f' % mb[14]), ('after_14', '%.2f' % ma[14])): print('FIG g_less_%s_%s %s' % (key, nm, val))
print('(3) the Wendelstein, of 100 hours of a year, mean of the years 1957 to 1962 (the summit station at 1,735 m), 1964 to 1967 and 1968 to 1985 (at 1,832 m)')
for name, sid in (('Garmisch-Partenkirchen', '01550'), ('Oberstdorf', '03730')):
    Y = {}
    for h, a in S['05467'].items():
        b = S[sid].get(h)
        if b is None: continue
        y = when(h)[0]; e = Y.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    def mean(y0, y1): ys = [y for y in range(y0, y1 + 1) if y in Y and Y[y][0] >= 8000]; return sum(100.0 * Y[y][1] / Y[y][0] for y in ys) / len(ys), len(ys)
    a, na = mean(1957, 1962); b, nb = mean(1964, 1967); c, nc = mean(1968, 1985)
    print('   over %-23s %.2f (%d years); %.2f (%d); %.2f (%d)' % (name, a, na, b, nb, c, nc)); print('FIG wendelstein_%s %.2f %.2f %.2f' % (sid, a, b, c))
