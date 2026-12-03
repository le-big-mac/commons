# mkrev.py -- from sanum2-10-200.json: np-star.tsv (the columns of the text as returned, then the new ones),
# table.md for part 9, and the numbers that the revised text quotes (revnums.json; printed).
import json
from fractions import Fraction as F
from math import comb
rows = json.load(open('sanum2-10-200.json'))
old = {}
for line in open('np-star.as-returned.tsv').read().splitlines()[1:]:
    c = line.split('\t')
    old[int(c[0])] = c
hdr = open('np-star.as-returned.tsv').read().splitlines()[0]
with open('np-star.tsv', 'w') as f:
    f.write(hdr + '\tNP° (without Lemma J, J′)\tNP° of 0.0034766*2^m\tNP° of 0.035*C\twithout Lemma A6 and without Lemma J, J′\tprime power terms: share of U(m)\tNP* with X_5 as a sum of maxima\n')
    for r in rows:
        f.write('%d\t%d\t%.6f\t%.5f\t%.4f\t%.4f\t%.4f\t%.6f\t%s\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.7f\t%.7f\t%.7f\t%d' % (
            r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], r['g5'], r['g5branch'], r['g5direct'], r['g5sC'], r['g5sJ'], r['g25'], r['g7'], r['others'], r['s3'], r['tail'], r['np_noA6']))
        f.write('\t%d\t%.4f\t%.4f\t%d\t%.4f\t%d\n' % (r['np_circ'], r['of1_circ'], r['of2_circ'], r['np_none'], r['ppshare'], r['np_sumx']))
# what changed against the file as returned, in its own columns
chg = []
for r in rows:
    newc = ('%d\t%d\t%.6f\t%.5f\t%.4f\t%.4f\t%.4f\t%.6f\t%s\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.7f\t%.7f\t%.7f\t%d' % (
        r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], r['g5'], r['g5branch'], r['g5direct'], r['g5sC'], r['g5sJ'], r['g25'], r['g7'], r['others'], r['s3'], r['tail'], r['np_noA6'])).split('\t')
    if newc != old[r['m']]:
        chg.append((r['m'], [(i, old[r['m']][i], newc[i]) for i in range(len(newc)) if newc[i] != old[r['m']][i]]))
print('rows of np-star.tsv that differ from the file as returned, in its eighteen columns:', chg)

def line(r):
    rest = r['others'] + r['s3'] + r['tail']
    tot = r['total']
    return '| %d | %d | %.6f | %.5f | %.4f | %.4f | %.4f | %.1f%% (%s) | %.1f%% | %.1f%% | %.1f%% | %d | %.4f |' % (
        r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], 100 * r['g5'] / tot, 'h' if r['g5branch'] == 'NS holds' else 'f',
        100 * r['g25'] / tot, 100 * r['g7'] / tot, 100 * rest / tot, r['np_circ'], max(r['of1_circ'], r['of2_circ']))
with open('table.md', 'w') as f:
    f.write('| m | NP\\*(m) | of 2^m | of C(m, m/2) | of J\'s even number | of 0.0034766·2^m | of 0.035·C(m, m/2) | group (5, 1) | group (5, 2) | group (7, 1) | the rest | NP°(m) | NP° of the smaller number of (S1) |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n')
    for r in rows:
        if r['m'] >= 26 and (r['m'] <= 80 or r['m'] % 10 == 0):
            f.write(line(r) + '\n')
tabchg = [l for l in open('table.md').read().splitlines()[2:] if '|'.join(l.split('|')[:12]) + '|' not in open('table.as-returned.md').read()]
print('rows of the table of part 9 whose first eleven columns differ from the table as returned:', [l.split('|')[1].strip() for l in tabchg])

