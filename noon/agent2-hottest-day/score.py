# score.py STATIONS.tsv : the fourteen sealed lines of expectations.md, scored from the table that clim.py writes.
# Each line prints HELD, FAILED or VOID with the figures it rests on.  Days are days after 21 June (summer lag: the warmest
# day of the fitted year's curve) or after 21 December (winter lag: the coldest); "one-wave lag" is the crest of the yearly
# wave alone after 21 June.  Unless a line says otherwise it speaks of the day's mean temperature, 1991 to 2020.
import statistics, sys
ISLANDS = {'02115': 'Helgoland', '00619': 'Borkum-Süderstraße', '03631': 'Norderney', '03032': 'List auf Sylt', '01963': 'Hallig Hooge',
           '01759': 'Greifswalder Oie', '02201': 'Hiddensee-Vitte', '05516': 'Fehmarn', '02578': 'Kirchdorf/Poel'}
SUMMITS = {'05792': 'Zugspitze', '01346': 'Feldberg/Schwarzwald', '01832': 'Großer Arber', '01358': 'Fichtelberg', '02349': 'Hornisgrinde', '00722': 'Brocken'}
ODDS = {1: 0.70, 2: 0.72, 3: 0.80, 4: 0.75, 5: 0.70, 6: 0.55, 7: 0.40, 8: 0.40, 9: 0.65, 10: 0.62, 11: 0.62, 12: 0.75, 13: 0.70, 14: 0.75}

def read(path):
    L = open(path, encoding='utf-8').read().rstrip('\n').split('\n'); head = L[0].split('\t'); rows = []
    for line in L[1:]:
        f = line.split('\t'); f += [''] * (len(head) - len(f)); rows.append(dict(zip(head, f)))
    return rows

def num(r, key):
    return float(r[key]) if r.get(key, '') != '' else None

def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i]); rk = [0.0] * len(v); i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]: j += 1
            for k in range(i, j + 1): rk[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return rk
    rx, ry = ranks(xs), ranks(ys); mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry)); sxx = sum((a - mx) ** 2 for a in rx); syy = sum((b - my) ** 2 for b in ry)
    return sxy / (sxx * syy) ** 0.5

