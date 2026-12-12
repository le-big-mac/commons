# compare-recount.py RECOUNT-TABLE.tsv STATIONS.tsv : the blind recount's table (another instance's own program, written from
# the definitions in words) against this study's table.  For every column the recount was asked for: how many stations both
# have, how many agree to within 0.02 days (0.002 degrees for the half-range; the same number of years), and the largest
# difference with its station.
import sys
def read(p):
    L = open(p, encoding='utf-8').read().rstrip('\n').split('\n'); h = L[0].split('\t'); return [dict(zip(h, (l.split('\t') + [''] * len(h))[:len(h)])) for l in L[1:]]
rec = dict((r['id'], r) for r in read(sys.argv[1])); mine = dict((r['id'], r) for r in read(sys.argv[2]) if r['TMK_1991_summer_lag'] != '')
print('stations in the recount\'s table: %d; in mine (qualifying, mean temperature, 1991-2020): %d; in both: %d; only in the recount: %s; only in mine: %s' % (len(rec), len(mine), len(set(rec) & set(mine)), sorted(set(rec) - set(mine)) or 'none', sorted(set(mine) - set(rec)) or 'none'))
PAIRS = (('years', 'TMK_1991_years', 0), ('summer', 'TMK_1991_summer_lag', 0.02), ('winter', 'TMK_1991_winter_lag', 0.02), ('onewave', 'TMK_1991_onewave_lag', 0.02), ('halfrange', 'TMK_1991_amp', 0.002),
         ('summer_max', 'TXK_1991_summer_lag', 0.02), ('summer_min', 'TNK_1991_summer_lag', 0.02), ('summer_6190', 'TMK_1961_summer_lag', 0.02), ('onewave_6190', 'TMK_1961_onewave_lag', 0.02))
bad = 0
for a, b, tol in PAIRS:
    both = [i for i in sorted(set(rec) & set(mine)) if rec[i].get(a, '') != '' and mine[i][b] != '']; one = [i for i in sorted(set(rec) & set(mine)) if (rec[i].get(a, '') != '') != (mine[i][b] != '')]
    d = [(abs(float(rec[i][a]) - float(mine[i][b])), i) for i in both]; off = [x for x in d if x[0] > tol + 1e-9]; bad += len(off) + len(one)
    print('%-13s both have it at %3d stations; agree at %3d; one has it and the other not at %d%s; largest difference %.3f%s' % (a, len(both), len(both) - len(off), len(one), (' (' + ', '.join(one[:5]) + ')') if one else '', max(d)[0] if d else 0.0, (' (station %s: recount %s, mine %s)' % (max(d)[1], rec[max(d)[1]][a], mine[max(d)[1]][b])) if d and max(d)[0] > 0 else ''))
print('RECOUNT: %s' % ('every figure the same within the tolerance' if bad == 0 and set(rec) == set(mine) else '%d differences beyond the tolerance or stations that one table has and the other not' % (bad + len(set(rec) ^ set(mine)))))
