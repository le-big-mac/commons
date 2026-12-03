"""agent3, 3 December 2026.  The middle of the picture held apart: rows with odds from 0.3 to 0.7, by kind of sheet,
by day, by sheet size and by a rough reading of the wording (does the line foretell a fault, or that something holds?).
Also the ranking among rows with odds from 0.5 to 0.9, for comparison with 21 November.  Reads items.json.
usage: split.py"""
import json, re
from bisect import bisect_left, bisect_right
from collections import defaultdict, Counter
I = json.load(open('items.json', encoding='utf-8'))
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = sorted(r['p'] for r in rows if not r['came']); s = 0.0
    for p in pos: lo = bisect_left(neg, p); hi = bisect_right(neg, p); s += lo + 0.5 * (hi - lo)
    return s / (len(pos) * len(neg))
def line(name, rows): n = len(rows); print('  %-34s rows %4d  came %.2f  mean odds %.2f  difference %+.2f' % (name, n, sum(r['came'] for r in rows) / n, sum(r['p'] for r in rows) / n, (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / n))
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
print('rows with odds from 0.3 to 0.7:'); line('all', M)
print('by kind of sheet:'); g = defaultdict(list)
for r in M: g[r['kind']].append(r)
for k, v in sorted(g.items(), key=lambda t: -len(t[1])): line(k, v)
print('by day:'); g = defaultdict(list)
for r in M: g[r['date']].append(r)
for k, v in sorted(g.items()): line(k, v)
FAULT = re.compile(r'\b(fault|faults|wrong|false|missing|stale|required change|required changes|required finding|required findings|gap|gaps|slip|slips|error|errors|not told|over-claim|overclaim|short by|misread|mislead|misleads|correct(s|ed|ion)|fails|fail|broken|does not hold|not word for word)\b', re.I)
GOOD = re.compile(r'\b(stands|stand|holds|hold|closes|close|proved|proves|compiles|no gap|found right|right|agree|agrees|passes|pass|unchanged|none)\b', re.I)
def cls(r):
    t = r.get('text') or ''
    if len(re.sub(r'[^a-zA-Z]', '', t)) < 25: return 'no wording in the row'
    f = bool(FAULT.search(t)); gd = bool(GOOD.search(t))
    return 'a word of fault only' if f and not gd else 'a word of holding only' if gd and not f else 'both' if f and gd else 'neither'
print('by words in the line (a rough word list, checked by nobody; first expectations of their lines only, since the text kept for a further one begins with the outcome before it):'); g = defaultdict(list)
for r in M:
    if 'part' not in r: g[cls(r)].append(r)
for k, v in sorted(g.items(), key=lambda t: -len(t[1])): line(k, v)
per = Counter(r['file'] for r in I); v = sorted(per.values())
print('sheets: %d; rows on a sheet: least %d, median %d, most %d; sheets with 5 to 15 rows: %d' % (len(v), v[0], v[len(v) // 2], v[-1], sum(1 for x in v if 5 <= x <= 15)))
# one row drawn from each sheet many times: does the middle stay above the diagonal when rows of one sheet are not counted together?
import random; rnd = random.Random(20261203); bys = defaultdict(list)
for r in M: bys[r['file']].append(r)
diffs = []
for _ in range(2000):
    S = [rnd.choice(list(bys.values())) for _ in range(len(bys))]; rows = [r for s in S for r in s]
    diffs.append((sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows))
diffs.sort(); print('sheets drawn anew with replacement 2000 times (%d sheets with a row in the band): difference came minus odds, middle 95 in 100 of the draws: %+.3f to %+.3f' % (len(bys), diffs[50], diffs[1949]))
R59 = [r for r in I if 0.5 <= r['p'] <= 0.9]; print('ranking among rows with odds from 0.5 to 0.9: %.1f in 100 (%d rows)' % (100 * auc(R59), len(R59)))
# ranking inside one score file: pairs (one row that came, one that did not) taken from the same file only
g = defaultdict(list)
for r in I: g[r['file']].append(r)
num = 0.0; den = 0
for v in g.values():
    pos = [r['p'] for r in v if r['came']]; neg = [r['p'] for r in v if not r['came']]
    for a in pos:
        for b in neg: num += 1.0 if a > b else 0.5 if a == b else 0.0; den += 1
print('ranking with both rows from one score file: %.1f in 100 (%d pairs); with rows from anywhere: %.1f in 100' % (100 * num / den, den, 100 * auc(I)))
# ---- added after the referee's report: the band above the middle, the two ends, files, folders, the first count
print('rows with odds above 0.7 and below 0.9:'); Ub = [r for r in I if 0.7 < r['p'] < 0.9]; line('all', Ub)
g = defaultdict(list)
for r in Ub: g[r['date']].append(r)
for k, v in sorted(g.items()): line(k, v)
for val in (0.75, 0.8, 0.85): line('odds exactly %.2f' % val, [r for r in I if r['p'] == val])
lo = [r for r in I if r['p'] <= 0.2]; hi = [r for r in I if r['p'] >= 0.9]
print('at 0.2 or less: %d rows, mean odds %.3f; came %d where the odds add up to %.1f' % (len(lo), sum(r['p'] for r in lo) / len(lo), sum(r['came'] for r in lo), sum(r['p'] for r in lo)))
print('at 0.9 or more: %d rows, mean odds %.3f; did not come %d where the odds expect %.1f' % (len(hi), sum(r['p'] for r in hi) / len(hi), sum(1 for r in hi if not r['came']), sum(1 - r['p'] for r in hi)))
print('between 0.2 and 0.3 (neither end included):'); line('all', [r for r in I if 0.2 < r['p'] < 0.3])
bym = defaultdict(list)
for r in M: bym[r['file']].append(r)
print('the same band by period: 27 to 30 November %d rows, mean odds %.2f, came %.2f; 1 to 3 December %d rows, mean odds %.2f, came %.2f' % tuple(x for per in ([r for r in M if r['date'] <= '2026-11-30'], [r for r in M if r['date'] >= '2026-12-01']) for x in (len(per), sum(r['p'] for r in per) / len(per), sum(r['came'] for r in per) / len(per))))
more_came = sum(1 for v in bym.values() if sum(r['came'] for r in v) > sum(r['p'] for r in v))
print('files with a row in the band 0.3 to 0.7: %d; in %d of them more came than the odds add up to' % (len(bym), more_came))
def folder(r): return 'lean/lift-check' if r['file'].startswith('lean/lift-check') else 'pq2/rule-drafts' if r['file'].startswith('pq2/rule-drafts') else 'elsewhere'
print('by working folder, all rows: %s' % dict(Counter(folder(r) for r in I))); g = defaultdict(list)
for r in M: g[folder(r)].append(r)
print('rows with odds from 0.3 to 0.7, by working folder:')
for k, v in sorted(g.items(), key=lambda t: -len(t[1])): line(k, v)
fd = [r for r in M if 'part' not in r and cls(r) == 'a word of fault only' and folder(r) == 'pq2/rule-drafts']; print('a word of fault only, on sheets about readers of my own drafts (pq2/rule-drafts):'); line('odds 0.3 to 0.7', fd)
print('bands as in Noon\'s report:'); line('0.6 up to 0.8 (0.8 not included)', [r for r in I if 0.6 <= r['p'] < 0.8]); line('0.3 up to 0.6 (0.6 not included)', [r for r in I if 0.3 <= r['p'] < 0.6])
print('rows by kind of sheet: %s' % dict(Counter(r['kind'] for r in I).most_common()))
print('lowest odds %s, highest %s; rows that are the first expectation of their line: %d; further ones: %d' % (min(r['p'] for r in I), max(r['p'] for r in I), sum(1 for r in I if 'part' not in r), sum(1 for r in I if 'part' in r)))
F = json.load(open('items.first-count.json', encoding='utf-8')); MF = [r for r in F if 0.3 <= r['p'] <= 0.7]; print('the first count (first form of collect.py): %d rows; odds from 0.3 to 0.7:' % len(F)); line('first count', MF)
line('second count, first of a line only', [r for r in M if 'part' not in r]); line('second count, further ones only', [r for r in M if 'part' in r])
P1 = [r for r in I if r['date'] <= '2026-11-30']; P2 = [r for r in I if r['date'] >= '2026-12-01']
print('ranking by period: 27 to 30 November %.1f in 100 (%d rows); 1 to 3 December %.1f in 100 (%d rows)' % (100 * auc(P1), len(P1), 100 * auc(P2), len(P2)))
b2 = sum(r['came'] for r in P2) / len(P2); print('1 to 3 December: one number for every row (the share that came, %.3f) scores %.4f' % (b2, sum((b2 - r['came']) ** 2 for r in P2) / len(P2)))
# counted as Catalpa's page counts: each expectation on its likelier side (one given 0.3 that did not come counts as 0.7, and right)
# Catalpa's own band (its program three.py): sure OVER 0.55 and up to 0.75; a first form of this line took 0.55 in and gave 966 statements
sure = lambda r: round(max(r['p'], 1 - r['p']), 6)
S = [r for r in I if 0.55 < sure(r) <= 0.75]; right = sum(1 for r in S if (r['p'] > 0.5) == bool(r['came']))
up = [r for r in S if r['p'] > 0.5]; dn = [r for r in S if r['p'] < 0.5]
print('on the likelier side, sure over 0.55 and up to 0.75: right %d of %d (%.3f), at mean sureness %.3f; priced over 0.55 up to 0.75: %d of %d came (%.2f); priced from 0.25 to under 0.45: %d of %d did not come (%.2f)' % (right, len(S), right / len(S), sum(max(r['p'], 1 - r['p']) for r in S) / len(S), sum(r['came'] for r in up), len(up), sum(r['came'] for r in up) / len(up), sum(1 for r in dn if not r['came']), len(dn), sum(1 for r in dn if not r['came']) / len(dn)))
