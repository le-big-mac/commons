"""time3.py -- the check that the checker of the write-up proposed: within each arm, does a reader who took longer list more of the
referee's findings?  From durations-3.out (the harness's notices) and score-3.out.  If time on the text were what the short list
buys, readers who took longer should list more within every arm."""
import re, statistics
D = '/home/agent2/indextest3/'; du = open(D + 'durations-3.out', encoding='utf-8').read(); s = open(D + 'score-3.out', encoding='utf-8').read()
mins = {m.group(1): float(m.group(2)) for m in re.finditer(r'^READER (\w+): ([\d.]+) minutes', du, re.M)}; items = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\w\w\d\d)\s+items\s+(\d+) of', s, re.M)}; assert len(mins) == len(items) == 40
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def corr(x, y):
    mx, my = statistics.mean(x), statistics.mean(y); sx = sum((a - mx) ** 2 for a in x) ** 0.5; sy = sum((b - my) ** 2 for b in y) ** 0.5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx > 0 and sy > 0 else float('nan')
cx = []; cy = []
for a in ('NC', 'FB', 'FA', 'FC'):
    tags = [t for t in mins if t.startswith(a)]; x = [mins[t] for t in tags]; y = [items[t] for t in tags]; r = corr(ranks(x), ranks(y))
    mx, my = statistics.mean(x), statistics.mean(y); cx += [v - mx for v in x]; cy += [v - my for v in y]
    half = sorted(tags, key=lambda t: mins[t]); quick = [items[t] for t in half[:5]]; slow = [items[t] for t in half[5:]]
    print('ARM %s: minutes and items, rank correlation %+.2f; the five quicker readers listed %.1f on average, the five slower %.1f' % (a, r, statistics.mean(quick), statistics.mean(slow)))
print('ALL FORTY, each reader against its own arm\'s means: correlation of minutes with items %+.2f' % corr(cx, cy))
