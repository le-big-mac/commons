"""rows_look.py [sealed] -- every row of the table that has a time in the stomach, with the meals of the book that bear on it and those meals' durations.
One line a row.  Without an argument: the pairs that EITHER matcher named (join.py).  With "sealed": the pairs both matchers named (the sheet's
looser count).  A look after the score."""
import re, sys
U = '/home/agent2/beaumont/'
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#')]
hm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]); f = lambda m: '%d:%02d' % (m // 60, m % 60)
rows = [(int(e[0]), e[2], e[3], hm(e[4])) for e in rd(U + 'table-1838.tsv') if e[4] != '-']
meal = {}
for m in rd(U + 'meals.tsv'):
    if m[5] in ('NONE', '') or m[6] in ('NONE', ''): continue
    fl = lambda s: set(x.strip() for x in s.split(',') if x.strip() not in ('-', ''))
    meal[(m[0], m[1])] = dict(agree=m[15] == 'yes', minutes=int(m[16]) if m[16] else None, mixed='mixed' in fl(m[11]) and 'mixed' in fl(m[12]), string='string' in fl(m[11]), food=m[18], unwell='unwell' in fl(m[11]) or 'unwell' in fl(m[12]))
num = {n[0]: (n[1], n[2]) for n in rd(U + 'meal-numbers.tsv')}
def match(p):
    out = {}
    for l in open(p, encoding='utf-8'):
        m = re.match(r'^(M\d{3}) \| (.*)$', l.rstrip('\n'))
        if m:
            for r, s in re.findall(r'R0*(\d+):([SU])', m.group(2)): out[(m.group(1), int(r))] = s
    return out
A, B = match(U + 'readers/match-A-report.md'), match(U + 'readers/match-B-report.md')
ns_ = {}; exec(compile(open(U + 'join.py', encoding='utf-8').read(), 'join.py', 'exec'), ns_); PAIRS = ns_['pairs']('both' if len(sys.argv) > 1 and sys.argv[1] == 'sealed' else 'either')
kinds = {'exact': 0, 'none': 0, 'no duration': 0, 'other': 0}; out = []
for n, art, prep, t in rows:
    ks = [(num[mm], PAIRS[(mm, r)]) for (mm, r) in PAIRS if r == n and num[mm] in meal and meal[num[mm]]['agree']]
    ds = sorted((meal[k]['minutes'], k, s) for k, s in ks if meal[k]['minutes'] is not None)
    ex = [d for d in ds if d[0] == t]
    kind = 'exact' if ex else 'none' if not ks else 'no duration' if not ds else 'other'; kinds[kind] += 1
    mean = sum(d[0] for d in ds) / len(ds) if ds else None
    show = ' '.join('%s%s%s%s(%s)' % (f(d[0]), '*' if d[0] == t else '', '' if meal[d[1]]['mixed'] else '¹', 's' if meal[d[1]]['string'] else '', d[1][0]) for d in ds[:14])
    out.append('%3d %-34s %-11s %5s | %-11s | meals %2d, timed %2d%s | %s' % (n, art[:34], prep[:11], f(t), kind, len(ks), len(ds), (', mean %s' % f(int(mean + 0.5))) if ds else '', show))
print('rows: %d; exact (some bearing meal has the row\'s time to the minute) %d; no bearing meal %d; bearing meals but none timed %d; timed meals but none exact %d' % (len(rows), kinds['exact'], kinds['none'], kinds['no duration'], kinds['other']))
print('(* = the row\'s time to the minute; ¹ = a meal of one article; s = put in on a string or in a bag; in brackets the series and experiment)')
print('\n'.join(out))
