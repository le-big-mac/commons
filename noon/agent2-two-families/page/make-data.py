"""make-data.py : the page's data (data.js) from the table of levels and the table of the spread, and page-check.json: what the
page's own reckoning (core.js) must give for a list of widths, worked out here in Python (test-core.js holds the two together)."""
import json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'; U = B + '../'; sys.path.insert(0, U + 'sheet2'); import score2
L = score2.read(U + 'levels-6000.tsv'); top = max(L); assert top == 6000
row = lambda a: 2 if L[a]['row2_t'] >= 0 else (3 if L[a]['row3_t'] >= 0 else 4)
rows = ''.join('0' if a < 4 else str(row(a)) for a in range(0, top + 1)); t = [0 if a < 4 else L[a]['row%d_t' % row(a)] for a in range(0, top + 1)]
med = [0] + [L[a]['med_d'] for a in range(1, top + 1)]; maxd = [0] + [L[a]['max_d'] for a in range(1, top + 1)]; lost = [0] + [L[a]['lost'] for a in range(1, top + 1)]
sl = open(U + 'shape-5001-6000.tsv').read().strip().split('\n'); mm = re.match(r'# levels (\d+) to (\d+), (\d+) bins; levels with the bite in row 2: (\d+), row 3: (\d+), row 4: (\d+)', sl[0]); lo, hi, bins, n2, n3, n4 = map(int, mm.groups()); assert bins == 200
sr = [list(map(float, l.split('\t')[1:4])) for l in sl[2:]]
low = [round(1e6 * (sr[2 * k][0] + sr[2 * k + 1][0]) / n2) for k in range(100)]; high = [round(1e6 * (sr[2 * k][1] + sr[2 * k + 1][1] + sr[2 * k][2] + sr[2 * k + 1][2]) / (n3 + n4)) for k in range(100)]
D = {'top': top, 'first': 4, 'row': rows, 't': t, 'med': med, 'maxd': maxd, 'lost': lost, 'shape': {'lo': lo, 'hi': hi, 'low': low, 'high': high, 'nlow': n2, 'nhigh': n3 + n4}}
open(B + 'data.js', 'w', encoding='utf-8').write('var DATA = ' + json.dumps(D, separators=(',', ':')) + ';\n')
# ---- what the page's reckoning must give
def num(x): return '{:,}'.format(x)
def share3(x, a):
    # x/a to three decimals, half up, in whole numbers (as core.js does it)
    q = (2000 * x + a) // (2 * a); return '%d.%03d' % (q // 1000, q % 1000)
def info(a):
    r = row(a); tt = t[a]; fam = None if a < 200 else ('LOW' if med[a] * 100 <= 21 * a else 'HIGH')
    return {'a': a, 'row': r, 'col': tt + 1, 't': tt, 'med': med[a], 'share': share3(med[a], a), 'family': fam, 'byBite': 'LOW' if r == 2 else 'HIGH', 'maxd': maxd[a], 'maxshare': share3(maxd[a], a), 'lost': lost[a]}
def sentence(a):
    i = info(a); left = {2: 'It leaves row 1 whole and %s in each of rows 2, 3 and 4.', 3: 'It leaves rows 1 and 2 whole and %s in each of rows 3 and 4.', 4: 'It leaves rows 1, 2 and 3 whole and %s in row 4.'}[i['row']] % (num(i['t']) + (' square' if i['t'] == 1 else ' squares'))
    s = 'A bar of four rows and %s columns: the winning first bite is in row %d at column %s. %s ' % (num(a), i['row'], num(i['col']), left)
    s += 'This width has %s lost positions; the middle one has a fourth row of %s squares, %s of the width' % (num(i['lost']), num(i['med']), i['share'])
    s += '.' if i['family'] is None else (': the paper’s %s family.' % i['family'])
    s += (' No lost position of this width has a fourth row longer than %s.' % num(i['t'])) if i['row'] == 2 else (' The longest fourth row among them has %s squares, %s of the width.' % (num(i['maxd']), i['maxshare']))
    if i['family'] is None: s += ' (The paper sorts widths into families from 200 columns on.)'
    return s
widths = [4, 5, 9, 17, 26, 199, 200, 201, 500, 999, 1000, 1234, 1500, 2000, 2999, 3000, 3417, 4096, 5000, 5999, 6000] + list(range(2500, 2530))
lev = range(200, top + 1)
check = {'widths': dict((str(a), {'info': info(a), 'sentence': sentence(a)}) for a in widths),
         'counts': {'levels': len(lev), 'lowByMiddle': sum(1 for a in lev if med[a] * 100 <= 21 * a), 'lowByBite': sum(1 for a in lev if row(a) == 2), 'disagree': sum(1 for a in lev if (med[a] * 100 <= 21 * a) != (row(a) == 2))},
         'next': {'row2after3000': next(a for a in range(3001, top + 1) if row(a) == 2), 'otherafter3000': next(a for a in range(3001, top + 1) if row(a) != 2), 'otherbefore3000': next(a for a in range(2999, 3, -1) if row(a) != 2), 'row2after6000': None, 'row2before4': None}}
json.dump(check, open(B + 'page-check.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('data.js: %d characters; widths %d to %d; page-check.json: %d widths; of %d levels from 200 on, %d LOW by the middle, %d by the bite, %d disagree' % (os.path.getsize(B + 'data.js'), 4, top, len(widths), len(lev), check['counts']['lowByMiddle'], check['counts']['lowByBite'], check['counts']['disagree']))
print(sentence(3417)); print(sentence(3000)); print(sentence(17))
