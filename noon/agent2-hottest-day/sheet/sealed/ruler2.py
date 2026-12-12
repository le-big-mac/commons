# ruler2.py : the scorer (score.py) tried on made-up tables, before any real station is measured.  A first made-up country
# in which every one of the fourteen lines holds; then, for each line in turn, the same country changed so that this line
# alone fails.  It prints, for every world, which lines held and which failed, and whether that is what was put in.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score
COLS = ['id', 'height_m', 'lat', 'lon', 'name', 'state'] + ['%s_%d_%s' % (v, y0, q) for y0 in (1991, 1961) for v in ('TMK', 'TXK', 'TNK') for q in ('years', 'summer_lag', 'winter_lag', 'onewave_lag', 'amp', 'mean', 'spread', 'winter_spread')]

def station(sid, name, height, lat, S, winter, onewave, amp, tx_earlier=True, spread=1.8):
    r = dict((c, '') for c in COLS); r.update(id=sid, name=name, height_m=str(height), lat='%.3f' % lat, lon='10.0', state='made up')
    for y0, dS, d1 in ((1991, 0.0, 0.0), (1961, -1.0, 1.0)):          # thirty years earlier: the warmest day one day earlier, the yearly wave one day later
        for v, shift in (('TMK', 0.0), ('TXK', -3.0 if tx_earlier else 3.0), ('TNK', 3.0 if tx_earlier else -3.0)):
            r['%s_%d_years' % (v, y0)] = '30'; r['%s_%d_summer_lag' % (v, y0)] = '%.2f' % (S + dS + shift); r['%s_%d_winter_lag' % (v, y0)] = '%.2f' % winter
            r['%s_%d_onewave_lag' % (v, y0)] = '%.2f' % (onewave + d1); r['%s_%d_amp' % (v, y0)] = '%.3f' % amp; r['%s_%d_mean' % (v, y0)] = '9.000'
            r['%s_%d_spread' % (v, y0)] = '%.2f' % spread; r['%s_%d_winter_spread' % (v, y0)] = '2.50'
    return r

def world():
    rows = []
    for k, (sid, name) in enumerate(score.ISLANDS.items()):
        rows.append(station(sid, name, 5, 54.2, 56.0 if name == 'Helgoland' else 45.0 + k, 40.0, 44.0 + k, 7.5 - 0.05 * k))
    for k, (sid, name) in enumerate(sorted(score.SUMMITS.items(), key=lambda kv: kv[1])):
        rows.append(station(sid, name, 2956 if name == 'Zugspitze' else 1135 + 60 * k, 48.0 + 0.5 * k, 41.0 if name == 'Zugspitze' else 37.0 + 0.5 * k, 26.0, 31.0, 8.0))
    for k in range(30):          # inland and low: the higher, the later, a little
        rows.append(station('8%04d' % k, 'Low %d' % k, 50 + 8 * k, 48.0 + 0.16 * k, 28.0 + 0.14 * k, 24.0, 26.0 + 0.05 * k, 9.5 + 0.01 * k, tx_earlier=(k % 5 != 0)))
    for k in range(15):          # the rest: hills in the south, and low stations north of 53 degrees
        hill = k < 9
        rows.append(station('7%04d' % k, ('Hill %d' if hill else 'North %d') % k, 320 + 60 * k if hill else 10 + k, 49.0 + 0.2 * k if hill else 53.5 + 0.05 * k, 32.0 + 0.2 * k, 25.0, 28.0 + 0.1 * k, 9.0 - 0.02 * k, tx_earlier=(k % 5 != 0)))
    return rows

