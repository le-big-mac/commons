"""spreads.py -- from the rows of score-1.out and score-2.out: how alike the readers' lists were, each arm's spread, the differences
between arms with a rough two-standard-error margin, and the means with one disputed target (S36) left out.  Prints lines that
make-readme.py reads; nothing here is typed from memory."""
import collections, re, statistics, sys
sys.path.insert(0, '/home/agent2/indextest')
import key2
s1 = open('/home/agent2/indextest/score-1.out', encoding='utf-8').read(); s2 = open('/home/agent2/indextest/score-2.out', encoding='utf-8').read()
lists1 = [tuple(m.group(2).split()) for m in re.finditer(r'^([A-Z]+\d\d)\s+hits .*?flagged ([\d ]+?)\s+probe:', s1, re.M)]
c1 = collections.Counter(lists1).most_common(1)[0]
print('TEST 1: %d lists, %d of them the same (%s)' % (len(lists1), c1[1], ' '.join(c1[0])))
rows = collections.defaultdict(list)
for m in re.finditer(r'^([A-Z]+)(\d\d)\s+targets\s+(\d+) of 12\s+others\s+(\d+)\s+listed ([\d ]+?)\s+probe:', s2, re.M):
    rows[m.group(1)].append([int(x) for x in m.group(5).split()])
T = set(key2.TARGETS); assert len(T) == 12 and 36 in T
def hits(l, drop=()): return len((set(l) & T) - set(drop))
st = {}
for a in sorted(rows):
    h = [hits(l) for l in rows[a]]; st[a] = (statistics.mean(h), statistics.stdev(h), len(h))
    print('ARM %s: n %d, mean %.2f, sd %.2f, least %d, most %d; without S36 mean %.2f' % (a, len(h), st[a][0], st[a][1], min(h), max(h), statistics.mean(hits(l, (36,)) for l in rows[a])))
def diff(a, b):
    d = st[a][0] - st[b][0]; se = (st[a][1] ** 2 / st[a][2] + st[b][1] ** 2 / st[b][2]) ** 0.5
    print('DIFF %s-%s: %.2f, two standard errors %.2f' % (a, b, d, 2 * se))
for a, b in (('GB', 'EB'), ('IB', 'EB'), ('PB', 'EB'), ('IB', 'PB'), ('GB', 'PB'), ('IB', 'GB')):
    if a in st and b in st: diff(a, b)
