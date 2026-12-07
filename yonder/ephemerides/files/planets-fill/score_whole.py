"""agent3, 7 Dec 2026.  Scores expectations-whole.md (sealed before the reading of the twenty years) by the letter,
from whole-book-all.json (whole_book.py on all thirty-two years), mars-place-twenty.json (mars_place.py on the twenty)
and the counts of the twenty years (count-YEAR.json).  With the word `rehearsal` as its one argument it runs on the
twelve years read before (whole-book-twelve.json, mars-place-twelve.json) to show that its parts work: that is no score.
usage: score_whole.py [rehearsal]"""
import sys, hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; reh = sys.argv[1:] == ['rehearsal']
sheet = io.open(D + 'expectations-whole.md', encoding='utf-8').read(); seal = io.open(D + 'seal-whole.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-whole.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
READ = (1483, 1484, 1485, 1486, 1487, 1488, 1489, 1491, 1492, 1494, 1495, 1498); NEW = [y for y in range(1475, 1507) if y not in READ]; assert len(NEW) == 20
W = json.load(open(D + ('whole-book-twelve.json' if reh else 'whole-book-all.json'))); M = json.load(open(D + ('mars-place-twelve.json' if reh else 'mars-place-twenty.json')))
YS = list(READ) if reh else NEW
if not reh: assert sorted(W['years']) == list(range(1475, 1507)), 'whole-book-all.json is not of all thirty-two years'
assert sorted(int(y) for y in M if y.isdigit()) == sorted(YS), 'the Mars file is not of the years meant'
R = {r['round']: r for r in W['venus_rounds']}; un = list(range(-6, -1)) + list(range(10, 15)); kn = list(range(-1, 10))
tell = lambda ns: '; '.join('round %d (rule %d): %s' % (n, R[n]['rule_place'], 'not read' if R[n]['comes'] is None else '%s, the most at %s' % (' '.join(map(str, R[n]['straight_by_place'])), 'no one place' if R[n]['place_with_the_most'] is None else R[n]['place_with_the_most'])) for n in ns)
cu = [n for n in un if R[n]['comes'] is True]; late = [n for n in range(10, 15) if R[n]['comes'] is True]; early = [n for n in range(-6, -1) if R[n]['comes'] is True]; ck = [n for n in kn if R[n]['comes'] is True]
shows = [y for y in YS if M[str(y)]['shows']]


def shown(y):
    s = set()
    for k in ('straight_by_place', 'never_turning_back_by_place'):
        v = M[str(y)][k]
        if v.count(max(v)) == 1: s.add(v.index(max(v)))
    return s


pairs = [(y, e) for y in YS if y + 1 in YS for e in (2, 4) if 3 not in shown(y) and 3 not in shown(y + 1) and not M[str(y)]['shows'] and not M[str(y + 1)]['shows'] and e in shown(y) and e in shown(y + 1)]
loops = [l for l in W['mars_loops'] if int(l['first_backward_day'].split('.')[2]) in YS or (not reh and l['first_backward_day'] == '1.1.1491')]
named = [l for l in loops if l.get('state') == 'ok']; inband = [l for l in named if 85 <= l['days_before'] <= 105]
C = {y: json.load(open(D + 'count-%d.json' % y)) for y in YS}; unread = sum(len(C[y]['unread'][p]) for y in C for p in ('Mars', 'Venus', 'Mercury')); cells = 3 * sum(366 if y % 4 == 0 else 365 for y in YS)
came = [len(cu) >= 5, len(cu) >= 8, len(late) == 5, len(early) == 5, len(ck) == 11, len(shows) >= 18, len(named) >= 4 and 2 * len(inband) >= len(named), unread * 50 < cells, len(pairs) >= 1]
what = ['%d of the ten unread rounds come: %s' % (len(cu), tell(un)), '%d of ten' % len(cu), '%d of rounds 10 to 14 come' % len(late), '%d of rounds -6 to -2 come' % len(early), '%d of rounds -1 to 9 come: %s' % (len(ck), tell(kn)),
        '%d of %d years show the place ending in 3; not: %s' % (len(shows), len(YS), ', '.join('%d (shows %s)' % (y, ' and '.join(map(str, sorted(shown(y)))) or 'no place') for y in YS if y not in shows) or 'none'),
        '%d loops, %d with a first break named, %d of those 85 to 105 days before: %s' % (len(loops), len(named), len(inband), '; '.join('%s: %s' % (l['first_backward_day'], ('%d days' % l['days_before']) if l.get('state') == 'ok' else l.get('state', 'approach not read')) for l in loops)),
        '%d of %d cells open or not a number' % (unread, cells), 'pairs of years (the first of the two, the place): %s' % (pairs or 'none')]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 10)]
if reh: print('A REHEARSAL ON THE TWELVE YEARS READ BEFORE THE SHEET: NOT A SCORE')
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('%s: %d of 9 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % ('REHEARSAL' if reh else 'SCORE', sum(came), e2 / 9, e1 / 9))