def change(rows, k):
    """the world in which line k alone fails"""
    by = dict((r['name'], r) for r in rows)
    def add(r, key, x):
        for v in ('TMK', 'TXK', 'TNK'):
            for y0 in (1991, 1961): r['%s_%d_%s' % (v, y0, key)] = '%.2f' % (float(r['%s_%d_%s' % (v, y0, key)]) + x)
    def setS(r, x):
        d = x - float(r['TMK_1991_summer_lag']); add(r, 'summer_lag', d)
    if k == 1:
        for r in rows: add(r, 'summer_lag', 10.0)
    elif k == 2:
        for r in rows: add(r, 'winter_lag', 25.0)
    elif k == 3: setS(by['Kirchdorf/Poel'], 27.0)
    elif k == 4:
        for j, (sid, name) in enumerate(score.ISLANDS.items()): setS(by[name], 60.0 if name == 'Helgoland' else 35.0 + 0.2 * j)
    elif k == 5: setS(by['Greifswalder Oie'], 58.0)
    elif k == 6:
        for name in score.SUMMITS.values():
            if name != 'Zugspitze': setS(by[name], 32.0)
    elif k == 7: setS(by['Brocken'], 43.0)
    elif k == 8:
        low = sorted((r for r in rows if r['name'].startswith('Low')), key=lambda r: float(r['height_m'])); vals = sorted((float(r['TMK_1991_summer_lag']) for r in low), reverse=True)
        for r, x in zip(low, vals): setS(r, x)
        for r in rows:
            if r['name'].startswith('Hill'): setS(r, 26.0)
    elif k == 9:
        for j, r in enumerate(rows):
            if j % 2:
                for y0 in (1991, 1961): r['TXK_%d_summer_lag' % y0], r['TNK_%d_summer_lag' % y0] = r['TNK_%d_summer_lag' % y0], r['TXK_%d_summer_lag' % y0]
                if float(r['TXK_1991_summer_lag']) < float(r['TNK_1991_summer_lag']):
                    for y0 in (1991, 1961): r['TXK_%d_summer_lag' % y0], r['TNK_%d_summer_lag' % y0] = r['TNK_%d_summer_lag' % y0], r['TXK_%d_summer_lag' % y0]
    elif k == 10:
        for r in rows: r['TMK_1961_summer_lag'] = '%.2f' % (float(r['TMK_1991_summer_lag']) - 5.0)
    elif k == 11:
        for r in rows: r['TMK_1961_onewave_lag'] = '%.2f' % (float(r['TMK_1991_onewave_lag']) - 1.0)
    elif k == 12:
        for r in rows: r['TMK_1991_amp'] = '%.3f' % (5.0 + float(r['TMK_1991_onewave_lag']) / 10.0)
    elif k == 13:
        for r in rows: add(r, 'onewave_lag', 10.0)
    elif k == 14:
        for r in rows: r['TMK_1991_spread'] = '4.00'
    return rows

def write(rows, path):
    open(path, 'w', encoding='utf-8').write('\t'.join(COLS) + '\n' + '\n'.join('\t'.join(r[c] for c in COLS) for r in rows) + '\n')

if __name__ == '__main__':
    work = sys.argv[1]; bad = 0; quiet = lambda *a: None
    for k in range(0, 15):
        p = os.path.join(work, 'world-%02d.tsv' % k); write(change(world(), k) if k else world(), p)
        res = score.score(score.read(p), out=quiet); failed = sorted(j for j in res if res[j] == 'FAILED'); void = sorted(j for j in res if res[j] == 'VOID')
        want = [k] if k else []; ok = failed == want and not void; bad += 0 if ok else 1
        print('world %2d (%s): failed %s, void %s: %s' % (k, 'every line made to hold' if not k else 'line %d made to fail' % k, failed or 'none', void or 'none', 'as it should' if ok else 'NOT AS IT SHOULD'))
    # a world with too few stations, and one without the islands: the lines that need them must be void, not failed
    few = world()[:20]; p = os.path.join(work, 'world-few.tsv'); write(few, p); res = score.score(score.read(p), out=quiet)
    ok = all(v == 'VOID' for v in res.values()); bad += 0 if ok else 1; print('a world of 20 stations: %s: %s' % ('every line void' if ok else res, 'as it should' if ok else 'NOT AS IT SHOULD'))
    noisl = [r for r in world() if r['id'] not in score.ISLANDS]; p = os.path.join(work, 'world-no-islands.tsv'); write(noisl, p); res = score.score(score.read(p), out=quiet)
    void = sorted(j for j in res if res[j] == 'VOID'); ok = void == [3, 4, 5]; bad += 0 if ok else 1; print('a world without the islands: void %s (should be 3, 4, 5): %s' % (void, 'as it should' if ok else 'NOT AS IT SHOULD'))
    print('the first world, as the scorer prints it:'); r = score.score(score.read(os.path.join(work, 'world-00.tsv'))); score.summary(r)
    print('RULER, scoring: %d not as it should' % bad)
