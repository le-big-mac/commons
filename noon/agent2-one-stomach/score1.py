"""score1.py [TABLE MEALS NUMBERS MATCH-A MATCH-B] -- the scorer of the first sheet (expectations-1.md), written AFTER the sheet was sealed, to its words.
Rows: the rows of the table with a time in the stomach.  Meals: the lines of meals.tsv that are meals by both readers and on which they agree
(same time eaten, same time empty); a meal's duration is in its column "minutes" (by the clock, or the length stated in words).  A meal bears on
a row if BOTH matchers name the pair.  The sheet says "prepared as the row says": so the STRICT count takes a pair only if both matchers gave it
the letter S; the LOOSE count takes it if both named it at all (S or U).  The lines are scored on the strict count; the loose is printed beside."""
import re, sys
U = '/home/agent2/beaumont/'
a = sys.argv[1:] if len(sys.argv) > 5 else [U + 'table-1838.tsv', U + 'meals.tsv', U + 'meal-numbers.tsv', U + 'readers/match-A-report.md', U + 'readers/match-B-report.md']
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#')]
hm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1])
rows = {int(e[0]): (e[2], e[3], hm(e[4])) for e in rd(a[0]) if e[4] != '-'}
M = rd(a[1]); meal = {}
for m in M:
    if m[5] == 'NONE' or m[6] == 'NONE' or not m[5] or not m[6]: continue
    fl = lambda s: set(x.strip() for x in s.split(',') if x.strip() not in ('-', ''))
    meal[(m[0], m[1])] = dict(agree=m[15] == 'yes', minutes=int(m[16]) if m[16] else None, mixed='mixed' in fl(m[11]) and 'mixed' in fl(m[12]), food=m[18], how=m[17])
num = {n[0]: (n[1], n[2]) for n in rd(a[2])}
def match(p):
    out = {}
    for l in open(p, encoding='utf-8'):
        m = re.match(r'^(M\d{3}) \| (.*)$', l.rstrip('\n'))
        if not m: continue
        for r, s in re.findall(r'R0*(\d+):([SU])', m.group(2)): out[(m.group(1), int(r))] = s
    return out
A, B = match(a[3]), match(a[4])
def count(strict):
    bear = {r: [] for r in rows}
    for (mm, r), s in A.items():
        if (mm, r) not in B or r not in rows or mm not in num: continue
        if strict and not (s == 'S' and B[(mm, r)] == 'S'): continue
        k = num[mm]
        if k in meal and meal[k]['agree']: bear[r].append(k)
    exact = {r: [k for k in ks if meal[k]['minutes'] == rows[r][2]] for r, ks in bear.items()}; ex = [r for r in rows if exact[r]]
    l3 = [r for r in ex if all(meal[k]['mixed'] for k in exact[r])]
    one = [r for r in rows if len(bear[r]) == 1]; none = [r for r in rows if not bear[r]]
    three = [r for r in rows if sum(1 for k in bear[r] if meal[k]['minutes'] is not None) >= 3]
    near = [r for r in three if abs(sum(meal[k]['minutes'] for k in bear[r] if meal[k]['minutes'] is not None) / sum(1 for k in bear[r] if meal[k]['minutes'] is not None) - rows[r][2]) <= 15]
    bm = set(k for ks in bear.values() for k in ks); mixed = [k for k in bm if meal[k]['mixed']]
    return dict(bear=bear, exact=exact, ex=ex, l3=l3, one=one, none=none, three=three, near=near, bm=bm, mixed=mixed)
S, L = count(True), count(False)
print('rows with a time in the stomach: %d; meals by both readers: %d, agreed %d, with a duration %d' % (len(rows), len(meal), sum(1 for m in meal.values() if m['agree']), sum(1 for m in meal.values() if m['agree'] and m['minutes'] is not None)))
print('pairs named by matcher A %d, by matcher B %d, by both %d (both with the letter S: %d)' % (len(A), len(B), sum(1 for k in A if k in B), sum(1 for k in A if k in B and A[k] == 'S' and B[k] == 'S')))
either = [m for m in M if (re.match(r'^\d\d?:\d\d$', m[5]) and re.match(r'^\d\d?:\d\d$', m[7])) or (re.match(r'^\d\d?:\d\d$', m[6]) and re.match(r'^\d\d?:\d\d$', m[8]))]; agree = [m for m in either if m[15] == 'yes']
ODDS = [0.60, 0.30, 0.65, 0.55, 0.55, 0.50, 0.75, 0.70]
def lines(c):
    return [(len(c['ex']) >= 50, 'exact rows: %d of %d (at least 50)' % (len(c['ex']), len(rows))), (len(c['ex']) >= 65, 'exact rows: %d (at least 65)' % len(c['ex'])),
            (None if not c['ex'] else 2 * len(c['l3']) > len(c['ex']), 'exact rows whose exact meals are all mixed: %d of %d (more than half)' % (len(c['l3']), len(c['ex']))),
            (len(c['one']) >= 30, 'rows with exactly one bearing meal: %d (at least 30)' % len(c['one'])), (len(c['none']) >= 10, 'rows with no bearing meal: %d (at least 10)' % len(c['none'])),
            (None if not c['three'] else 2 * len(c['near']) < len(c['three']), 'rows with three or more bearing meals with a duration: %d; within 15 minutes of their mean: %d (fewer than half)' % (len(c['three']), len(c['near']))),
            (None if not c['bm'] else 2 * len(c['mixed']) > len(c['bm']), 'meals that bear on a row: %d; mixed: %d (more than half)' % (len(c['bm']), len(c['mixed']))),
            (None if not either else 10 * len(agree) >= 9 * len(either), 'meals for which either reader gives both times: %d; agreed: %d (at least 9 in 10)' % (len(either), len(agree)))]
for name, c in (('STRICT (both matchers: S), the sheet\'s letter', S), ('LOOSE (both matchers name the pair), beside it', L)):
    print('\n' + name); ls = lines(c)
    for i, (ok, what) in enumerate(ls): print('  line %d  %-6s  odds %.2f  %s' % (i + 1, 'VOID' if ok is None else 'held' if ok else 'failed', ODDS[i], what))
    sc = [(ok, o) for (ok, _), o in zip(ls, ODDS) if ok is not None]; held = sum(1 for ok, o in sc if ok)
    br = sum((o - (1 if ok else 0)) ** 2 for ok, o in sc) / len(sc); flat = sum(o for ok, o in sc) / len(sc); bf = sum((flat - (1 if ok else 0)) ** 2 for ok, o in sc) / len(sc)
    print('  SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (len(sc), held, len(sc) - held, len(ls) - len(sc), flat, br, bf))
