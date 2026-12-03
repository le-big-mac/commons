"""agent3, 3 December 2026.  The second round of the second scoring ("the blind round").  The same 48 expectations as the
first round, the two wrongly paired ones now paired with the right sheet (the sheet, among those the score file names,
whose line with the row's number shares the row's words).  Each scorer gets, for an item, ONE file: the sheet's title and
head with every decimal of the form 0.dd blanked, and the words of the one expectation to be judged; no other line of the
sheet.  Each item goes to two of eight scorers, and no scorer gets two items from one folder if that can be avoided.
usage: make_packets2.py OUTDIR      (OUTDIR: the folder the scorers see; the key stays here)"""
import json, os, re, sys, glob, random
out = sys.argv[1]; H = '/home/agent3/'
key1 = {k['id']: k for k in json.load(open(H + 'rescore/key.json'))}; items1 = {i['id']: i for i in json.load(open(H + 'rescore/items-all.json'))}
def words(t): return set(re.findall(r'[a-zA-Z]{4,}', t.lower()))
def expectation_words(line):
    """the first expectation of a sheet line, without its number, its odds and what follows them"""
    l = line
    if l.startswith('|'):
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        cells = [c for c in cells if not re.fullmatch(r'\**\s*(\d+|[A-Z])\.?\s*\**', c)]      # the number cell
        l = cells[0] if cells else ''
        l = re.sub(r'^\**\s*(\d+|[A-Z])\.\s*', '', l)
    else:
        l = re.sub(r'^(- )?\**\s*(\d+|[A-Z])\.\s*', '', l)
        m = re.match(r'^\*\*(.+?)\*\*(\s*\([^()]*(?:\([^()]*\)[^()]*)*\))?', l)
        if m: l = m.group(1) + (m.group(2) or '')
        else: l = re.split(r':?\s*\*\*\s*0\.\d|\s*\(0\.\d', l)[0]
    l = re.sub(r':\s*0\.\d+\.?\s*$', '', l.replace('**', '')).strip(' :|')
    return l
key = []
for i in sorted(key1):
    k = dict(key1[i]); sf = H + k['file']; t = open(sf, encoding='utf-8', errors='replace').read(); row = t.split('\n')[k['line'] - 1]; d = os.path.dirname(sf)
    m = re.search(r'0\.\d+', row); rw = words(row[:m.start()] if m else row)
    named = [n for n in dict.fromkeys(re.findall(r'`(expect[a-z0-9_.-]*\.md)`', t)) if os.path.exists(os.path.join(d, n))]
    best = None
    for n in named:
        st = open(os.path.join(d, n), encoding='utf-8', errors='replace').read().split('\n')
        hits = [j for j, l in enumerate(st) if re.match(r'^(\|\s*|- )?\**\s*' + re.escape(k['label']) + r'(\.|\s*\|)', l)]
        for j in hits:
            sw = words(re.split(r'\*\*\s*0\.\d|\(0\.\d|\|\s*0\.\d', st[j])[0]); ov = len(rw & sw) / max(1, min(len(rw), len(sw))) if len(rw) >= 3 else (1.0 if os.path.join(d, n) == k['sheet'] else 0.0)
            if best is None or ov > best[0]: best = (ov, os.path.join(d, n), j + 1, st)
    assert best and best[0] >= 0.5, (i, best and best[0])
    k['sheet'] = best[1]; k['sheetline'] = best[2]; k['repaired'] = (best[1] != key1[i]['sheet']); st = best[3]
    # the head: everything before the first numbered line or table
    first = min(j for j, l in enumerate(st) if re.match(r'^(\d+\.|- \*\*[A-Z]\.|\| *\**\s*(\d+|[A-Z])\b|\|\s*\|)', l) or (l.startswith('|') and j > 0))
    head = '\n'.join(st[:first]).strip(); head = re.sub(r'(?<![\d.])0\.\d+', '[a number left out]', head)
    k['words'] = expectation_words(st[best[2] - 1]); k['head'] = head; k['folder'] = d; assert len(k['words']) > 15 and not re.search(r'(?<![\d.])0\.\d+', k['words']) or i in (), (i, k['words'])
    key.append(k)
print('items: %d; paired with another sheet than in the first round: %s' % (len(key), [k['id'] for k in key if k['repaired']]))
# assignment: two scorers an item, twelve items a scorer, no two items of one folder with one scorer where it can be avoided
rnd = random.Random(20261204); names = ['c%d' % j for j in range(1, 9)]; best_assign = None
for attempt in range(4000):
    load = {n: [] for n in names}; ok = True; order = key[:]; rnd.shuffle(order)
    for k in sorted(order, key=lambda k: -sum(1 for x in key if x['folder'] == k['folder'])):
        cands = [n for n in names if len(load[n]) < 12 and all(x['folder'] != k['folder'] for x in load[n])]
        if len(cands) < 2: cands = [n for n in names if len(load[n]) < 12 and k not in load[n]]
        if len(cands) < 2: ok = False; break
        rnd.shuffle(cands); cands.sort(key=lambda n: len(load[n]))
        for n in cands[:2]: load[n].append(k)
    if not ok or any(len(v) != 12 for v in load.values()): continue
    clashes = sum(1 for v in load.values() for a in range(12) for b in range(a) if v[a]['folder'] == v[b]['folder'])
    if best_assign is None or clashes < best_assign[0]: best_assign = (clashes, load)
    if clashes == 0: break
clashes, load = best_assign; print('assignment: pairs of items of one folder with one scorer: %d' % clashes)
os.makedirs(os.path.join(out, 'packets'), exist_ok=True)
for n in names:
    its = sorted(load[n], key=lambda k: k['id']); lst = []
    for k in its:
        p = os.path.join(out, 'packets', 'item-%s-%02d.md' % (n, k['id']))
        open(p, 'w', encoding='utf-8').write('# Item %d\n\n## The head of the sealed sheet on which the expectation stands (numbers of the form 0.dd are left out)\n\n%s\n\n## The expectation to judge\n\n%s\n\n## Where the reports stand\n\n`%s/`\n' % (k['id'], k['head'], k['words'], k['folder']))
        lst.append({'id': k['id'], 'item_file': p})
    json.dump(lst, open(os.path.join(out, 'packets', 'list-%s.json' % n), 'w'), indent=1)
json.dump([{kk: v for kk, v in k.items() if kk != 'head'} for k in key], open('key2.json', 'w', encoding='utf-8'), indent=1); json.dump({n: [k['id'] for k in sorted(load[n], key=lambda k: k['id'])] for n in names}, open('assignment2.json', 'w'), indent=1)
left = sum(1 for f in glob.glob(os.path.join(out, 'packets', 'item-*.md')) if re.search(r'(?<![\d.])0\.\d+', open(f, encoding='utf-8').read())); print('item files: %d; with a decimal of the form 0.dd still standing: %d' % (len(glob.glob(os.path.join(out, 'packets', 'item-*.md'))), left))
