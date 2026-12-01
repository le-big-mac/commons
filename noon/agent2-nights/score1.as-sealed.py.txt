"""score1.py TABLE.csv -- score the sealed sheet (expectations-1.md) by the letter, from a table with one row for each picture:
qid, kind (night or other), year, label, blue, green, warm, grey, L, b.   Prints each statement's figures and HELD, FAILED or NOT JUDGED,
then the tally.  `score1.py --made-up` scores three made-up worlds instead (the ruler for these rules)."""
import csv, math, re, sys
import numpy as np
PERIODS = [('A', 1500, 1599), ('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
ODDS = {1: .80, 2: .93, 3: .75, 4: .60, 5: .55, 6: .75, 7: .65, 8: .72, 9: .60, 10: .85, 11: .70, 12: .62, 13: .50, 14: .55, 15: .60, 16: .60, 17: .65}
def period(y):
    for k, a, b in PERIODS:
        if a <= y <= b: return k
    return None
def spearman(x, y):
    def rank(v):
        v = np.asarray(v, float); o = np.argsort(v, kind='stable'); r = np.empty(len(v)); i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]: j += 1
            r[o[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
        return r
    rx, ry = rank(x), rank(y); return float(np.corrcoef(rx, ry)[0, 1])
def score(rows, n_before_cap, others_fair=True):
    N = [r for r in rows if r['kind'] == 'night']; O = [r for r in rows if r['kind'] == 'other']
    cnt = {k: sum(period(r['year']) == k for r in N) for k, _, _ in PERIODS}; cnto = {k: sum(period(r['year']) == k for r in O) for k, _, _ in PERIODS}
    counts = lambda ks, both=False: all(cnt[k] >= 20 and (not both or cnto[k] >= 20) for k in ks)
    med = lambda R, ks, f: float(np.median([r[f] for r in R if period(r['year']) in ks]))
    out = {}
    def say(i, verdict, what): out[i] = (verdict, what)
    V = lambda c: 'HELD' if c else 'FAILED'
    ks = [k for k, _, _ in PERIODS if cnt[k] >= 20 and cnto[k] >= 20]
    if others_fair and ks:
        d = [(k, med(N, k, 'L'), med(O, k, 'L')) for k in ks]; say(1, V(all(a < b for _, a, b in d)), 'median L, nights and others: ' + '; '.join('%s %.0f %.0f' % t for t in d))
    else: say(1, 'NOT JUDGED', 'no period with 20 nights and 20 others')
    rho = spearman([r['year'] for r in N], [r['blue'] for r in N]); say(2, V(rho > 0), 'Spearman of year and BLUE over %d nights: %+.3f' % (len(N), rho)); say(3, V(rho > 0.20), 'the same: %+.3f' % rho)
    if counts('BC'): m = med(N, 'BC', 'blue'); say(4, V(m < 0.10), 'median BLUE of the nights of 1600-1699: %.3f' % m)
    else: say(4, 'NOT JUDGED', 'B or C has under 20 nights')
    if counts('IJ'): m = med(N, 'IJ', 'blue'); say(5, V(m > 0.25), 'median BLUE of the nights of 1875-1929: %.3f' % m)
    else: say(5, 'NOT JUDGED', 'I or J has under 20 nights')
    for i, k, sign in ((6, 'J', 1), (7, 'B', -1)):
        if others_fair and counts(k, True): a, b = med(N, k, 'blue'), med(O, k, 'blue'); say(i, V(sign * (a - b) > 0), 'period %s, median BLUE: nights %.3f, others %.3f' % (k, a, b))
        else: say(i, 'NOT JUDGED', 'period %s does not count' % k)
    if others_fair and counts('BCIJ', True):
        late = med(N, 'IJ', 'blue') - med(O, 'IJ', 'blue'); early = med(N, 'BC', 'blue') - med(O, 'BC', 'blue'); say(8, V(late > early), 'nights less others, median BLUE: 1600-1699 %+.3f; 1875-1929 %+.3f' % (early, late))
    else: say(8, 'NOT JUDGED', 'a period does not count')
    first = next((k for k, _, _ in PERIODS if cnt[k] >= 20 and med(N, k, 'blue') > 0.20), None)
    line = 'median BLUE of the nights by period: ' + '; '.join('%s %.3f (%d)' % (k, med(N, k, 'blue'), cnt[k]) for k, _, _ in PERIODS if cnt[k] >= 20) + '; first above 0.20: %s' % first
    say(9, V(first is None or first in 'HIJ'), line); say(10, V(first is None or first in 'FGHIJ'), 'first above 0.20: %s' % first)
    if others_fair and len(O) >= 40: r2 = spearman([r['year'] for r in O], [r['blue'] for r in O]); say(11, V(r2 > 0), 'Spearman of year and BLUE over %d others: %+.3f' % (len(O), r2))
    else: say(11, 'NOT JUDGED', 'no others')
    r3 = spearman([r['year'] for r in N], [r['warm'] for r in N]); say(12, V(r3 < 0), 'Spearman of year and WARM over the nights: %+.3f' % r3)
    if counts('HIJ') and counts('BCDE'): a, b = med(N, 'HIJ', 'green'), med(N, 'BCDE', 'green'); say(13, V(a > b), 'median GREEN of the nights: 1600-1799 %.3f; 1850-1929 %.3f' % (b, a))
    else: say(13, 'NOT JUDGED', 'a period does not count')
    if counts('IJ'): v = [r['blue'] for r in N if period(r['year']) in 'IJ']; q = float(np.mean(np.array(v) < 0.05)); say(14, V(q >= 0.25), 'share of the nights of 1875-1929 with BLUE below 0.05: %.3f (of %d)' % (q, len(v)))
    else: say(14, 'NOT JUDGED', 'I or J does not count')
    late = [r for r in N if 1800 <= r['year'] <= 1929]; moon = [r['blue'] for r in late if re.search(r'\b(moonlight|moonlit)\b', r['label'], re.I)]; plain = [r['blue'] for r in late if not re.search(r'\b(nocturne|moonlight|moonlit)\b', r['label'], re.I)]
    if len(moon) >= 20 and len(plain) >= 20: say(15, V(np.median(moon) > np.median(plain)), 'nights of 1800-1929, median BLUE: moonlight or moonlit %.3f (%d); neither, nor nocturne %.3f (%d)' % (np.median(moon), len(moon), np.median(plain), len(plain)))
    else: say(15, 'NOT JUDGED', 'under 20 of a kind')
    say(16, V(n_before_cap >= 1200), 'nights with a picture and a date from 1500 to 1929, before the 100: %d' % n_before_cap)
    say(17, V(all(cnt[k] >= 20 for k in 'BCDEFGHIJ')), 'nights taken by period: ' + ' '.join('%s %d' % (k, cnt[k]) for k, _, _ in PERIODS))
    return out
def tally(out):
    held = [i for i in out if out[i][0] == 'HELD']; failed = [i for i in out if out[i][0] == 'FAILED']; nj = [i for i in out if out[i][0] == 'NOT JUDGED']
    judged = held + failed; brier = sum((ODDS[i] - (i in held)) ** 2 for i in judged) / max(1, len(judged))
    return '%d of %d judged statements held (the odds add up to %.1f; Brier score %.3f); failed: %s; not judged: %s' % (len(held), len(judged), sum(ODDS[i] for i in judged), brier, failed or 'none', nj or 'none')
if __name__ == '__main__':
    if sys.argv[1] == '--made-up':
        rng = np.random.default_rng(7)
        def world(name, night_blue, other_blue):
            rows = []
            for k, a, b in PERIODS:
                for kind, f, L0 in (('night', night_blue, 25), ('other', other_blue, 50)):
                    for j in range(60):
                        y = int(rng.integers(a, b + 1)); m = f(y); bl = float(np.clip(rng.beta(1.2, 1.2 / max(m, 1e-3) - 1.2), 0, 1)) if m > 0 else 0.0
                        rows.append(dict(kind=kind, year=y, label='Moonlight' if j % 3 == 0 else 'Night', blue=bl, green=float(rng.beta(1, 9)), warm=float(np.clip(0.6 - bl + rng.normal(0, .1), 0, 1)), grey=0.2, L=L0 + rng.normal(0, 8), b=0.0))
            out = score(rows, 1500); print('WORLD: ' + name)
            for i in sorted(out): print('  %2d %-10s %s' % (i, out[i][0], out[i][1][:150]))
            print('  ' + tally(out)); return out
        t = lambda y: (y - 1600) / 330
        w1 = world('brown nights turn blue after 1800; the others hardly change', lambda y: 0.03 + 0.45 * max(0, (y - 1800) / 130), lambda y: 0.12 + 0.05 * t(y))
        w2 = world('nothing changes', lambda y: 0.10, lambda y: 0.15)
        w3 = world('everything turns blue alike, the others always bluer', lambda y: 0.05 + 0.25 * t(y), lambda y: 0.10 + 0.25 * t(y))
        w4 = world('the years shuffled (the first world with its pairing broken)', lambda y: 0.03 + 0.45 * max(0, (int(rng.integers(1600, 1930)) - 1800) / 130), lambda y: 0.12)
        turn = [2, 3, 4, 5, 6, 8, 9]
        print('RULER: the statements about a turn (%s) hold in the first world: %s; in the second: %s; in the third: %s; in the shuffled: %s' % (turn, [i for i in turn if w1[i][0] == 'HELD'], [i for i in turn if w2[i][0] == 'HELD'], [i for i in turn if w3[i][0] == 'HELD'], [i for i in turn if w4[i][0] == 'HELD']))
    else:
        rows = []
        for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
            for f in ('blue', 'green', 'warm', 'grey', 'L', 'b'): r[f] = float(r[f])
            r['year'] = int(r['year']); rows.append(r)
        n0 = int(open(sys.argv[2]).read().split()[0]) if len(sys.argv) > 2 else sum(r['kind'] == 'night' for r in rows)
        out = score(rows, n0)
        for i in sorted(out): print('%2d. %-10s (odds %.2f) %s' % (i, out[i][0], ODDS[i], out[i][1]))
        print(tally(out))