big = [r for r in rows if r['m'] >= 26]
N = {}
N['PPMIN'] = '%.1f' % (100 * min(r['ppshare'] for r in big))
N['PPMAX'] = '%.1f' % (100 * max(r['ppshare'] for r in big))
N['PP26'] = '%.1f' % (100 * [r['ppshare'] for r in big if r['m'] == 26][0])
N['SUMXMAX'] = '%.4f' % max(r['overstar_sumx'] for r in rows)
print('sum of maxima for 5: largest quotient', max((r['overstar_sumx'], r['m']) for r in rows), '; equal for m <=', max(r['m'] for r in rows if r['np_sumx'] == r['npstar'] and all(q['np_sumx'] == q['npstar'] for q in rows if q['m'] <= r['m'])),
      '; below both for 26..200:', all(r['below_sumx'] for r in big))
assert all(r['below_sumx'] for r in big)
circ_fail = [r['m'] for r in big if not r['below_circ']]
noA6_fail = [r['m'] for r in big if not r['below_noA6']]
none_fail = [r['m'] for r in big if not r['below_none']]
print('NP° not below both numbers of (S1) at m =', circ_fail, '; without Lemma A6 (with the transfer):', noA6_fail, '; without both:', none_fail)
assert circ_fail == [26] and noA6_fail == []
assert none_fail == list(range(26, none_fail[-1] + 1, 2))
N['NONEWHERE'] = 'not at ' + ', '.join(str(x) for x in none_fail) + '; from %d to 200' % (none_fail[-1] + 2)
print('NP° over the smaller need: largest for m >= 28', max((max(r['of1_circ'], r['of2_circ']), r['m']) for r in big if r['m'] >= 28), ' at 26:', [r['of1_circ'] for r in big if r['m'] == 26],
      ' at 40:', [r['of1_circ'] for r in big if r['m'] == 40], ' NP°/NP* range:', min(r['overstar_circ'] for r in big), max(r['overstar_circ'] for r in big))
print('NP°(m) at 26, 28, 30, 40, 60, 100, 200:', [(r['m'], r['np_circ']) for r in rows if r['m'] in (26, 28, 30, 40, 60, 100, 200)])
print('NP° of the smaller need at 60, 80, 100, 150, 200:', [(r['m'], round(max(r['of1_circ'], r['of2_circ']), 4)) for r in rows if r['m'] in (60, 80, 100, 150, 200)])
print('NP*(36):', [(r['npstar'], r['old_npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2']) for r in rows if r['m'] == 36])
print('largest NP* over the smaller need:', max((r['ofneed'], r['m']) for r in big), ' largest of 0.035C:', max((r['of2'], r['m']) for r in big))
print('share of C(m, m/2): least', min((r['shareZ9'], r['m']) for r in big), ' largest', max((r['shareZ9'], r['m']) for r in big))
print('over search:', [(r['m'], round(r['over_search'], 4)) for r in rows if r.get('over_search')])
print('prime power share:', N['PPMIN'], N['PPMAX'], N['PP26'], ' Direct(5,1) share at 26:', [round(100 * r['pp5share'], 1) for r in big if r['m'] == 26])
print('branch NS fails for the group (5,1) at m:', [r['m'] for r in rows if r['g5branch'] == 'NS fails'])
print('tail share at 40, 200:', [round(100 * r['tail'] / r['total'], 1) for r in rows if r['m'] in (40, 200)], ' rows 26: shares', [(round(100 * r['g5'] / r['total'], 1), round(100 * r['g25'] / r['total'], 1), round(100 * r['g7'] / r['total'], 1)) for r in big if r['m'] == 26])
import re
g = [[], [], [], []]
for l in open('table.md').read().splitlines()[2:]:
    c = l.split('|')
    g[0].append(float(c[8].split('%')[0])); g[1].append(float(c[9].strip('% '))); g[2].append(float(c[10].strip('% '))); g[3].append(float(c[11].strip('% ')))
print('ranges over the rows of table.md: group 5, group 25, group 7, rest:', [(min(x), max(x)) for x in g])
json.dump(N, open('revnums.json', 'w'))
print(N)
