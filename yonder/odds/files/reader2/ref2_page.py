"""reader2: the page's DATA array and table rows against my own count from items.json."""
import json, re
from collections import defaultdict
C = '/home/agent3/odds2/cand/'
h = open(C + 'odds.html', encoding='utf-8').read(); I = json.load(open(C + 'items.json', encoding='utf-8'))
DATA = json.loads(re.search(r'var DATA = (\[.*?\]);', h).group(1))
g = defaultdict(lambda: [0, 0])
for r in I: g[r['p']][0] += 1; g[r['p']][1] += r['came']
mine = [(p, n, c) for p, (n, c) in sorted(g.items()) if n >= 15]
ok = len(mine) == len(DATA) and all(abs(d['p'] - p) < 1e-12 and d['n'] == n and d['c'] == c and abs(d['s'] - c / n) < 1e-12 for d, (p, n, c) in zip(DATA, mine))
print('DATA: %d dots; equal to my count: %s' % (len(DATA), ok))
rows = re.findall(r'<tr><td class="n">([0-9.]+)</td><td class="n">(\d+)</td><td class="n">(\d+)</td><td class="n">(\d+) in 100</td></tr>', h)
ok2 = len(rows) == len(mine) and all(abs(float(a) - p) < 1e-9 and int(b) == n and int(c_) == c and int(d) == round(100 * c / n) for (a, b, c_, d), (p, n, c) in zip(rows, mine))
print('table: %d rows; equal to my count: %s; sum of lines %d' % (len(rows), ok2, sum(int(b) for a, b, c_, d in rows)))
text = re.sub(r'<[^>]+>', ' ', h[h.index('<h1>'):h.index('<script>')]); text = re.sub(r'\s+', ' ', text)
print('words between <h1> and <script>, table left out:', len(re.sub(r'The numbers as a table.*?What it shows', 'What it shows', text).split()))
# halves in rounding: any share exactly at .5 that round() would send to even?
for p, n, c in mine:
    x = 100 * c / n
    if abs(x - round(x)) > 0.499: print('  rounding edge at', p, x)