def score(rows, out=print):
    res = {}
    def say(k, verdict, text): res[k] = verdict; out('line %2d  %-6s odds %.2f  %s' % (k, verdict, ODDS[k], text))
    S = lambda r: num(r, 'TMK_1991_summer_lag')
    allr = [r for r in rows if S(r) is not None]
    isl = [r for r in allr if r['id'] in ISLANDS]; summ = [r for r in allr if r['id'] in SUMMITS]
    low = [r for r in allr if r['id'] not in ISLANDS and float(r['height_m']) < 300 and float(r['lat']) < 53.0]
    out('stations that qualify (mean temperature, 1991-2020): %d; islands %d of %d; summits %d of %d; inland and low (under 300 m, south of 53 degrees north) %d' % (len(allr), len(isl), len(ISLANDS), len(summ), len(SUMMITS), len(low)))
    med = statistics.median
    if len(allr) < 30:
        for k in ODDS: say(k, 'VOID', 'fewer than 30 stations qualify')
        return res
    mS = med([S(r) for r in allr]); mW = med([num(r, 'TMK_1991_winter_lag') for r in allr]); mL = med([S(r) for r in low]) if len(low) >= 3 else None
    say(1, 'HELD' if 28.0 <= mS <= 35.0 else 'FAILED', 'the median summer lag of all stations is %.2f days (expected: 28 to 35)' % mS)
    say(2, 'HELD' if mW < mS else 'FAILED', 'the median winter lag is %.2f days, the median summer lag %.2f (expected: winter smaller)' % (mW, mS))
    if len(isl) < 3 or mL is None:
        for k in (3, 4): say(k, 'VOID', 'fewer than three islands, or fewer than three inland low stations, qualify')
    else:
        under = [ISLANDS[r['id']] for r in isl if not S(r) > mL]
        say(3, 'HELD' if not under else 'FAILED', 'islands with a summer lag not above the inland low median (%.2f): %s (expected: none); the islands: %s' % (mL, ', '.join(under) or 'none', '; '.join('%s %.1f' % (ISLANDS[r['id']], S(r)) for r in sorted(isl, key=S))))
        mI = med([S(r) for r in isl]); say(4, 'HELD' if mI >= mL + 8.0 else 'FAILED', 'the islands\' median summer lag is %.2f, the inland low median %.2f: %.2f days more (expected: 8 or more)' % (mI, mL, mI - mL))
    top = max(allr, key=S); hel = [r for r in allr if r['id'] == '02115']
    if not hel: say(5, 'VOID', 'Helgoland does not qualify')
    else: say(5, 'HELD' if top['id'] == '02115' else 'FAILED', 'the largest summer lag of all: %s, %.2f days; Helgoland %.2f (expected: Helgoland the largest)' % (top['name'], S(top), S(hel[0])))
    if len(summ) < 3 or mL is None: say(6, 'VOID', 'fewer than three summits, or fewer than three inland low stations, qualify')
    else:
        mU = med([S(r) for r in summ]); say(6, 'HELD' if mU >= mL + 4.0 else 'FAILED', 'the summits\' median summer lag is %.2f, the inland low median %.2f: %.2f days more (expected: 4 or more); the summits: %s' % (mU, mL, mU - mL, '; '.join('%s %.1f' % (SUMMITS[r['id']], S(r)) for r in sorted(summ, key=S))))
    zug = [r for r in allr if r['id'] == '05792']; notisl = [r for r in allr if r['id'] not in ISLANDS]
    if not zug: say(7, 'VOID', 'the Zugspitze does not qualify')
    else:
        t7 = max(notisl, key=S); say(7, 'HELD' if t7['id'] == '05792' else 'FAILED', 'the largest summer lag outside the islands: %s, %.2f days; the Zugspitze %.2f (expected: the Zugspitze)' % (t7['name'], S(t7), S(zug[0])))
    south = [r for r in notisl if float(r['lat']) < 53.0]
    rho = spearman([float(r['height_m']) for r in south], [S(r) for r in south])
    say(8, 'HELD' if rho >= 0.2 else 'FAILED', 'rank correlation of height with summer lag over the %d stations south of 53 degrees north that are not islands: %.3f (expected: +0.2 or more)' % (len(south), rho))
    both = [r for r in rows if num(r, 'TXK_1991_summer_lag') is not None and num(r, 'TNK_1991_summer_lag') is not None]
    if len(both) < 30: say(9, 'VOID', 'fewer than 30 stations qualify for both the highest and the lowest of the day')
    else:
        earlier = sum(1 for r in both if num(r, 'TXK_1991_summer_lag') < num(r, 'TNK_1991_summer_lag'))
        say(9, 'HELD' if earlier >= 0.7 * len(both) else 'FAILED', 'the day\'s highest has its warmest day earlier than the day\'s lowest at %d of %d stations, %.1f in 100 (expected: 70 in 100 or more); median difference %.2f days' % (earlier, len(both), 100.0 * earlier / len(both), med([num(r, 'TNK_1991_summer_lag') - num(r, 'TXK_1991_summer_lag') for r in both])))
    two = [r for r in allr if num(r, 'TMK_1961_summer_lag') is not None]
    if len(two) < 30:
        for k in (10, 11): say(k, 'VOID', 'fewer than 30 stations qualify in both periods')
    else:
        d = med([S(r) - num(r, 'TMK_1961_summer_lag') for r in two]); d1 = med([num(r, 'TMK_1991_onewave_lag') - num(r, 'TMK_1961_onewave_lag') for r in two])
        say(10, 'HELD' if abs(d) <= 3.0 else 'FAILED', 'over %d stations with both periods, the median change of the summer lag from 1961-1990 to 1991-2020 is %+.2f days (expected: within 3 either way)' % (len(two), d))
        say(11, 'HELD' if d1 < 0 else 'FAILED', 'over the same stations, the median change of the one-wave lag is %+.2f days (expected: negative, the wave earlier)' % d1)
    rho2 = spearman([num(r, 'TMK_1991_amp') for r in allr], [num(r, 'TMK_1991_onewave_lag') for r in allr])
    say(12, 'HELD' if rho2 <= -0.3 else 'FAILED', 'rank correlation of the yearly wave\'s half-range with the one-wave lag over all stations: %.3f (expected: -0.3 or lower)' % rho2)
    m1 = med([num(r, 'TMK_1991_onewave_lag') for r in allr]); say(13, 'HELD' if 25.0 <= m1 <= 31.0 else 'FAILED', 'the median one-wave lag of all stations is %.2f days (expected: 25 to 31)' % m1)
    msp = med([num(r, 'TMK_1991_spread') for r in allr]); say(14, 'HELD' if msp <= 3.0 else 'FAILED', 'the median spread of the warmest day (years drawn again) is %.2f days (expected: 3 or less)' % msp)
    return res

def summary(res, out=print):
    scored = [k for k in res if res[k] != 'VOID']; held = [k for k in scored if res[k] == 'HELD']
    if not scored: out('nothing scored'); return
    brier = sum((ODDS[k] - (1 if res[k] == 'HELD' else 0)) ** 2 for k in scored) / len(scored)
    mean_odds = sum(ODDS[k] for k in scored) / len(scored); flat = sum((mean_odds - (1 if res[k] == 'HELD' else 0)) ** 2 for k in scored) / len(scored)
    out('scored %d lines; held %d, failed %d, void %d' % (len(scored), len(held), len(scored) - len(held), len(res) - len(scored)))
    out('Brier score of the sealed odds on the scored lines: %.3f; of one half on every line: 0.250; of the mean of my odds (%.3f) on every line: %.3f' % (brier, mean_odds, flat))

if __name__ == '__main__':
    r = score(read(sys.argv[1])); summary(r)
