"""reader2, second look: the second count (final/items.json) against the first count and against my own parse."""
import json, re, io
from collections import Counter, defaultdict
F = '/home/agent3/odds2/final/'; C = '/home/agent3/odds2/cand/'; HOME = '/home/agent3/'
I2 = json.load(open(F + 'items.json', encoding='utf-8')); I1 = json.load(open(C + 'items.json', encoding='utf-8')); IF = json.load(open(F + 'items.first-count.json', encoding='utf-8'))
U2 = json.load(open(F + 'unread.json', encoding='utf-8')); U1 = json.load(open(C + 'unread.json', encoding='utf-8')); UF = json.load(open(F + 'unread.first-count.json', encoding='utf-8'))
print('first count in final equals cand items.json:', IF == I1, '; unread.first-count equals cand unread.json:', UF == U1)
print('second count rows:', len(I2), 'files', len(set(r['file'] for r in I2)), 'keys', Counter(tuple(sorted(r.keys())) for r in I2))
firsts = [r for r in I2 if 'part' not in r]; fur = [r for r in I2 if 'part' in r]
print('first of line:', len(firsts), 'further:', len(fur), 'lines with a further one:', len(set((r['file'], r['line']) for r in fur)), 'parts:', Counter(r['part'] for r in fur))
k = lambda r: (r['file'], r['line'], r['p'], r['came'])
s1 = Counter(k(r) for r in I1); s2 = Counter(k(r) for r in firsts)
print('rows of the first count not among the firsts of the second:', sum((s1 - s2).values()), '; firsts of the second not in the first count:', sum((s2 - s1).values()))
new = [r for r in firsts if s1[k(r)] == 0]
print('  the new firsts: %d in %d files; came %d' % (len(new), len(set(r['file'] for r in new)), sum(r['came'] for r in new)))
# my own 61 (cell before the odds), from rows_full.json
RF = json.load(open('rows_full.json', encoding='utf-8')); U = [o for o in RF if o['set'] == 'unread']
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
mine61 = []
for u in U:
    line = u['full']
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
    i = io_[0]; v = [c.strip('* ').lower() for c in cells[:i] if re.fullmatch(r'(yes|no)', c.strip('* ').lower())]
    if v: mine61.append((u['file'], u['line'], float(re.search(r'(0\.\d+)', cells[i]).group(1)), v[0] == 'yes'))
print('  my 61 equal the new firsts (file, line, odds, outcome):', sorted(mine61) == sorted(k(r) for r in new))
# unread now
print('left out now: %d; all of them in the first unread list: %s; by reason %s' % (len(U2), all(any(u['file'] == x['file'] and u['line'] == x['line'] for x in U1) for u in U2), Counter(u['why'] for u in U2).most_common()))
# fields unchanged for rows of the first count (date, kind, text)
d1 = {(r['file'], r['line']): r for r in I1}; ch = Counter()
for r in firsts:
    o = d1.get((r['file'], r['line']))
    if o:
        for f in ('date', 'kind', 'text', 'p', 'came'):
            if o[f] != r[f]: ch[f] += 1
print('fields changed among rows of the first count:', dict(ch))
# further rows: where do they come from
form = Counter(); cache = {}
def L(f):
    if f not in cache: cache[f] = io.open(HOME + f, encoding='utf-8', errors='replace').read().split('\n')
    return cache[f]
for r in fur: form['table' if L(r['file'])[r['line'] - 1].startswith('|') else 'list'] += 1
print('further rows by form:', dict(form), '; odds values:', sorted(Counter(r['p'] for r in fur).items()))
print('further rows: came %d; in the band 0.3..0.7: %d came %d; at 0.2 or less: %d came %d' % (sum(r['came'] for r in fur), sum(1 for r in fur if 0.3 <= r['p'] <= 0.7), sum(r['came'] for r in fur if 0.3 <= r['p'] <= 0.7), sum(1 for r in fur if r['p'] <= 0.2), sum(r['came'] for r in fur if r['p'] <= 0.2)))
# every further row has a first row of the same line
fl = set((r['file'], r['line']) for r in firsts); print('further rows whose line has no first row:', sum(1 for r in fur if (r['file'], r['line']) not in fl))
# a line counted twice as first?
c = Counter((r['file'], r['line']) for r in firsts); print('lines with two first rows:', sum(1 for v in c.values() if v > 1))
c = Counter((r['file'], r['line'], r.get('part', 1)) for r in I2); print('repeated (file, line, part):', sum(1 for v in c.values() if v > 1))
NS = json.load(open(F + 'not-split.json', encoding='utf-8')); print('not-split.json:', {k_: len(v) for k_, v in NS.items()})
json.dump([dict(r, full=L(r['file'])[r['line'] - 1]) for r in fur], open('sec_further.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
