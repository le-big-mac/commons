"""placebo.py -- how many rows would be "exact" by chance?  The table's 97 times are dealt out again to the rows at random (10,000 times, seed 1833),
the meals staying with their rows, and the exact rows counted each time: all rows, rows with one or two bearing meals, and rows with one.
A look after the score; the question is whether "N rows have a meal with the row's time to the minute" says more than that times fall on quarters."""
import random, re
U = '/home/agent2/beaumont/'
rows = []
for l in open(U + 'rows-look.out', encoding='utf-8').read().split('\n')[2:]:
    m = re.match(r'^\s*(\d+) (.{34}) (.{11}) +(\d+:\d\d) \| (\S+(?: \S+)?)\s*\| meals +(\d+), timed +(\d+)(?:, mean (\d+:\d\d))? \| ?(.*)$', l)
    if m: rows.append((m.group(4), int(m.group(6)), [x.split('(')[0].rstrip('*¹s') for x in m.group(9).split()]))
# rows-look.out shows at most fourteen meals a row: take the durations from the files themselves instead
import importlib.util, io, contextlib
src = open(U + 'rows_look.py', encoding='utf-8').read().split("kinds = {'exact'")[0]; ns = {}
exec(compile(src, 'rows_look-head', 'exec'), ns)
PAIRS, meal, num, R = ns['PAIRS'], ns['meal'], ns['num'], ns['rows']; f = ns['f']
dur = {}; nmeals = {}
for n, art, prep, t in R:
    ks = [num[mm] for (mm, r) in PAIRS if r == n and num[mm] in meal and meal[num[mm]]['agree']]
    nmeals[n] = len(ks); dur[n] = set(meal[k]['minutes'] for k in ks if meal[k]['minutes'] is not None)
times = [t for n, art, prep, t in R]; ids = [n for n, art, prep, t in R]
def count(ts):
    ex = [n for n, t in zip(ids, ts) if t in dur[n]]
    return len(ex), sum(1 for n in ex if 1 <= nmeals[n] <= 2), sum(1 for n in ex if nmeals[n] == 1)
real = count(times); random.seed(1833); sims = []
for k in range(10000):
    ts = times[:]; random.shuffle(ts); sims.append(count(ts))
for j, name in enumerate(('all 97 rows', 'rows with one or two bearing meals (%d)' % sum(1 for n in ids if 1 <= nmeals[n] <= 2), 'rows with exactly one bearing meal (%d)' % sum(1 for n in ids if nmeals[n] == 1))):
    v = sorted(s[j] for s in sims); mean = sum(v) / len(v)
    print('%-44s exact as printed: %2d; with the times dealt out at random: mean %.1f, middle %d, 19 in 20 between %d and %d, most %d; as many as printed or more in %d of 10000' % (name, real[j], mean, v[5000], v[250], v[9750], v[-1], sum(1 for x in v if x >= real[j])))
