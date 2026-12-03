"""reader2, second look: the objections of my first report again, on the second count, one by one and together (my first report's 'all at once' was hedges and left-out lines only)."""
import json, re, io
from collections import Counter, defaultdict
F = '/home/agent3/odds2/final/'; HOME = '/home/agent3/'
I = json.load(open(F + 'items.json', encoding='utf-8')); U = json.load(open(F + 'unread.json', encoding='utf-8'))
cache = {}
def L(f):
    if f not in cache: cache[f] = io.open(HOME + f, encoding='utf-8', errors='replace').read().split('\n')
    return cache[f]
NARROW = re.compile(r"(by the letter|to the letter|by its letter|in wording|in part|so far|as claimed|yes, claimed|\bclaimed\*\*|by its own account|weakest sense|at this look|with a condition|narrowly|not as priced|not as worded|in spirit|in the same sense|awkward only|as offered|read by nobody|either way)", re.I)
PAR = re.compile(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)')
def near(r):
    line = L(r['file'])[r['line'] - 1]; part = r.get('part', 1)
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        oi = [i for i, c in enumerate(cells) if re.match(r'^\**\s*0\.\d+', c) and len(c) < 60][0]
        after = ' || '.join(cells[oi + 1:])
        if part > 1:
            bare = cells[oi + 1]
            while re.search(r'\([^()]*\)', bare): bare = re.sub(r'\([^()]*\)', ' ', bare)
            ps = bare.split(';'); return (ps[part - 1] if part - 1 < len(ps) else bare)[:110]
        return after[:110] if len(cells[oi + 1]) > 12 else after[:120]
    ms = list(PAR.finditer(line)); m = ms[part - 1]; end = ms[part].start() if part < len(ms) else len(line)
    return line[m.end():min(end, m.end() + 110)]
def gap(rows, w=None):
    if w is None: return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows)
    return sum(x * (r['came'] - r['p']) for r, x in zip(rows, w)) / sum(w)
M = [dict(r) for r in I if 0.3 <= r['p'] <= 0.7]
for r in M: r['hedge'] = bool(NARROW.search(near(r)))
print('second count, middle: %d rows, gap %+.4f' % (len(M), gap(M)))
H = [r for r in M if r['hedge']]; print('hedged at the verdict (my list, a little longer than at the first look): %d; came %d, not %d' % (len(H), sum(r['came'] for r in H), sum(not r['came'] for r in H)))
A = [dict(r, came=False) if (r['hedge'] and r['came']) else r for r in M]; print('A. every hedged "came" counted as not come: %+.4f' % gap(A))
# left-out lines in the band
pu = []
for u in U:
    line = u['row']
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]; oi = [i for i, c in enumerate(cells) if re.match(r'^\**\s*0\.\d+', c) and len(c) < 60][0]; pu.append(float(re.search(r'0\.\d+', cells[oi]).group(0)))
    else: pu.append(float(PAR.search(line).group(1)))
ub = [{'p': p, 'came': False, 'file': 'left out', 'text': '', 'hedge': False} for p in pu if 0.3 <= p <= 0.7]
print('B. the %d left-out lines of the middle (of %d) as not come: %+.4f' % (len(ub), len(pu), gap(M + ub)))
print('A and B together: %+.4f on %d' % (gap(A + ub), len(A) + len(ub)))
def normd(s): return re.sub(r'\d+', '#', re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip())
def weights(rows):
    g = Counter(); key = []
    for r in rows:
        t = r.get('text') or ''
        k = normd(t) if len(re.sub(r'[^a-zA-Z]', '', t)) >= 25 else None; key.append(k)
        if k: g[k] += 1
    return [1.0 / g[k] if k else 1.0 for k in key]
print('C. each wording once (numbers blanked; rows without wording count once each): %+.4f; wordings %d among %d worded rows' % (gap(M, weights(M)), len(set(normd(r['text']) for r in M if len(re.sub(r'[^a-zA-Z]', '', r.get('text') or '')) >= 25)), sum(1 for r in M if len(re.sub(r'[^a-zA-Z]', '', r.get('text') or '')) >= 25)))
print('A, B and C together: %+.4f' % gap(A + ub, weights(A + ub)))
def without_top(rows, k):
    exc = defaultdict(float)
    for r in rows: exc[r['file']] += r['came'] - r['p']
    drop = set(f for f, e in sorted(exc.items(), key=lambda t: -t[1])[:k]); return [r for r in rows if r['file'] not in drop]
for k in (10, 20, 40): print('D. without the %d files that add most: %+.4f on %d' % (k, gap(without_top(M, k)), len(without_top(M, k))))
X = without_top(A + ub, 40); print('A, B and D(40) together: %+.4f on %d; with C too: %+.4f' % (gap(X), len(X), gap(X, weights(X))))
fur = [r for r in M if 'part' in r]; print('further rows in the middle: %d gap %+.3f; firsts: gap %+.3f' % (len(fur), gap(fur), gap([r for r in M if 'part' not in r])))
