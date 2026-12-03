"""reader2: hold every row of items.json against its score file; save the whole line and the table head for each."""
import json, os, re, io, hashlib
from collections import Counter, defaultdict
C = '/home/agent3/odds2/cand/'; HOME = '/home/agent3/'
I = json.load(open(C + 'items.json', encoding='utf-8')); U = json.load(open(C + 'unread.json', encoding='utf-8'))
cache = {}
def lines_of(f):
    if f not in cache:
        p = HOME + f
        cache[f] = io.open(p, encoding='utf-8', errors='replace').read().split('\n') if os.path.isfile(p) else None
    return cache[f]
missing = set(); out = []; bad = 0
for kind, rows in (('read', I), ('unread', U)):
    for r in rows:
        L = lines_of(r['file'])
        if L is None: missing.add(r['file']); continue
        ln = r['line']; line = L[ln - 1] if 0 < ln <= len(L) else None
        if line is None: bad += 1; continue
        # table head: walk up to the first line of the block of '|' lines
        head = None; j = ln - 1
        if line.startswith('|'):
            while j > 0 and L[j - 1].startswith('|'): j -= 1
            head = L[j]
        o = {'set': kind, 'file': r['file'], 'line': ln, 'full': line, 'head': head, 'headline': j + 1}
        if kind == 'read':
            o.update(p=r['p'], came=r['came'], date=r['date'], kind=r['kind'], text=r['text'])
            if ('%g' % r['p']) not in line and ('%.2f' % r['p']) not in line and ('%.1f' % r['p']) not in line: bad += 1; print('ODDS NOT IN LINE', r['file'], ln, r['p'], line[:150])
        else: o.update(why=r['why'])
        out.append(o)
print('rows held:', len(out), 'missing files:', len(missing), sorted(missing)[:10], 'bad lines:', bad)
json.dump(out, open('rows_full.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
files = sorted(set(r['file'] for r in I) | set(u['file'] for u in U))
print('files named:', len(files), 'in items:', len(set(r['file'] for r in I)), 'only in unread:', len(set(u['file'] for u in U) - set(r['file'] for r in I)))
# file sizes, mtimes, heads
import time
info = []
for f in files:
    p = HOME + f
    if not os.path.isfile(p): continue
    t = io.open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'\(agent3,[^)]*?(\d{1,2}) (November|December) 2026', t[:600])
    info.append({'file': f, 'mtime': time.strftime('%Y-%m-%d %H:%M', time.gmtime(os.path.getmtime(p))), 'head_date': (m.group(1) + ' ' + m.group(2)) if m else None, 'first': t.split('\n')[0][:200], 'nlines': t.count('\n') + 1, 'tables_heads': sorted(set(l for l in t.split('\n') if l.startswith('|') and re.search(r'(?i)odds|came|expect', l) and not re.search(r'0\.\d', l)))[:6]})
json.dump(info, open('files_info.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('date from head:', sum(1 for i in info if i['head_date']), 'from mtime:', sum(1 for i in info if not i['head_date']))
# head lines census
hc = Counter(o['head'] for o in out if o['set'] == 'read')
print('distinct table heads:', len(hc))
for h, c in hc.most_common(60): print('%4d  %s' % (c, (h or 'LIST FORM')[:230]))
