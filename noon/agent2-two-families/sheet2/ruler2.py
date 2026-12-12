# ruler2.py : the second scorer tried on made-up tables whose answers I know: one world in which all seventeen lines hold, worlds
# with one thing changed and the lines that must then fail (lines 14 and 15 are tied while row 2's share stays), and tables that
# stop short.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score2
pick = lambda x, a: math.floor((a + 1) * x) > math.floor(a * x)
def world(change=None):
    # ---- three rows
    L3 = {}; top3 = 40000 if change == 'short3' else 50000
    for a in range(1, top3 + 1):
        two = pick(2 - math.sqrt(2), a); t2 = round(a / (1 + math.sqrt(2) / 2)); t3 = round(a / math.sqrt(2)); wob = 0.008 * math.sin(a * 0.7)
        r = {'a': a, 'row2_t': t2 if two else -1, 'row3_t': -1 if two else t3}
        r['med_c'] = round((((0.3560 if change == 'low3' else math.sqrt(2) / 4) if two else (0.4975 if change == 'high3' else 0.5)) + wob) * a)
        r['max_c'] = t2 if two else (t3 + 5 if change == 'maxc' and a == 31007 + (0 if not pick(2 - math.sqrt(2), 31007) else 1) else t3)
        r['lost'] = round((0.2960 if change == 'ratio' else 0.4142 / math.sqrt(2)) * a) if two else round(0.4142 * a); r['med_b'] = r['sum_c'] = r['sum_b'] = r['with_c0'] = 0; L3[a] = r
    if change == 'overlap':
        x = next(a for a in range(7000, 7100) if L3[a]['row2_t'] >= 0); L3[x]['med_c'] = round(0.495 * x)
    # ---- four rows
    L4 = {}; S4 = {}; k_other = 0; top4 = 5000 if change == 'short4' else 6000
    for a in range(1, top4 + 1):
        row = 2 if pick(0.4379, a) else None
        if row is None: k_other += 1; row = 3 if pick(0.66, k_other) else 4
        L4[a] = {'a': a, 'row': row}
    if change == 'share2':
        n3 = n4 = 0
        for a in range(3001, 6001):
            if L4[a]['row'] == 3 and n3 < 10 and a % 20 == 0: L4[a]['row'] = 2; n3 += 1
            elif L4[a]['row'] == 4 and n4 < 10 and a % 20 == 1: L4[a]['row'] = 2; n4 += 1
        assert n3 == 10 and n4 == 10
    if change == 'share34':
        n = 0
        for a in range(3001, 6001):
            if L4[a]['row'] == 3 and n < 25 and a % 20 == 0: L4[a]['row'] = 4; n += 1
        assert n == 25
    for a in sorted(L4):
        r = L4[a]; row = r['row']; r['row2_t'] = r['row3_t'] = r['row4_t'] = -1
        if row == 2: r['row2_t'] = round(a / 2.2834)
        if row == 3: r['row3_t'] = round(a * (0.592 if change == 'slope3' and 4000 < a <= 5000 else 0.5840))
        if row == 4: r['row4_t'] = round(a * 0.883)
        hm = 0.2496 if change == 'quarter' and a > 5000 else 0.2506
        r['med_d'] = math.floor(0.1836 * a) if row == 2 else math.ceil((hm + (0.0025 if change == 'twohigh' and row == 4 else 0.0)) * a)
        r['med_c'] = round((0.4654 if row == 2 else 0.5189) * a); r['med_b'] = round((0.7528 if row == 2 else 0.7806) * a)
        r['lost'] = round((0.0903 if row == 2 else (0.1230 if change == 'count' else 0.1200)) * a * a) + 1; r['max_d'] = r['row2_t'] if row == 2 else round(0.88 * a); r['sum_d'] = r['sum_c'] = r['sum_b'] = r['with_d0'] = 0
        if a > 5000:
            above = 0 if row == 2 else round((0.26 if change == 'above' else 0.2475) * r['lost'])
            S4[a] = {'a': a, 'cut': (4379 * a) // 10000, 'above': above, 'below': r['lost'] - above, 'med_d_below': round((0.1856 if change == 'cutd' else 0.1836) * a), 'med_c_below': round((0.4680 if change == 'cutc' else 0.4654) * a), 'med_b_below': round(0.7528 * a)}
    if change == 'swap':
        x = next(a for a in range(4000, 4100) if L4[a]['row'] == 2); L4[x]['med_d'] = math.ceil(0.2506 * x)
    if change == 'two':
        x = next(a for a in range(4500, 4600) if L4[a]['row'] == 2); L4[x]['row3_t'] = round(x * 0.5840)
    return L3, L4, S4
ALL = set(score2.ODDS)
WORLDS = [(None, set(), set(), 'all seventeen hold'), ('high3', {1}, set(), 'three rows: the row-3 levels have middles at 0.4975'), ('low3', {2}, set(), 'three rows: the row-2 levels have middles at 0.3560'),
          ('overlap', {3}, set(), 'three rows: one row-2 level with a high middle'), ('maxc', {4}, set(), 'three rows: at one row-3 level the largest c is not the bite\'s t'), ('ratio', {5}, set(), 'three rows: a few more lost positions at row-2 levels'),
          ('above', {6, 9}, set(), 'more of the lost positions above the cut (then fewer lie under it: line 9 goes with it)'), ('cutd', {7}, set(), 'the middle d under the cut is 0.1856 a'), ('cutc', {8}, set(), 'the middle c under the cut is 0.4680 a'),
          ('count', {9}, set(), 'more lost positions at HIGH levels, the share above the cut as before'),
          ('swap', {10}, set(), 'one row-2 level with a HIGH middle'), ('two', {11}, set(), 'one bar with two winning bites'), ('twohigh', {12}, set(), 'row-4 levels with middles 0.0025 higher'),
          ('share2', {13}, set(), 'twenty more bars in row 2'), ('share34', {14, 15}, set(), 'twenty-five bars moved from row 3 to row 4'), ('slope3', {16}, set(), 'row 3 at t/a 0.592 from 4001 to 5000'),
          ('quarter', {17}, set(), 'HIGH middles at 0.2496 from 5001 on'), ('short3', set(), {1, 2, 3, 4, 5}, 'the three-row table stops at 40000'), ('short4', set(), set(range(6, 18)), 'the four-row tables stop at 5000')]
bad = 0
for change, expect, expvoid, what in WORLDS:
    out = score2.score(*world(change)); failed = set(k for k, ok, w in out if ok is False); void = set(k for k, ok, w in out if ok is None)
    ok = failed == expect and void == expvoid and len(out) == 17; bad += not ok
    print('%-9s %-5s failed: %-8s void: %-28s %s' % (change or 'base', 'ok' if ok else 'WRONG', ','.join(map(str, sorted(failed))) or 'none', ','.join(map(str, sorted(void))) or 'none', what))
    if not ok:
        for k, okk, w in out:
            if (okk is False) != (k in expect) or (okk is None) != (k in expvoid): print('      line %d %s: %s' % (k, okk, w[:230]))
print('RULER: %d worlds, %d not as they should be' % (len(WORLDS), bad)); sys.exit(1 if bad else 0)
