# ruler.py : the scorer tried on made-up tables of levels whose answers I know: one world in which all fifteen lines hold,
# then worlds in each of which one thing is changed, with the lines that must then fail (some lines are tied to each other
# and cannot fail alone; the list says so), and a table that stops short (every line void).
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score
A3 = score.A3
def world(change=None):
    L = {}; alpha = 0.4379; beta = 0.66
    pick = lambda x, a: math.floor((a + 1) * x) > math.floor(a * x)
    k_other = 0
    for a in range(1, 3001):
        row = 2 if pick(alpha, a) else None
        if row is None:
            k_other += 1; row = 3 if pick(beta, k_other) else 4
        L[a] = {'a': a, 'row': row}
    if change == 'share2':          # more bars with the bite in row 2 above 1500 columns (taken from row 3)
        n3 = n4 = 0
        for a in range(1501, 3001):
            if L[a]['row'] == 3 and n3 < 7 and a % 20 == 0: L[a]['row'] = 2; n3 += 1
            elif L[a]['row'] == 4 and n4 < 6 and a % 20 == 1: L[a]['row'] = 2; n4 += 1
        assert n3 == 7 and n4 == 6
    if change == 'share34':         # bars moved from row 3 to row 4 above 1500 columns
        n = 0
        for a in range(1501, 3001):
            if L[a]['row'] == 3 and n < 13 and a % 20 == 0: L[a]['row'] = 4; n += 1
        assert n == 13
    if change == 'density':         # in one of the paper's ranges, three levels of row 3 become levels of row 2
        n = 0
        for a in range(2000, 2500):
            if L[a]['row'] == 3 and n < 3 and a % 100 == 7: L[a]['row'] = 2; n += 1
        if n < 3:
            for a in range(2000, 2500):
                if L[a]['row'] == 3 and n < 3: L[a]['row'] = 2; n += 1
    for a in range(1, 3001):
        r = L[a]; row = r['row']; r['row2_t'] = r['row3_t'] = r['row4_t'] = -1
        if row == 2: r['row2_t'] = round(a / (2.2900 if change == 'slope2' and a > 1500 else 2.2834))
        if row == 3:
            if change == 'drift3': r['row3_t'] = round((a - 9.5) / A3)
            elif change == 'slope3': r['row3_t'] = round((a - 5.0) / (A3 + 0.001))
            else: r['row3_t'] = round((a - 6.0) / A3)
        if row == 4: r['row4_t'] = round(a * (0.895 if change == 'slope4' and a > 1500 else 0.883))
        r['lost'] = 1; r['max_d'] = r['row2_t'] if row == 2 else round(0.6 * a)
        r['sum_d'] = r['sum_c'] = r['sum_b'] = r['with_d0'] = 0; r['med_c'] = r['med_b'] = 0
    # the middles: LOW at levels of row 2, HIGH at the others (row 4 a little higher than row 3), and in each of the paper's
    # ranges one level that carries the paper's lowest HIGH and one that carries its highest LOW
    for (lo, hi), minh, maxl, dens in score.GARG_TABLE:
        for a in range(lo, hi):
            r = L[a]; x = (maxl - 0.004) if r['row'] == 2 else (minh + (0.003 if r['row'] == 3 else (0.003 if change == 'onehigh' else 0.008)))
            r['med_d'] = math.ceil(x * a) if r['row'] != 2 else math.floor(x * a)
        ch = min((a for a in range(lo, hi) if L[a]['row'] == 3), key=lambda a: abs(round(minh * a) / a - minh) + (0 if round(minh * a) / a >= minh - 0.0003 else 1)); L[ch]['med_d'] = round(minh * ch)
        cl = min((a for a in range(lo, hi) if L[a]['row'] == 2), key=lambda a: abs(round(maxl * a) / a - maxl)); L[cl]['med_d'] = round(maxl * cl)
        if change == 'table' and lo == 1000: L[ch]['med_d'] = round((minh - 0.002) * ch)
    for a in range(1, 200): L[a]['med_d'] = round(0.2 * a)
    g = score.GARG_TABLE[-1]; r = L[3000]; x = (g[2] - 0.004) if r['row'] == 2 else (g[1] + (0.003 if r['row'] == 3 else (0.003 if change == 'onehigh' else 0.008)))
    r['med_d'] = math.ceil(x * 3000) if r['row'] != 2 else math.floor(x * 3000)
    if change == 'swap2':           # two levels whose middle goes with the wrong row
        x = next(a for a in range(1200, 1300) if L[a]['row'] == 2 and a % 7 == 3); y = next(a for a in range(1200, 1300) if L[a]['row'] == 3 and a % 7 == 4)
        L[x]['med_d'] = math.ceil(0.2479 * x); L[y]['med_d'] = math.floor(0.1837 * y)
    if change == 'swapmany':        # sixty such levels, in pairs
        xs = []; ys = []
        for (lo, hi), minh, maxl, dens in score.GARG_TABLE[1:]:          # six of each kind in each of five ranges, so that no range's share moves
            x6 = [a for a in range(lo, hi) if L[a]['row'] == 2 and a % 9 == 5 and L[a]['med_d'] != round(maxl * a)][:6]; y6 = [a for a in range(lo, hi) if L[a]['row'] == 3 and a % 9 == 6 and L[a]['med_d'] != round(minh * a)][:6]
            assert len(x6) == 6 and len(y6) == 6; xs += x6; ys += y6
        for x in xs:
            g = next(t for t in score.GARG_TABLE if t[0][0] <= x < t[0][1]); L[x]['med_d'] = math.ceil((g[1] + 0.003) * x)
        for y in ys:
            g = next(t for t in score.GARG_TABLE if t[0][0] <= y < t[0][1]); L[y]['med_d'] = math.floor((g[2] - 0.004) * y)
    if change == 'cap':
        x = next(a for a in range(900, 1000) if L[a]['row'] == 4); L[x]['max_d'] = round(0.45 * x)
    if change == 'two':             # a bar with two winning bites: its second lies on row 3's line
        x = next(a for a in range(2000, 2100) if L[a]['row'] == 2); L[x]['row3_t'] = round((x - 6.0) / A3)
    L[3000]['lost'] += score.GARG_TOTAL - sum(L[a]['lost'] for a in L) + (1 if change == 'total' else 0)
    if change == 'short':
        for a in range(2501, 3001): del L[a]
    return L
