"""make-data.py OUT.json -- the page's data: the 97 rows of the table that have a time in the stomach (Edinburgh edition, 1838), each with the meals
of the book that both matchers named for it: the experiment, what was eaten (reader A's words), the hours, the duration in minutes, whether both
readers call it a meal of several articles, and the matchers' letters (S: the meal says the row's preparation; U: it leaves it unsaid)."""
import json, re, sys
U = '/home/agent2/beaumont/'
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(U + p, encoding='utf-8') if not l.startswith('#')]
hm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1])
rows = [(int(e[0]), e[2], e[3], hm(e[4])) for e in rd('table-1838.tsv') if e[4] != '-']
meal = {}
for m in rd('meals.tsv'):
    if m[5] in ('NONE', '') or m[6] in ('NONE', ''): continue
    fl = lambda s: set(x.strip() for x in s.split(',') if x.strip() not in ('-', ''))
    meal[(m[0], m[1])] = dict(id=m[0], agree=m[15] == 'yes', min=int(m[16]) if m[16] else None, how=m[17], mixed='mixed' in fl(m[11]) and 'mixed' in fl(m[12]), string='string' in fl(m[11]) and 'string' in fl(m[12]), food=m[18], eaten=m[5], empty=m[7], date=m[3])
num = {n[0]: (n[1], n[2]) for n in rd('meal-numbers.tsv')}
def match(p):
    out = {}
    for l in open(U + p, encoding='utf-8'):
        m = re.match(r'^(M\d{3}) \| (.*)$', l.rstrip('\n'))
        if m:
            for r, s in re.findall(r'R0*(\d+):([SU])', m.group(2)): out[(m.group(1), int(r))] = s
    return out
ns_ = {}; exec(compile(open(U + 'join.py', encoding='utf-8').read(), 'join.py', 'exec'), ns_); PAIRS = ns_['pairs']('either')          # the pairs that either matcher named
keys = sorted(meal, key=lambda k: (int(k[0].split('-')[0]), int(k[0].split('-')[1]), int(k[1]))); mi = {k: i for i, k in enumerate(keys)}
M = [[meal[k]['id'], meal[k]['food'], meal[k]['eaten'], meal[k]['empty'], meal[k]['min'], 1 if meal[k]['mixed'] else 0, 1 if meal[k]['string'] else 0, meal[k]['how'], meal[k]['date']] for k in keys]
R = []
for n, art, prep, t in rows:
    ks = sorted(((mi[num[mm]], 1 if PAIRS[(mm, r)] == 'S' else 0) for (mm, r) in PAIRS if r == n and num[mm] in meal and meal[num[mm]]['agree']), key=lambda x: (M[x[0]][4] is None, M[x[0]][4] or 0, x[0]))
    R.append(dict(n=n, a=art, p=prep, t=t, m=[[i, s] for i, s in ks]))
NUM = json.load(open(U + 'numbers.json', encoding='utf-8'))          # the two stricter counts of rows with a meal of the row's own time (score-1.out, rows-look-sealed.out), which the page names beside its own
D = dict(rows=R, meals=M, series={'1': '1825', '2': 'begun in 1829', '3': 'begun in December 1832', '4': '1833'}, strict=dict(sheet=int(NUM['S_EXACT']), both=int(NUM['L2_EXACT'])), sibling=dict(found=int(NUM['SIB_N']), chance=int(NUM['SIB_MID'])))          # and how many sibling-row fits there are, against chance (sibling-chance.out)
json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
ex = sum(1 for r in R if any(M[i][4] == r['t'] for i, s in r['m'])); print('page data: %d rows, %d meals; rows with a meal of the row\'s own time %d; with no meal %d; %d characters' % (len(R), len(M), ex, sum(1 for r in R if not r['m']), len(json.dumps(D, ensure_ascii=False, separators=(',', ':')))))