WORLDS = [(None, set(), 'all fifteen hold'), ('total', {1}, 'one lost position too many'), ('two', {2}, 'one bar with two winning bites'),
          ('swap2', {3}, 'two levels whose middle goes with the wrong row'), ('swapmany', {3, 4}, 'sixty such levels (line 4 cannot fail without line 3)'),
          ('cap', {5}, 'one level without a row-2 bite whose largest d is small'), ('table', {6}, 'one lowest HIGH middle two thousandths under the paper\'s'),
          ('density', {7}, 'three more LOW levels in one range'), ('drift3', {8}, 'row 3 lies 9.5 above the three-row line everywhere'),
          ('slope3', {9}, 'row 3 has a slope one thousandth larger'), ('slope2', {10}, 'row 2 has the slope 2.29 above 1500'), ('slope4', {11}, 'row 4 has t/a 0.895 above 1500'),
          ('share2', {7, 12}, 'more bars in row 2 above 1500 (the HIGH share of the paper\'s ranges goes with it)'), ('share34', {13, 14}, 'bars moved from row 3 to row 4 (the two shares cannot fail apart while row 2 stays)'),
          ('onehigh', {15}, 'the levels of rows 3 and 4 have the same middles'), ('short', None, 'a table that stops at 2500: every line void')]
bad = 0
for change, expect, what in WORLDS:
    out = score.score(world(change)); failed = set(k for k, ok, w in out if ok is False); void = set(k for k, ok, w in out if ok is None)
    ok = (void == set(score.ODDS) and not failed) if expect is None else (failed == expect and not void); bad += not ok
    print('%-9s %-4s failed: %-10s void: %-3d  %s' % (change or 'base', 'ok' if ok else 'WRONG', ','.join(map(str, sorted(failed))) or 'none', len(void), what))
    if not ok:
        for k, okk, w in out:
            if (okk is False) != (expect is not None and k in expect): print('      line %d %s: %s' % (k, okk, w[:200]))
print('RULER: %d worlds, %d not as they should be' % (len(WORLDS), bad)); sys.exit(1 if bad else 0)
